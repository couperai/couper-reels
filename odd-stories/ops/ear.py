#!/usr/bin/env python3
"""ear.py FILE [--script "text or .txt"] [--json out.json]
Listens to a finished video or audio file, offline and free (sherpa-onnx).
1 CED-small : what is heard every 2 s (speech, music, whoosh, ...)
2 Parakeet  : the words, with times (English) -> also reports speech gaps, pace, script mismatches
3 FFmpeg    : loudness, true peak, clipping, quiet spots
"""
import sys, os, json, re, subprocess, argparse, difflib
import numpy as np, sherpa_onnx as so
D = os.path.dirname(os.path.abspath(__file__))
C = D + '/sherpa-onnx-ced-small-audio-tagging-2024-04-19/'
P = D + '/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'

def load(f, sr=16000):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-af', 'aformat=channel_layouts=stereo,pan=mono|c0=0.5*c0+0.5*c1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32)

def tags(x, sr=16000, win=2.0):
    t = so.AudioTagging(so.AudioTaggingConfig(model=so.AudioTaggingModelConfig(ced=C + 'model.int8.onnx', num_threads=2), labels=C + 'class_labels_indices.csv', top_k=4))
    out = []; n = int(win * sr)
    for i in range(0, len(x), n):
        y = x[i:i + n]
        if len(y) < sr // 2: break
        s = t.create_stream(); s.accept_waveform(sr, y)
        out.append((round(i / sr, 1), [(e.name, round(float(e.prob), 2)) for e in t.compute(s) if e.prob > .05]))
    return out

def words(x, sr=16000):
    r = so.OfflineRecognizer.from_transducer(encoder=P + 'encoder.int8.onnx', decoder=P + 'decoder.int8.onnx', joiner=P + 'joiner.int8.onnx', tokens=P + 'tokens.txt', num_threads=2, model_type='nemo_transducer')
    # long files: cut at the quietest point near every 25 s
    cuts = [0]; hop = sr // 50
    e = np.array([np.abs(x[i:i + hop]).mean() for i in range(0, len(x), hop)])
    while len(x) - cuts[-1] > 30 * sr:
        a = (cuts[-1] + 20 * sr) // hop; b = (cuts[-1] + 29 * sr) // hop
        k = np.convolve(e[a:b], np.ones(10) / 10, 'same'); cuts.append(int((a + k.argmin()) * hop))
    cuts.append(len(x)); W = []
    for a, b in zip(cuts, cuts[1:]):
        s = r.create_stream(); s.accept_waveform(sr, x[a:b]); r.decode_stream(s); q = s.result
        for tok, t in zip(q.tokens, q.timestamps):
            t += a / sr
            if tok.startswith((' ', '\u2581')) or not W: W.append([tok.strip(' \u2581'), round(t, 2), round(t + .08, 2)])
            else: W[-1][0] += tok; W[-1][2] = round(t + .08, 2)
    return [w for w in W if w[0]]

def loud(f):
    o = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-vn', '-af', 'silencedetect=noise=-45dB:d=0.4,ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    g = lambda p: (re.findall(p, o) or ['?'])[-1]
    return dict(I=g(r'I:\s+(-?[\d.]+) LUFS'), LRA=g(r'LRA:\s+([\d.]+) LU'), TP=g(r'Peak:\s+(-?[\d.]+) dBFS'), silence=re.findall(r'silence_start: ([\d.]+)', o))

NUM = dict(zip('0 1 2 3 4 5 6 7 8 9 10'.split(), 'zero one two three four five six seven eight nine ten'.split()))
norm = lambda s: [NUM.get(w, w) for w in re.sub(r"[^a-z0-9' ]", ' ', s.lower().replace('\u2019', "'").replace('-', '')).split()]

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('file'); a.add_argument('--script'); a.add_argument('--json'); A = a.parse_args()
    x = load(A.file); d = len(x) / 16000; W = words(x); T = tags(x); L = loud(A.file)
    clip = int((np.abs(load(A.file, 48000)) >= .999).sum())
    print(f'LENGTH {d:.2f}s  LOUDNESS {L["I"]} LUFS  RANGE {L["LRA"]} LU  PEAK {L["TP"]} dB  CLIPPED SAMPLES {clip}  SILENCE {L["silence"] or "none"}')
    if W:
        print('WORDS', len(W), f'pace {len(W) / (W[-1][2] - W[0][1]) * 60:.0f}/min, first word {W[0][1]}s')
        print(' '.join(w[0] for w in W))
        G = [(p[2], q[1]) for p, q in zip(W, W[1:]) if q[1] - p[2] > .7]
        print('SPEECH GAPS >0.7s', [(s, round(e - s, 2)) for s, e in G] or 'none')
    if A.script:
        S = open(A.script).read() if os.path.exists(A.script) else A.script; a_, b_ = norm(S), norm(' '.join(w[0] for w in W))
        m = difflib.SequenceMatcher(None, a_, b_, autojunk=False)
        bad = [(' '.join(a_[i:j]), ' '.join(b_[k:l])) for o, i, j, k, l in m.get_opcodes() if o != 'equal']
        print(f'SCRIPT MATCH {m.ratio() * 100:.1f}%  DIFFERENCES (script, heard):', bad or 'none')
    print('SOUNDS'); [print(f'{t:6.1f}s', ', '.join(f'{n} {p}' for n, p in q)) for t, q in T]
    if A.json: json.dump(dict(dur=d, words=W, tags=T, loud=L, clipped=clip), open(A.json, 'w'))
