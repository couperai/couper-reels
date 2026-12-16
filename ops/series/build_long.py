"""Build a long 16:9 video. usage: python3 build_long.py long_spec.json NAME
spec: {"title","accent","lead"?, "parts":[ {"scenes":[LongScene + cap(=voice)]}, ... ]}  (each part = one Gemini take, keep <= ~6 scenes / 90 s)
Output /home/claude/out/long/NAME.mp4 + NAME_chapters.txt (YouTube chapters)."""
import os, sys, json, math, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import voice, build

OUT = '/home/claude/out/long'; FPS = 30; LEAD = 0.08; TAIL = 0.22

def main(spec_path, name):
    S = json.load(open(spec_path)); os.makedirs(OUT, exist_ok=True)
    root = f'/home/claude/series/L_{name}'; os.makedirs(root, exist_ok=True)
    pieces = []  # (wav, dur)
    scenes = []
    for k, part in enumerate(S['parts']):
        sp = f'{root}/part{k}.json'
        json.dump({'lead': S.get('lead', 'Say in a warm, clear, confident Hindi explainer voice for a YouTube tutorial, natural pace, short pause between paragraphs:'), 'scenes': part['scenes']}, open(sp, 'w'), ensure_ascii=False)
        vd = f'{root}/v{k}'
        if not os.path.exists(f'{vd}/pieces.json'):
            voice.main(sp, vd)
        for p in json.load(open(f'{vd}/pieces.json')):
            pieces.append((f'{vd}/p{p["i"]}.wav', p['dur']))
        scenes += part['scenes']
    build.sfx(root)
    t = 0.0; inputs = []; filt = []; out_scenes = []; chapters = []
    for i, (s, (wav, d)) in enumerate(zip(scenes, pieces)):
        frames = max(int(math.ceil((LEAD + d + TAIL) * FPS)), int(2.4 * FPS))
        if s.get('chapter'):
            chapters.append(f'{int(t // 60)}:{int(t % 60):02d} {s["chapter"]}')
        s2 = dict(s); s2['dur'] = frames; out_scenes.append(s2)
        inputs.append(f'-i {wav}'); filt.append(f'[{len(inputs) - 1}]adelay={int((t + LEAD) * 1000)}:all=1,volume=1.6[v{i}]')
        t += frames / FPS
    n = len(inputs); inputs.append(f'-i {root}/bed.wav')
    filt.append(f'[{n}]aloop=loop=-1:size=2e6,atrim=0:{t:.2f},volume=0.08,afade=t=out:st={t - 2:.2f}:d=2[bed]')
    filt.append(''.join(f'[v{i}]' for i in range(len(scenes))) + f'[bed]amix=inputs={len(scenes) + 1}:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5[out]')
    open(f'{root}/filter.txt', 'w').write(';'.join(filt))
    build.sh(f'ffmpeg -y {" ".join(inputs)} -filter_complex_script {root}/filter.txt -map "[out]" -t {t:.2f} -c:a aac -b:a 192k {root}/mix.m4a')
    props = {'accent': S.get('accent', '#F26B1D'), 'title': S.get('title', ''), 'scenes': out_scenes}
    json.dump(props, open(f'{root}/props.json', 'w'), ensure_ascii=False)
    build.sh(f'cd {build.REEL} && npx remotion render src/index.ts LongAuto {root}/v.mp4 --props={root}/props.json --codec=h264 --crf=21 --muted --concurrency=2 --gl=angle --browser-executable={build.B} --log=error')
    build.sh(f'ffmpeg -y -i {root}/v.mp4 -i {root}/mix.m4a -map 0:v -map 1:a -c:v copy -c:a aac -shortest -movflags +faststart {OUT}/{name}.mp4')
    if chapters and not chapters[0].startswith('0:00'):
        chapters[0] = '0:00 ' + chapters[0].split(' ', 1)[1]
    open(f'{OUT}/{name}_chapters.txt', 'w').write('\n'.join(chapters))
    print('DONE', f'{OUT}/{name}.mp4', f'{t:.1f}s'); print('\n'.join(chapters))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
