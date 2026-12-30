# splice: base mix + inserted hook/loop segments (own drone + sfx)
exec(open('d30raud.py').read().split("if __name__=='__main__'")[0])
import subprocess,wave,json
def seg(k,D,fx,cue):
    global mu
    L=AL[k]['L'];y=rd(f'ffmpeg -v error -i ../d30r/v_{k}.wav -f f32le -');y=y/np.sqrt((y[np.abs(y)>.02]**2).mean())*.16;N=int(D*SR);V_=np.zeros(N,np.float32);p=int(.05*SR);V_[p:p+len(y)]+=y[:N-p];X=np.zeros(N,np.float32)
    def A2(t,x,g): p=int(max(t,0)*SR);x=x[:max(0,N-p)];X[p:p+len(x)]+=(x*g*.36).astype(np.float32)
    w=lambda s:[q for q in list(L.values())[0] if q[0].lower().startswith(s)][0][1]+.05
    fx(A2,w,D);t=T(D);m=V_+X;q=wave.open('/tmp/s.wav','wb');q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(m/np.abs(m).max()*.92,-1,1)*32767).astype('<i2').tobytes());q.close()
    subprocess.run(f'ffmpeg -v error -y -i /tmp/s.wav -af "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140:makeup=2,loudnorm=I=-14:TP=-1.3:LRA=8,aresample=48000,atrim=0:{D},apad=whole_dur={D},afade=t=out:st={D-.03}:d=0.03" -ac 2 ../d30r/s_{k}.wav',shell=True)
    n='o' if 'o' in L else 'k';json.dump(dict(D=D,caps=chunk([(a,b+.05,c+.05) for a,b,c in L[n]])),open(f'../d30r/t_{k}.json','w'))
def low(A2,D,f=55,g=.05): t=T(D);A2(0,(np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.5*t)+.3*np.sin(2*np.pi*f*2.02*t))*np.minimum(1,t/.15)*np.minimum(1,(D-t)/.1),g*3)
def po(A2,w,D):
    A2(0,boom(.8,190,40),1.0);A2(0,whoosh(.45,5000,300),.5);A2(.02,chime([88,91,96],.04),.22);low(A2,D,49);A2(w('pencil')-.04,pop(),.4);A2(w('never')-.03,snap(.4),.5);A2(w('never'),boom(.6,170,45),.6)
    for q in range(6): A2(.3+.33*q,tick(1100),.3)
def pk(A2,w,D):
    A2(.45,whoosh(.4,300,3500),.4);A2(1.36,chime([88,93],.05),.18)
    low(A2,D,46);A2(0,whoosh(.3,300,2500),.3)
    for q in range(8): A2(.1+.36*q,tick(900 if q%2 else 1200),.4)
    A2(w('clue')-.03,ding(1047),.16);A2(w('right')-.03,pop(),.45);A2(w("i'll")-.03,chime([76,79,83],.09),.14)
def fo_(A2,w,D):
    A2(0,squish(),.5);A2(0,boom(.5,150,50),.7);low(A2,D,52)
    for q in range(6): A2(.12+.30*q,squeak(500+90*q,1),.06);A2(.1+.30*q,squish(),.16+.02*q)
    A2(1.98,snap(.5),1.0);A2(1.98,spring(),.22);A2(1.98,boom(.6,180,46),.8);A2(2.35,squish(),.3)
def fk(A2,w,D):
    low(A2,D,46);A2(0,whoosh(.3,300,2500),.3);A2(.16,thud(),.8)
    for q in range(9): A2(.2+.36*q,tick(900 if q%2 else 1200),.4)
    A2(w('wrong')-.03,buzz(.3),.09);A2(w('wait')-.03,chime([76,79,83],.09),.16)
seg('pencil_o',2.42,po,0);seg('pencil_k',3.14,pk,0);seg('foil_o',2.96,fo_,0);seg('foil_k',3.48,lambda A2,w,D:(fo_(A2,w,D),A2(w('wait')-.03,chime([76,79,83],.09),.18)),0)
B={'pencil':6.13,'foil':4.76}
for k,b in B.items():
    D=json.load(open(f'../d30r/t_{k}.json'))['D'];c=round(b*30)/30
    f=lambda a,z,fi=0.012:f'atrim={a}:{z},asetpts=N/SR/TB,afade=t=in:d={fi},afade=t=out:st={z-a-.02}:d=0.02'
    subprocess.run(f'''ffmpeg -v error -y -i ../d30r/a_{k}.wav -i ../d30r/s_{k}_k.wav -filter_complex "[0]asplit[a][b];[a]{f(0,c)}[x];[b]{f(c,D)}[y];[x][1][y]concat=n=3:v=0:a=1" ../d30r/A_{k}.wav && ffmpeg -v error -y -i ../d30r/s_{k}_o.wav -i ../d30r/a_{k}.wav -filter_complex "[0][1]concat=n=2:v=0:a=1" ../d30r/A_{k}_ig.wav''',shell=True,check=True)
    print(k,c,subprocess.run(f'for q in A_{k} A_{k}_ig; do ffprobe -v error -show_entries format=duration -of csv=p=0 ../d30r/$q.wav; done',shell=True,capture_output=True,text=True).stdout)
