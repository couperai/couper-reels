import subprocess,json,sys
from vfwd import go
d,g=float(sys.argv[1]),float(sys.argv[2]);R='../d30r/'
for k,b in {'pencil':6.13,'foil':4.76}.items():
    go(f'{R}a_{k}.wav',f'{R}v_{k}.wav',f'{R}w_{k}.wav',d,g)
    for s in 'ko': go(f'{R}s_{k}_{s}.wav',f'{R}v_{k}_{s}.wav',f'{R}w_{k}_{s}.wav',d,g)
    D=json.load(open(f'{R}t_{k}.json'))['D'];c=round(b*30)/30;f=lambda a,z:f'atrim={a}:{z},asetpts=N/SR/TB,afade=t=in:d=0.012,afade=t=out:st={z-a-.02}:d=0.02'
    ln='volume=0.0dB,alimiter=limit=0.8:level=0'
    subprocess.run(f'''ffmpeg -v error -y -i {R}w_{k}.wav -i {R}w_{k}_k.wav -filter_complex "[0]asplit[a][b];[a]{f(0,c)}[x];[b]{f(c,D)}[y];[x][1][y]concat=n=3:v=0:a=1" {R}B_{k}.wav && ffmpeg -v error -y -i {R}w_{k}_o.wav -i {R}w_{k}.wav -filter_complex "[0][1]concat=n=2:v=0:a=1" {R}B_{k}_ig.wav''',shell=True,check=True)
    for v in(k,k+'_ig'): 
        I=float([l for l in subprocess.run(f'ffmpeg -hide_banner -i {R}B_{v}.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr.split('\n') if ' I: ' in l][-1].split()[1])
        subprocess.run(f'ffmpeg -v error -y -i {R}V_{v}.mp4 -i {R}B_{v}.wav -map 0:v -map 1:a -c:v copy -af "volume={-14.5-I}dB,alimiter=limit=0.84:level=0,aresample=48000" -c:a aac -b:a 192k -movflags +faststart {R}X_{v}.mp4',shell=True,check=True)
