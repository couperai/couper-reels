import numpy as np,subprocess,json
from scipy.signal import butter,sosfilt
sr=48000;END=207.0;n=int(sr*END);rng=np.random.default_rng(5)
def rd(p):
    subprocess.run(f"ffmpeg -y -v error -i {p} -ar 48000 -ac 1 -f f32le /tmp/a.f32",shell=True,check=True);return np.fromfile('/tmp/a.f32',np.float32)
v=rd('vo/vo.wav');v=np.pad(v,(0,max(0,n-len(v))))[:n]
L=np.zeros(n);Rr=np.zeros(n);mu=np.zeros((2,n))
T=lambda d:np.arange(int(d*sr))/sr
def bp(x,a,b,o=2):return sosfilt(butter(o,[a,b],'band',fs=sr,output='sos'),x)
def lp(x,a):return sosfilt(butter(2,a,'low',fs=sr,output='sos'),x)
def put(t,x,g,pan=0):
    i=int(t*sr)
    if i>=n:return
    x=x[:n-i];L[i:i+len(x)]+=x*g*(1-max(0,pan));Rr[i:i+len(x)]+=x*g*(1+min(0,pan))
def nz(d):return rng.normal(size=int(d*sr))
def bed(a,b,x,g,f=.6):
    m=int((b-a)*sr);x=np.resize(x,m).copy();k=int(f*sr);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);put(a,x,g)
# --- ambience
def room(d,a=90,b=500):x=bp(nz(d),a,b);return x/np.abs(x).max()
def crickets(d):
    t=T(d);x=np.zeros(len(t))
    for f,r,p in((4300,2.1,0),(4750,1.7,.4),(3900,2.6,.9)):x+=np.sin(2*np.pi*f*t)*(np.clip(np.sin(2*np.pi*r*t+p),.3,1)-.3)*(np.sin(2*np.pi*31*t)>0)
    return lp(x,7000)/3
def bird():
    t=T(.16);f=2600+900*np.sin(2*np.pi*rng.uniform(7,14)*t)+rng.uniform(-300,500);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.sin(np.pi*t/.16)**2
def tap(f=900):t=T(.12);return (np.sin(2*np.pi*f*t)*np.exp(-t*60)+bp(nz(.12),600,4000)*np.exp(-t*90)*.6)
def planing():t=T(.62);return bp(nz(.62),1400,6500)*np.sin(np.pi*t/.62)**1.5*.5
def sawhum(d):t=T(d);x=sum(np.sin(2*np.pi*100*k*t+k)/k for k in(1,2,3,4,6))*.3+bp(nz(d),1800,6000)*.22;return x
def step():t=T(.13);return lp(nz(.13),900)*np.exp(-t*38)*1.6
def clap():t=T(.05);return bp(nz(.05),900,4200)*np.exp(-t*110)
def paper(d=.35):t=T(d);return bp(nz(d),2500,9000)*(rng.random(len(t))>.55)*np.sin(np.pi*t/d)*.5
def vib(d=.42):t=T(d);return np.sin(2*np.pi*165*t)*(.6+.4*np.sin(2*np.pi*26*t))*np.minimum(1,np.minimum(t*30,(d-t)*30))+.3*bp(nz(d),300,1500)
def clang():t=T(1.6);return sum(np.sin(2*np.pi*f*t+f)*np.exp(-t*d)*a for f,d,a in((212,3,1),(431,4,.8),(687,5,.6),(1130,7,.4),(1790,9,.25)))*.5+lp(nz(1.6),1200)*np.exp(-t*30)
def creak(d=1.6):t=T(d);f=310+90*np.sin(2*np.pi*.7*t)+40*rng.normal(size=1);s=np.sign(np.sin(2*np.pi*np.cumsum(f*np.ones(len(t)))/sr));return bp(s,500,2600)*np.sin(np.pi*t/d)*(.5+.5*np.sin(2*np.pi*19*t))
def tick():t=T(.03);return bp(nz(.03),2200,7000)*np.exp(-t*200)
def ding(f=1175,d=1.1):t=T(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(4+3*k))/k for k in(1,2.01,3.02))
def pop():t=T(.09);return np.sin(2*np.pi*(500*t+2600*t*t))*np.exp(-t*30)
def boom():t=T(1.4);return np.sin(2*np.pi*(44*t+8*(1-np.exp(-t*14))))*np.exp(-t*3.2)
def whoosh(d=.5):t=T(d);return bp(nz(d),300,2600)*np.sin(np.pi*t/d)**2
# 1 bedroom
bed(0,20.4,crickets(8),.022);bed(0,20.4,room(9),.035)
for i in range(5):put(.15+i*.62,tick(),.3)
for t in(3.45,4.05,4.62):put(t,vib(),.2)
for t in(12.5,16.2,16.5,18.9):put(t,bird(),.05,.4)
# 2 factory day
bed(20.0,47.4,room(9,80,900),.06);
t=20.4
while t<36:put(t,planing(),.075,-.3);t+=.75
t=20.9
while t<43:put(t,tap(rng.choice([700,820,980])),.09,.4);t+=rng.choice([.42,.42,.84,1.5])
bed(21.0,29.2,sawhum(4),.02);
for a in np.arange(22,47,2.3):put(a+rng.random(),bird(),.022,.5)
# 3 desk
bed(47.2,61,room(9,80,700),.04);put(47.4,paper(.5),.12);put(49.7,ding(1568,.7),.07);put(49.8,vib(.3),.09);put(51.6,pop(),.12);put(52.3,tick(),.4)
for i in range(6):put(57.4+i*.62,tick(),.14)
# 4 saw stops
d=1.9;tt=T(d);f=np.clip(1-tt/d,0,1)**.7;x=np.sin(2*np.pi*np.cumsum(60+150*f)/sr)*f*.7+bp(nz(d),900,6000)*f*.3;put(60.6,x,.13);put(62.45,boom(),.3)
bed(62.4,73.1,room(9,80,500),.04)
for t in(65.0,65.5,66.0):put(t,step(),.09)
for t in(69.6,71.2,72.2):put(t,tap(2300),.035)
# 5 hall empty
bed(73,81.8,room(9,120,1200),.035)
for i in range(7):put(73.2+i*.55,step(),.1,-.3)
put(78.7,paper(.4),.16);put(79.05,tap(500),.12)
# phones
bed(81.5,87.2,room(9,80,900),.045)
for t in(81.6,82.05,84.3,85.55):put(t,vib(.32),.15)
# gate
bed(87,94.3,crickets(8),.02);
for i in range(9):put(87.1+i*.42,step(),.17,.4-.1*i)
put(89.7,creak(2.0),.05);put(92.35,clang(),.16);put(93.0,boom(),.2)
# rang
bed(94.1,113.8,room(9,80,600),.045);put(96.05,boom(),.26);put(101.4,pop(),.12)
for i in range(6):put(102+i*.12,tick(),.18)
put(106.1,boom(),.16);put(112.1,boom(),.3)
# raat
bed(113.6,142.9,crickets(8),.026);bed(113.6,142.9,room(9,70,300),.05)
for i in range(6):put(123.95+i*.36,step(),.1,.5-.07*i)
put(126.2,tap(1500),.05);put(142.1,boom(),.2)
# board
bed(142.7,164.1,room(9,80,900),.045)
for a in np.arange(143,164,1.9):put(a+rng.random(),bird(),.03,.4)
put(143.0,tap(600),.18)
for i in range(5):put(147.45+[0,.95,1.75,2.4,3.05][i],pop(),.11)
put(151.4,paper(.35),.14);put(153.7,paper(.6),.14);put(155.2,tap(480),.12)
# phone ui
bed(163.9,184.6,room(9,80,700),.035)
put(163.95,whoosh(.5),.12);put(166.4,ding(1319),.07);put(169.75,pop(),.22);put(169.82,ding(1568),.08);put(170.5,ding(1175),.08);put(173.1,whoosh(.4),.09);put(174.2,ding(740),.09)
put(176.6,whoosh(.5),.12);put(177.0,ding(988,1.5),.06)
for i in range(4):put(179.6+i*.28,pop(),.13)
# hall again: applause
def applause(a,b,g):
    for _ in range(int((b-a)*95)):
        t=a+rng.random()*(b-a);e=min(1,(t-a)/.8,(b-t)/1.2);put(t,clap()*rng.uniform(.4,1),g*max(0,e),rng.uniform(-.8,.8))
bed(184.4,207,room(9,150,1500),.04);applause(184.5,190.3,.05);applause(190.0,194.8,.12);applause(194.5,207,.03)
for a,q in((196.2,0),(198.4,0),(202.2,0)):put(a,pop(),.15)
# --- music: soft piano + strings, minor -> major at the turn (141 s)
def piano(f,d=3.2,g=1):
    t=T(d);return g*sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.1+.75*k))*a for k,a in((1,1),(2,.42),(3,.18),(4,.09),(5,.04)))*np.minimum(1,t*260)
def strings(fs,d):
    t=T(d);x=0
    for f in fs:
        for dt in(-.6,.0,.7):
            ph=2*np.pi*(f+dt)*t+.012*f/5*np.sin(2*np.pi*5.1*t);x=x+sum(np.sin(k*ph)/k**1.7 for k in(1,2,3,4))
    e=np.minimum(1,t/1.4)*np.minimum(1,(d-t)/1.4);return lp(x,1900)*e/len(fs)/3
N=lambda m:440*2**((m-69)/12)
def mput(t,x,g,p=0):
    i=int(t*sr)
    if i>=n:return
    x=x[:n-i];mu[0,i:i+len(x)]+=x*g*(1-max(0,p));mu[1,i:i+len(x)]+=x*g*(1+min(0,p))
mi=[[57,60,64],[53,57,60],[48,55,64],[55,59,62]];mj=[[48,55,64],[55,59,62],[57,60,64],[53,57,60]]
bar=3.9;t=.3;i=0
while t<END-2:
    maj=t>142.5;ch=(mj if maj else mi)[i%4];sad=93<t<142.5;dens=[0,2,1,2] if not sad else [0,2]
    act=not(60.3<t<62.6)and not(111.0<t<113.6)
    if act:
        mput(t,strings([N(c) for c in ch]+[N(ch[0]-12)],bar+1.3),.105 if not maj else .125)
        pat=[0,2,1,2,0,2,1,2] if maj else ([0,1,2,1] if not sad else [0,2])
        for k,q in enumerate(pat):mput(t+k*bar/len(pat),piano(N(ch[q]+12+(12 if maj and k%4==3 else 0))),.115*(1 if k==0 else .7),.25*(-1)**k)
        if maj and t>184 or 163<t<184:
            for k in range(4):
                x=T(.12);mput(t+k*bar/4,np.sin(2*np.pi*70*x)*np.exp(-x*30),.12)
    t+=bar;i+=1
def rev(x):
    y=x.copy()
    for d,g in((.031,.32),(.047,.27),(.071,.22),(.113,.17),(.173,.12),(.241,.08)):
        k=int(d*sr);y[k:]+=x[:-k]*g
    return y
mu=np.stack([rev(mu[0]),rev(mu[1])])
env=np.convolve(np.abs(v),np.ones(9600)/9600,'same');dk=1-.5*np.clip(env*9,0,1)
ch=np.stack([v*.95+L*(1-.25*np.clip(env*9,0,1))+mu[0]*dk*.9,v*.95+Rr*(1-.25*np.clip(env*9,0,1))+mu[1]*dk*.9],1)
f=np.ones(n);k=int(1.6*sr);f[-k:]=np.linspace(1,0,k);k=int(.3*sr);f[:k]=np.linspace(0,1,k);ch*=f[:,None]
ch/=max(1,np.abs(ch).max()/.96);ch.astype(np.float32).tofile('/tmp/mix.f32')
subprocess.run("ffmpeg -y -v error -f f32le -ar 48000 -ac 2 -i /tmp/mix.f32 -af loudnorm=I=-14.5:TP=-1.5:LRA=12 -ar 48000 mix.wav",shell=True,check=True)
for nm,x in(('v',v),('fx',L),('mu',mu[0]*.9)):print(nm,round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1))
