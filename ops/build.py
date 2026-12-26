"""Build one reel from a spec.
usage: python3 build.py spec.json NAME     (run with keys exported: set -a; . /home/claude/.keys.env; set +a)
spec: {"lead": optional, "accent": "#F26B1D", "caption": "...", "scenes": [ReelAuto scene fields + "say"]}
Output: /home/claude/out/auto/NAME.mp4, NAME_cover.jpg, NAME_caption.txt
"""
import os, sys, json, subprocess, math
sys.path.insert(0, os.path.dirname(__file__))
import voice

REEL = '/home/claude/reel'; OUT = '/home/claude/out/auto'
B = '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell'
FPS = 30; LEAD = 0.06; TAIL = 0.14

def sh(c, check=True):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if check and r.returncode:
        print(r.stderr[-1500:]); raise SystemExit(c)
    return r

def sfx(outd):
    # whoosh + soft music bed, made locally
    sh(f'ffmpeg -y -f lavfi -i "anoisesrc=d=0.45:c=pink:a=0.5" -af "highpass=f=600,lowpass=f=5000,afade=t=in:d=0.2,afade=t=out:st=0.2:d=0.25,volume=0.35" -ar 24000 {outd}/whoosh.wav')
    sh(f'ffmpeg -y -f lavfi -i "sine=f=110:d=90" -f lavfi -i "sine=f=164.8:d=90" -f lavfi -i "sine=f=220:d=90" -filter_complex "[0][1][2]amix=inputs=3,volume=0.6,tremolo=f=2:d=0.3,lowpass=f=900" -ar 24000 {outd}/bed.wav')

def s0(S, i): return not S['scenes'][i].get('end')

def toon(S, name, vd, pieces):
    # FREE Toon template (default since 19 Dec): code-drawn cartoon scenes, upbeat bed, whoosh+pop per cut
    T = '/home/claude/toon'
    d = [round(LEAD + p['dur'] + 0.25, 2) for p in pieces]
    if S['scenes'][-1].get('cta') or S['scenes'][-1].get('kind') == 'end' or S['scenes'][-1].get('end'): d[-1] = max(d[-1] + 1.2, 4.2)
    scenes = []
    import wave, numpy as np
    for i, (s, du) in enumerate(zip(S['scenes'], d)):
        s2 = {k: v for k, v in s.items() if k != 'say'}; s2['dur'] = du
        try:  # 21 Dec: per-frame voice loudness so the presenter 'talks'
            w = wave.open(f'{vd}/p{i}.wav'); sr = w.getframerate(); ch = w.getnchannels(); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
            if ch > 1: x = x.reshape(-1, ch).mean(1)
            hop = sr // 30; env = [float(np.sqrt(np.mean(x[j:j + hop] ** 2))) for j in range(0, len(x), hop)]
            m = max(env) or 1; lead = int((LEAD + 0.1) * 30)
            s2['amp'] = [0.0] * lead + [round(min(1, e / m * 1.3), 2) for e in env]
        except Exception as e:
            pass
        scenes.append(s2)
    tot = sum(d); bd = {'kathputli': ('folk.wav', 0.30), 'doodle': ('uke.wav', 0.30)}.get(S.get('template')); ins = [f'-i {T}/' + (bd[0] if bd else 'drums.wav'), f'-i {T}/bass.wav']; flt = [f'[0]atrim=0:{tot:.2f},volume={bd[1] if bd else 0.22}[d]', f'[1]atrim=0:{tot:.2f},volume={0 if bd else 0.18}[b]']; mix = ['[d]', '[b]']; k = 2; at = 0
    for i, du in enumerate(d):
        ins.append(f'-i {vd}/p{i}.wav'); flt.append(f'[{k}]adelay={int((at + 0.1) * 1000)}:all=1,volume=1.7[v{i}]'); mix.append(f'[v{i}]'); k += 1
        if i: ins.append(f'-i {T}/whoosh.wav'); flt.append(f'[{k}]adelay={int(max(0, at - 0.25) * 1000)}:all=1,volume=0.6[w{i}]'); mix.append(f'[w{i}]'); k += 1
        ins.append(f'-i {T}/pop.wav'); flt.append(f'[{k}]adelay={int((at + 0.15) * 1000)}:all=1[p{i}]'); mix.append(f'[p{i}]'); k += 1
        for j, tt in enumerate((0.7, 1.3)):  # 23 Dec: extra pops as graphics build
            ins.append(f'-i {T}/pop.wav'); flt.append(f'[{k}]adelay={int((at + tt) * 1000)}:all=1,volume=0.45[q{i}_{j}]'); mix.append(f'[q{i}_{j}]'); k += 1
        if S.get('template') == 'doodle' and s0(S, i):  # pen scratch while drawing
            for tt in (0.35, 1.0, 1.7):
                ins.append(f'-i {T}/scratch.wav'); flt.append(f'[{k}]adelay={int((at + tt) * 1000)}:all=1,volume=0.16[sc{i}_{int(tt*100)}]'); mix.append(f'[sc{i}_{int(tt*100)}]'); k += 1
        if i == 0:  # 23 Dec: impact on frame 0 for the hook
            for nm in ('kick', 'clap'):
                ins.append(f'-i {T}/{nm}.wav'); flt.append(f'[{k}]volume=1.1[h{nm}]'); mix.append(f'[h{nm}]'); k += 1
        if S['scenes'][i].get('twist'):  # 23 Dec: riser into the twist + hit
            ins.append(f'-i {T}/riser.wav'); flt.append(f'[{k}]adelay={int(max(0, at - 1.15) * 1000)}:all=1,volume=0.8[r{i}]'); mix.append(f'[r{i}]'); k += 1
            ins.append(f'-i {T}/kick.wav'); flt.append(f'[{k}]adelay={int(at * 1000)}:all=1,volume=1.2[t{i}]'); mix.append(f'[t{i}]'); k += 1
        if (lambda b: isinstance(b, dict) and b.get('tone') == 'gain')(S['scenes'][i].get('badge')) or (S['scenes'][i].get('stat') or {}).get('tone') == 'gain':  # 20 Dec: cash-register ping on green result
            ins.append(f'-i {T}/cha.wav'); flt.append(f'[{k}]adelay={int((at + 1.2) * 1000)}:all=1,volume=0.8[c{i}]'); mix.append(f'[c{i}]'); k += 1
        at += du
    open(f'{vd}/mix.txt', 'w').write(';'.join(flt) + ';' + ''.join(mix) + f'amix=inputs={len(mix)}:normalize=0,afade=t=out:st={tot - 1.2:.2f}:d=1.2,loudnorm=I=-14:TP=-1.5[o]')
    sh(f'ffmpeg -y {" ".join(ins)} -filter_complex_script {vd}/mix.txt -map "[o]" -t {tot:.2f} -c:a aac -b:a 192k {vd}/mix.m4a')
    props = {'brand': S.get('brand', 'COUPER AI'), 'scenes': scenes, 'theme': S.get('theme', 'yellow'), 'capStyle': S.get('capStyle', 'karaoke')}
    comp = {'explain': 'Explain', 'kinetic': 'Kinetic', 'desk': 'Desk', 'system3d': 'System3D', 'doodle': 'Doodle', 'kathputli': 'Kathputli'}.get(S.get('template'), 'Toon')
    for k in ('handle', 'chip', 'look', 'accent', 'presenter', 'palette', 'stages', 'show'):
        if k in S: props[k] = S[k]
    json.dump(props, open(f'{vd}/props.json', 'w'), ensure_ascii=False)
    gl = '--gl=angle ' if comp == 'System3D' else ''
    sh(f'cd {REEL} && npx remotion render src/index.ts {comp} {vd}/v.mp4 --props={vd}/props.json --codec=h264 --crf=20 --muted --concurrency=2 {gl}--browser-executable={B} --log=error')
    sh(f'ffmpeg -y -i {vd}/v.mp4 -i {vd}/mix.m4a -map 0:v -map 1:a -c:v copy -c:a aac -shortest -movflags +faststart {OUT}/{name}.mp4')
    cov = S.get('cover_t', round(sum(d[:2]) + 1.2, 2))
    sh(f'ffmpeg -y -ss {cov} -i {OUT}/{name}.mp4 -frames:v 1 -q:v 2 {OUT}/{name}_cover.jpg')
    if S.get('thumb'):  # 22 Dec: designed cover (thumbnail) for every reel
        tp = dict(S['thumb']); tp.setdefault('presenter', S.get('presenter', 'av_orange_full'))
        json.dump(tp, open(f'{vd}/thumb.json', 'w'), ensure_ascii=False)
        sh(f'cd {REEL} && npx remotion still src/index.ts {'DThumb' if S.get('template') == 'desk' else 'KThumb'} {vd}/thumb.png --props={vd}/thumb.json --browser-executable={B} --log=error')
        sh(f'ffmpeg -y -i {vd}/thumb.png -q:v 2 {OUT}/{name}_cover.jpg')
    open(f'{OUT}/{name}_caption.txt', 'w').write(S.get('caption', ''))
    print('DONE', f'{OUT}/{name}.mp4', f'{tot:.1f}s', [p['src'] for p in pieces][:1])

def main(spec_path, name):
    S = json.load(open(spec_path))
    vd = f'/home/claude/series/v_{name}'; os.makedirs(OUT, exist_ok=True)
    # 21 Dec: drop cached voice if the spoken text changed (old audio was reused once and still said 'POV')
    import hashlib, shutil
    hv = hashlib.md5(json.dumps([sc.get('say', sc.get('cap', '')) for sc in S['scenes']], ensure_ascii=False).encode()).hexdigest()
    if os.path.isdir(vd) and open(f'{vd}/say.md5').read().strip() != hv if os.path.exists(f'{vd}/say.md5') else os.path.isdir(vd) and False:
        shutil.rmtree(vd)
    os.makedirs(vd, exist_ok=True); open(f'{vd}/say.md5', 'w').write(hv)
    pieces = voice.main(spec_path, vd) or json.load(open(f'{vd}/pieces.json'))
    pieces = json.load(open(f'{vd}/pieces.json'))
    if S.get('template') in ('toon', 'explain', 'kinetic', 'desk', 'system3d', 'doodle', 'kathputli'):
        return toon(S, name, vd, pieces)
    sfx(vd)
    t = 0.0; inputs = []; filt = []; scenes = []
    for i, s in enumerate(S['scenes']):
        d = pieces[i]['dur']
        frames = max(int(math.ceil((LEAD + d + TAIL) * FPS)), int((3.6 if s.get('type') == 'cta' else 2.0) * FPS))
        s2 = {k: v for k, v in s.items() if k != 'say'}; s2['dur'] = frames; scenes.append(s2)
        inputs.append(f'-i {vd}/p{i}.wav'); filt.append(f'[{len(inputs) - 1}]adelay={int((t + LEAD) * 1000)}:all=1,volume=1.6[v{i}]')
        inputs.append(f'-i {vd}/whoosh.wav'); filt.append(f'[{len(inputs) - 1}]adelay={int(max(0, t - 0.1) * 1000)}:all=1[w{i}]')
        t += frames / FPS
    n = len(inputs); inputs.append(f'-i {vd}/bed.wav')
    filt.append(f'[{n}]atrim=0:{t:.2f},volume=0.16,afade=t=out:st={t - 1.5:.2f}:d=1.5[bed]')
    mixin = ''.join(f'[v{i}][w{i}]' for i in range(len(S['scenes']))) + '[bed]'
    filt.append(f'{mixin}amix=inputs={len(S["scenes"]) * 2 + 1}:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5[out]')
    sh(f'ffmpeg -y {" ".join(inputs)} -filter_complex "{";".join(filt)}" -map "[out]" -t {t:.2f} -c:a aac -b:a 192k {vd}/mix.m4a')
    comp = 'ReelAuto'
    props = {'accent': S.get('accent', '#F26B1D'), 'handle': 'Couper Ai', 'dark': S.get('dark', False), 'story': S.get('story', True), 'scenes': scenes}
    if S.get('template') == 'bold':
        comp = 'HireBold'; props = {'brand': S.get('brand', 'COUPER AI'), 'tag': S.get('tag', 'SALES PARTNER HIRING'), 'marquee': S.get('marquee', 'SALES · PARTNER · ₹30K · JOB ·'), 'scenes': scenes}
    json.dump(props, open(f'{vd}/props.json', 'w'), ensure_ascii=False)
    sh(f'cd {REEL} && npx remotion render src/index.ts {comp} {vd}/v.mp4 --props={vd}/props.json --codec=h264 --crf=19 --muted --concurrency=2 --gl=angle --browser-executable={B} --log=error')
    sh(f'ffmpeg -y -i {vd}/v.mp4 -i {vd}/mix.m4a -map 0:v -map 1:a -c:v copy -c:a aac -shortest -movflags +faststart {OUT}/{name}.mp4')
    sh(f'ffmpeg -y -ss 1.2 -i {OUT}/{name}.mp4 -frames:v 1 -q:v 2 {OUT}/{name}_cover.jpg')
    open(f'{OUT}/{name}_caption.txt', 'w').write(S.get('caption', ''))
    print('DONE', f'{OUT}/{name}.mp4', f'{t:.1f}s', [p['src'] for p in pieces][:1])

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
