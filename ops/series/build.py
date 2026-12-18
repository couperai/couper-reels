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

def main(spec_path, name):
    S = json.load(open(spec_path))
    vd = f'/home/claude/series/v_{name}'; os.makedirs(OUT, exist_ok=True)
    pieces = voice.main(spec_path, vd) or json.load(open(f'{vd}/pieces.json'))
    pieces = json.load(open(f'{vd}/pieces.json'))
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
