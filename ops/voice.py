"""One-take Gemini Puck voice for a reel spec, split into scene pieces.
usage: python3 voice.py spec.json outdir
spec.json: {"lead": "...one sentence direction...", "scenes": [{"say": "Devanagari text", ...}, ...]}
Writes outdir/full.wav, outdir/p{i}.wav, outdir/pieces.json ([{i, start, end, dur}]).
Keys: env GEMINI, GEMINI2.. rotated (never printed). Fallback: Sarvam Bulbul v3 'shubh' per scene.
"""
import os, sys, json, base64, re, subprocess, urllib.request, math

def keys(prefix):
    ks = [v for k, v in sorted(os.environ.items()) if re.fullmatch(prefix + r'(\d*|_PAID)', k) and v]
    return ks

import time

def gemini_tts(text, tries=2):
    for a in range(tries):
        r = _gemini_tts(text)
        if r: return r
        time.sleep(65)
    return None

def _gemini_tts(text):
    body = {"contents": [{"parts": [{"text": text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Puck"}}}}}
    last = None
    ks = keys('GEMINI')
    # same Puck voice; the 2.5 model has its own free daily quota
    for k, mdl in [(k, 'gemini-3.1-flash-tts-preview') for k in ks] + [(ks[0], 'gemini-2.5-flash-preview-tts')]:
        req = urllib.request.Request(
            f'https://generativelanguage.googleapis.com/v1beta/models/{mdl}:generateContent',
            data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'x-goog-api-key': k})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=300))
            return base64.b64decode(r['candidates'][0]['content']['parts'][0]['inlineData']['data'])
        except Exception as e:
            last = getattr(e, 'code', type(e).__name__)
            continue
    print('ALL_KEYS_FAILED', last)
    return None

def sarvam(text, out):
    k = os.environ.get('SARVAM')
    body = {"text": text, "target_language_code": "hi-IN", "speaker": "shubh", "model": "bulbul:v3", "pace": 1.1, "speech_sample_rate": 24000}
    req = urllib.request.Request('https://api.sarvam.ai/text-to-speech', data=json.dumps(body).encode(),
                                 headers={'api-subscription-key': k, 'Content-Type': 'application/json'})
    r = json.load(urllib.request.urlopen(req, timeout=120))
    open(out, 'wb').write(base64.b64decode(r['audios'][0]))

def sh(c):
    return subprocess.run(c, shell=True, capture_output=True, text=True)

def dur(p):
    return float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{p}"').stdout.strip())

def silences(p):
    out = sh(f'ffmpeg -i "{p}" -af silencedetect=noise=-38dB:d=0.22 -f null -').stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    return [((a + b) / 2, b - a) for a, b in zip(st, en)]

def stt(p):
    k = os.environ.get('CARTESIA')
    r = sh(f'curl -s -X POST https://api.cartesia.ai/stt -H "X-API-Key: {k}" -H "Cartesia-Version: 2025-04-16" '
           f'-F file=@"{p}" -F model=ink-whisper -F language=hi -F "timestamp_granularities[]=word"')
    try:
        return json.loads(r.stdout).get('words') or []
    except Exception:
        return []

def main(spec, outd):
    S = json.load(open(spec)); os.makedirs(outd, exist_ok=True)
    texts = [s.get('say') or s['cap'] for s in S['scenes']]
    lead = S.get('lead', 'Say in an energetic, punchy Hindi storyteller voice for a short reel, fast pace, clear pause between paragraphs:')
    pcm = b'cached' if os.path.exists(f'{outd}/full.wav') else gemini_tts(lead + '\n\n' + '\n\n'.join(texts))
    pieces = []
    if pcm:
        if pcm != b'cached':
            open(f'{outd}/raw.pcm', 'wb').write(pcm)
            sh(f'ffmpeg -y -f s16le -ar 24000 -ac 1 -i {outd}/raw.pcm -af "atempo=1.08" {outd}/full.wav')
        total = dur(f'{outd}/full.wav')
        sil = silences(f'{outd}/full.wav')
        # cut points, method A (preferred): Gemini puts ~1 s pauses between paragraphs (scenes).
        # pick n-1 long pauses (>=0.75 s) in order, closest to the expected char-proportion positions (DP).
        lens = [len(t.replace(' ', '')) for t in texts]
        exp = [sum(lens[:i + 1]) / sum(lens) * total for i in range(len(texts) - 1)]
        longp = [m for m, d in sil if d >= 0.75]
        cutsA = None
        if len(longp) >= len(exp):
            import functools
            @functools.lru_cache(None)
            def best(i, j):  # assign exp[i:] using longp[j:]
                if i == len(exp): return (0.0, ())
                if len(longp) - j < len(exp) - i: return (1e9, ())
                c1, r1 = best(i + 1, j + 1); c1 += abs(longp[j] - exp[i])
                c2, r2 = best(i, j + 1)
                return (c1, (longp[j],) + r1) if c1 <= c2 else (c2, r2)
            cost, picks = best(0, 0)
            if cost / len(exp) < 2.5: cutsA = list(picks)
        # cut points: find each scene's LAST word in the STT words (fuzzy), near its expected position,
        # then cut in the pause right after it
        import difflib
        def norm(w):
            w = re.sub(r'[^\u0900-\u097Fa-zA-Z0-9]', '', w).replace('\u093c', '').replace('\u0901', '\u0902')
            return w.lower()
        words = stt(f'{outd}/full.wav')
        lens = [len(t.replace(' ', '')) for t in texts]
        cuts = []; pos = 0
        for i in range(len(texts) - 1):
            frac = sum(lens[:i + 1]) / sum(lens)
            cut = None
            if words:
                exp = frac * len(words)
                last = [norm(x) for x in texts[i].split() if norm(x)][-2:]
                best, bs = None, 0
                for j in range(pos, len(words) - 1):
                    w = norm(words[j]['word'])
                    sc = difflib.SequenceMatcher(None, w, last[-1]).ratio()
                    if len(last) > 1 and j > 0:
                        sc = 0.7 * sc + 0.3 * difflib.SequenceMatcher(None, norm(words[j - 1]['word']), last[-2]).ratio()
                    sc -= 0.03 * abs(j + 1 - exp)
                    if sc > bs:
                        best, bs = j, sc
                if best is not None and bs > 0.35:
                    e, nxt = float(words[best]['end']), float(words[best + 1]['start'])
                    cand = [m for m, d in sil if e - 0.15 <= m <= nxt + 0.15]
                    if not cand:  # STT times can be off: snap to the nearest real pause, never cut mid-word
                        cand = sorted([m for m, d in sil if abs(m - (e + nxt) / 2) < 0.7], key=lambda m: abs(m - (e + nxt) / 2))
                    cut = cand[0] if cand else (e + nxt) / 2
                    pos = best + 1
            if cut is None:
                guess = frac * total
                cand = [m for m, d in sil if abs(m - guess) < 2.0]
                cut = min(cand, key=lambda m: abs(m - guess)) if cand else guess
            cuts.append(cut)
        if cutsA: cuts = cutsA
        if os.path.exists(f'{outd}/cuts.json'): cuts = json.load(open(f'{outd}/cuts.json'))  # manual cut times win
        bounds = [0.0] + cuts + [total]
        ok = all(bounds[i + 1] - bounds[i] > 0.9 for i in range(len(bounds) - 1))
        if ok:
            for i in range(len(texts)):
                a, b = bounds[i], bounds[i + 1]
                sh(f'ffmpeg -y -i {outd}/full.wav -ss {a:.3f} -to {b:.3f} -af "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse" {outd}/p{i}.wav')
                pieces.append({'i': i, 'dur': dur(f'{outd}/p{i}.wav'), 'src': 'gemini'})
    if not pieces and pcm:
        raise SystemExit(f'CUT_FAILED: voice is fine but cuts are wrong {[round(b, 2) for b in bounds]}; write {outd}/cuts.json by hand')
    if not pieces:  # fallback: Sarvam per scene
        for i, t in enumerate(texts):
            sarvam(t, f'{outd}/p{i}.wav')
            pieces.append({'i': i, 'dur': dur(f'{outd}/p{i}.wav'), 'src': 'sarvam'})
    json.dump(pieces, open(f'{outd}/pieces.json', 'w'), indent=1)
    print(json.dumps(pieces))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
