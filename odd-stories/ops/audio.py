import numpy as np,wave,subprocess
SR=48000;D=15.0;N=int(SR*D);rng=np.random.default_rng(4)
subprocess.run('ffmpeg -v error -y -i vo1.wav -ar 48000 -ac 1 -f f32le vo.f32',shell=True)
vo=np.fromfile('vo.f32',np.float32)
seg=[(.289,1.394,.10),(1.873,2.469,1.40),(2.925,3.953,2.50),(4.709,5.984,3.95),(6.528,9.666,5.45),(9.879,10.673,8.53),(11.186,12.084,9.60),(12.563,13.695,10.70),(14.370,15.148,12.05),(15.555,16.655,13.05)]
v=np.zeros(N,np.float32)
for i,(a,b,t) in enumerate(seg):
    a=max(0,a-.03);b=b+.06;vo[int(a*SR):int(b*SR)].tofile('x.f32')
    subprocess.run('ffmpeg -v error -y -f f32le -ar 48000 -ac 1 -i x.f32 -af atempo=1.06 -f f32le y.f32',shell=True)
    y=np.fromfile('y.f32',np.float32).copy();f=int(.012*SR);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);p=int((t-.028)*SR);y=y[:N-p];v[p:p+len(y)]+=y;print(i,t,round(t+len(y)/SR-.08,2))
v/=np.abs(v).max()
rms=np.sqrt(np.convolve(v**2,np.ones(4800)/4800,'same'))
fx=np.zeros(N,np.float32);mu=np.zeros(N,np.float32);T=lambda d:np.arange(int(d*SR))/SR
def add(b,t,x,g): p=int(t*SR);x=x[:max(0,N-p)];b[p:p+len(x)]+=(x*g).astype(np.float32)
def lp(x,fc):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(f/fc)**4),len(x))
def bp(x,a,b): 
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X*np.exp(-((np.log(np.maximum(f,1)/np.sqrt(a*b)))/(np.log(b/a)/2))**2),len(x))
nz=lambda d:rng.standard_normal(int(d*SR))
def click(p=1): t=T(.09);return (np.sin(2*np.pi*1900*p*t)*np.exp(-t*160)+.8*np.sin(2*np.pi*420*p*t)*np.exp(-t*60)+.5*bp(nz(.09),1500,6000)*np.exp(-t*220))
def whoosh(d=.32,a=400,b=3000): t=T(d);return bp(nz(d),a,b)*np.sin(np.pi*t/d)**2*2
def boom(d=1.2,f0=95,f1=38): t=T(d);f=f1+(f0-f1)*np.exp(-t*9);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*3.2)
def ding(f): t=T(.7);return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*q) for k,a,q in((1,1,6),(2.01,.4,9),(3.02,.2,14)))
def tick(h): t=T(.04);return np.sin(2*np.pi*h*t)*np.exp(-t*170)
def pop(): t=T(.12);return np.sin(2*np.pi*np.cumsum(300+900*np.exp(-t*30))/SR)*np.exp(-t*28)
# street bed
bed=lp(nz(D),420)*.9+bp(nz(D),700,1800)*.15;env=np.interp(np.arange(N)/SR,[0,5.35,6.95,7.05,10.55,10.65,11.9,12.0,15],[1,1,1.2,.25,.2,1,1,.35,.3]);fx+=(bed/np.std(bed)*.012*env).astype(np.float32)
def horn(f,d): t=T(d);e=np.minimum(1,np.minimum(t/.02,(d-t)/.05));return lp(sum(np.sign(np.sin(2*np.pi*f*r*t)) for r in(1,1.26)),1600)*e
add(fx,1.86,horn(392,.13),.035);add(fx,2.02,horn(392,.22),.035);add(fx,6.45,horn(330,.25),.03)
add(fx,.50,click(),.55);add(fx,.86,click(1.25),.28);add(fx,.02,whoosh(.4,250,1500),.12)
for k in range(5): add(fx,1.35+.24*k,tick(1500 if k%2 else 1150),.22)
add(fx,2.69,ding(1175),.16);add(fx,2.80,ding(1568),.15);add(fx,3.10,pop(),.22)
add(fx,3.80,whoosh(.25),.10);add(fx,4.13,boom(),.60)
t=T(.5);add(fx,3.86,np.sin(2*np.pi*np.cumsum(700*np.exp(-t*2.6))/SR)*np.exp(-t*3)*.6,.10)
for a in(5.27,6.92,9.37,10.52,11.87): add(fx,a,whoosh(.28,350,2600),.16)
for k in range(5): add(fx,5.52+.385*k,click(1.1),.13)
add(fx,8.42,click(.6),.5);t=T(.7);add(fx,8.46,np.sin(2*np.pi*np.cumsum(240*np.exp(-t*3.2)+30)/SR)*np.exp(-t*3),.42);add(fx,8.45,bp(nz(.25),2500,8000)*np.exp(-T(.25)*18),.12)
add(fx,9.55,whoosh(.35,1500,7000),.12);add(fx,9.96,boom(.5,150,70),.35)
for k in range(10): add(fx,10.64+.1*k,click(1+.02*k),.20)
add(fx,12.02,click(1.6),.3);add(fx,13.07,whoosh(.2,900,5000),.12);add(fx,13.30,pop(),.25);add(fx,13.32,ding(2093),.05);add(fx,14.12,boom(1.0,80,34),.55)
# music: plucked mystery groove 116bpm Dm
B=60/116;hz=lambda m:440*2**((m-69)/12)
def pl(m,d=.42,b=9): t=T(d);return sum(np.sin(2*np.pi*hz(m)*k*t)/k**1.3*np.exp(-t*(b+3*k)) for k in range(1,7))
def bass(m,d=.36): t=T(d);return lp(np.sin(2*np.pi*hz(m)*t)+.35*np.sin(4*np.pi*hz(m)*t),900)*np.exp(-t*5)
def hat(): return bp(nz(.05),6000,14000)*np.exp(-T(.05)*90)
def kick(): t=T(.22);return np.sin(2*np.pi*np.cumsum(45+90*np.exp(-t*35))/SR)*np.exp(-t*14)
pat=[62,69,65,69,62,70,65,69];bs=[38,38,41,38,36,36,34,37]
k=0;tt=0
while tt<D:
    stop=3.84<tt<5.30 or 11.8<tt<13.0 or tt>14.1
    if not stop:
        add(mu,tt,pl(pat[k%8]+(12 if (k//8)%2 and k%4==3 else 0)),.17)
        if k%2==0: add(mu,tt,bass(bs[(k//2)%8]),.42);add(mu,tt,kick(),.42)
        add(mu,tt+B/4,hat(),.05);add(mu,tt,hat(),.03)
        if k%4==2: add(mu,tt,bp(nz(.12),1200,5000)*np.exp(-T(.12)*32),.14)
    k+=1;tt=k*B/2
def drone(a,b,m): t=T(b-a);e=np.minimum(1,np.minimum(t/.25,(b-a-t)/.2));return sum(np.sin(2*np.pi*hz(m+q)*t+q) for q in(0,.08,7.02,12.05))*e*(1+.3*np.sin(2*np.pi*5*t))
add(mu,4.12,drone(4.12,5.4,38),.06);add(mu,11.85,drone(11.85,15,38),.075);t=T(1.0);add(mu,12.98,bp(nz(1.0),300,2200)*(t/1.0)**2.4,.12)
duck=1-.58*np.clip(rms/.12,0,1);duck=np.convolve(duck,np.ones(3600)/3600,'same')
mix=v*.86+fx*.85+mu*duck*.62
f=int(.12*SR);mix[-f:]*=np.linspace(1,0,f)
w=wave.open('mix_raw.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(mix/np.abs(mix).max()*.9,-1,1)*32767).astype('<i2').tobytes());w.close()
subprocess.run('ffmpeg -v error -y -i mix_raw.wav -af "loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000" -ac 2 mix.wav',shell=True)
