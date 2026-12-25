import numpy as np,wave,subprocess,json
from tl import *
SR=48000;D=TOTAL;N=int(SR*D);rng=np.random.default_rng(4)
T_=T
fx=np.zeros(N,np.float32);mu=np.zeros(N,np.float32);v=np.zeros(N,np.float32);amb=np.zeros(N,np.float32)
T=lambda d:np.arange(int(d*SR))/SR
def add(b,t,x,g): p=int(max(t,0)*SR);x=x[:max(0,N-p)];b[p:p+len(x)]+=(x*g).astype(np.float32)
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
B=60/116;hz=lambda m:440*2**((m-69)/12)
def pl(m,d=.42,b=9): t=T(d);return sum(np.sin(2*np.pi*hz(m)*k*t)/k**1.3*np.exp(-t*(b+3*k)) for k in range(1,7))
def bass(m,d=.36): t=T(d);return lp(np.sin(2*np.pi*hz(m)*t)+.35*np.sin(4*np.pi*hz(m)*t),900)*np.exp(-t*5)
def hat(): return bp(nz(.05),6000,14000)*np.exp(-T(.05)*90)
def kick(): t=T(.22);return np.sin(2*np.pi*np.cumsum(45+90*np.exp(-t*35))/SR)*np.exp(-t*14)

import os
def rd(c,filt=''):
    p=subprocess.run(c,shell=True,capture_output=True).stdout;return np.frombuffer(p,np.float32).copy()
for c in range(6):
    y=rd(f'ffmpeg -v error -i ch{c}.wav -ar 48000 -ac 1 -af atempo={SP},highpass=f=70 -f f32le -');e=min(len(y),int((ends[c]/SP+.12)*SR));y=y[:e];f=int(.02*SR);y[-f:]*=np.linspace(1,0,f);y/=np.sqrt((y[np.abs(y)>.02]**2).mean());p=int(OFF[c]*SR);v[p:p+len(y)]+=y
v*=.16
smp=rd('ffmpeg -v error -i ../mix.wav -ar 48000 -ac 1 -f f32le -')
rms=np.sqrt(np.convolve(v**2,np.ones(4800)/4800,'same'))
SEQL=json.load(open('seq.json'));S0={n:a for n,a,b in SEQL};S1={n:b for n,a,b in SEQL}
A=lambda t,x,g:add(fx,t,x,g)
def env(a,b,f=.12): 
    e=np.zeros(N,np.float32);t=np.arange(N)/SR;return np.clip(np.minimum((t-a)/f,(b-t)/f),0,1)
def horn(f,d): t=T(d);e=np.minimum(1,np.minimum(t/.02,(d-t)/.05));return lp(sum(np.sign(np.sin(2*np.pi*f*r*t)) for r in(1,1.26)),1600)*e
def step(): t=T(.09);return bp(nz(.09),200,1400)*np.exp(-t*60)+.6*np.sin(2*np.pi*110*t)*np.exp(-t*50)
def spring(): t=T(.4);return np.sin(2*np.pi*np.cumsum(300+260*np.sin(2*np.pi*9*t)*np.exp(-t*5))/SR)*np.exp(-t*7)
def chime(ms,gap=.09): 
    o=np.zeros(int((len(ms)*gap+.8)*SR));
    for i,m in enumerate(ms): x=ding(hz(m));p=int(i*gap*SR);o[p:p+len(x)]+=x[:len(o)-p]
    return o
def cash(): return np.concatenate([click(1.3),np.zeros(int(.03*SR)),chime([96,100],.05)])
def buzz(d=.35): t=T(d);return lp(np.sign(np.sin(2*np.pi*98*t)),900)*np.minimum(1,(d-t)/.05)
def paper(): t=T(.35);return bp(nz(.35),1500,8000)*(np.sin(np.pi*t/.35)**2)
def hiss(d): t=T(d);return bp(nz(d),2500,11000)*np.minimum(1,np.minimum(t/.08,(d-t)/.3))
# ambience
noise=nz(D);street=lp(noise,420)*.9+bp(noise,700,1800)*.15;street/=np.std(street);room=lp(noise,240);room/=np.std(room)
st=['A1','A2','A4','A5','A6','A7','A8','B1','B6','C5','D1','E6','F5','F6','F7'];nt=['C1','C2','F1','F2','F3']
for n in S0:
    e=env(S0[n]-.04,S1[n]+.04,.08);amb+=(street*(.012 if n in st else .005 if n in nt else 0)+room*(0 if n in st+nt else .006))*e
# cuts
wh=[a for n,a,b in SEQL]
for k,a in enumerate(wh): A(a-.09,whoosh(.24,350,2400+300*(k%4)),.10)
for c in range(1,6): A(OFF[c]-.42,whoosh(.6,250,3200),.32)
TT=T_
# A
A(TW('a1','used')+.05,click(1.1),.4);A(TW('a1','work')+.1,chime([76,81,85],.07),.10)
A(S0['A2']+.03,pop(),.25);A(S0['A2']+.3,horn(262,.18),.04);A(TW('a2','Henry'),pop(),.22);A(TW('a2','idea'),chime([79,83,86,91],.06),.13)
A(S0['A4'],whoosh(1.6,150,900),.18);A(S0['A4']+1.7,whoosh(1.5,150,900),.16)
for q in range(4): A(S0['A5']+.1+.23*q,step(),.3)
A(TW('a4','push')+.22,click(),.55)
for q in range(9): A(S0['A6']+.08+.14*q,tick(1300 if q%2 else 1000),.16)
A(S0['A6']+1.0,click(.8),.3);A(S0['A6']+1.60,click(.7),.3);A(S0['A7']+.02,bp(nz(.5),900,3200)*np.exp(-T(.5)*5),.14)
for q in range(8): A(S0['A7']+.2+.285*q,step(),.28)
A(TW('a6','you'),chime([72,76,79,84,88],.08),.13);A(TW('a6','powerful'),boom(.8,110,50),.3)
# B
for q in range(5): A(S0['B1']+.1+.37*q,horn([330,392,294,440,350][q],.16+.05*(q%2)),.045)
for q in range(8): A(S0['G_cars']+.5+.12*q,pop(),.08)
A(TW('b2','seven')+1.1,ding(880),.10)
for q in range(11): A(TW('b2','By')+.45+.12*q,pop(),.09)
A(TW('b2','million')+.1,boom(.7,120,50),.32);A(TW('b2','holiday'),horn(392,.12),.05)
for q in range(9): A(S0['B3']+.1+.2*q,tick(1700+200*(q%3)),.10)
for q in range(12): A(S0['G_grid']+.1+.24*q,tick(1200 if q%2 else 1500),.15)
a,b=TW('b4','one'),TW('b4','Off')
for q in range(5): A(a+(b-a)*q/4+.05,click(.75),.5)
A(b+.12,np.sin(2*np.pi*np.cumsum(260*np.exp(-T(.8)*3)+34)/SR)*np.exp(-T(.8)*3),.35)
A(TT('b5')+.05,ding(196),.35);A(TT('b5')+1.7,ding(196),.28)
t0=TW('b6','tested')
for q in range(32): A(t0+.33+.055*q,click(.55+.01*q),.10)
A(TW('b6','One')-.02,chime([84,88,91],.05),.16);
# C
A(TW('c1','Remember'),spring(),.10);A(TT('c2'),pop(),.25);A(TW('c2','About')+.05,whoosh(.35,600,4000),.25);A(TW('c2','million'),cash(),.22)
A(TW('c3','million'),cash(),.16);A(TW('c3','nothing')+.2,spring(),.07);A(TW('c4','better')-.35,whoosh(.3),.12)
for q in range(20): A(S0['C5']+.1+.2*q,click(1+.03*(q%3)),.16)
# D
A(S0['D2']+.02,ding(1047),.18)
for h in(TW('d2','hit')+.25,TW('d2','hit',1)+.1,TW('d2','hit',1)+.35,TW('d2','hit',1)+.6,TW('d2','hit',1)+.85): A(h+.08,click(1.2),.38)
A(S0['D3']+.05,ding(1047),.14);A(S0['D3']+.2,whoosh(1.0,150,700),.15);A(TW('d4',"can't")-.55,click(.6),.6);A(TW('d4',"can't"),buzz(),.07);A(TW('d4','They')+.05,chime([88,93],.07),.12)
A(S0['D6'],bp(nz(1.6),300,900)*np.sin(np.pi*T(1.6)/1.6),.16)
for q in range(9): A(TW('d5','You',1)+.42+.075*q,tick(2100),.13)
A(TW('d5','And',1)+.3,chime([72,79,84],.10),.10);A(TW('d6','about')+.1,spring(),.09)
A(S0['G_survey']+.05,paper(),.3);A(TW('d6','fake'),boom(.6,130,60),.35)
for q in range(51):
    if q%2==0: A(TW('d7','Fifty')-.05+1.1*(q/51),pop(),.07)
for q in range(20): A(TT('d7')+.04*q,tick(900+40*q),.06)
A(TW('d7','yes'),chime([79,84],.06),.12);A(TW('d8','air'),hiss(TW('d8','complaints')-TW('d8','air')-.25),.030);A(TW('d8','hiss')-.02,hiss(1.0),.075);A(TW('d8','stopped')+.05,chime([76,81],.08),.10)
# E
A(TT('e1')+.2,spring(),.06);A(S0['E2']+.1,paper(),.14);A(TW('e2','tickets'),paper(),.2);A(S0['E3']+.35,paper(),.22);A(TW('e3','pick')+.2,paper(),.22);A(TW('e3','pick')+.4,pop(),.2)
A(TW('e4','two'),pop(),.25);t=T(.9);A(TW('e4','Eight')-.1,np.sin(2*np.pi*np.cumsum(260+700*(t/.9)**1.5)/SR)*np.minimum(1,(.9-t)/.1),.06);A(TW('e4','Eight')+.85,cash(),.2)
A(TT('e5'),pop(),.25);A(TW('e5','Same',1),pop(),.25);A(TW('e5','More'),boom(.9,120,45),.5);A(TW('e6','illusion')-.05,chime([74,78,81,86],.09),.10);A(S0['E6']+3.0,horn(523,.10),.035);A(S0['E6']+3.16,horn(523,.16),.035)
# F
for q in range(8): A(S0['F1']+.15+.35*q,step(),.22)
A(TW('f1','look'),boom(1.0,90,40),.35);q0=TW('f2','tick')
for q in range(22):
    if q0+.42*q<S1['F3']: A(q0+.42*q,tick(880)+.6*tick(1320),.34 if q0+.42*q<S1['F2'] else .16)
A(TW('f2','Push')+.03,click(1.3),.5);t=T(.8);A(TW('f2','vibrates'),lp(np.sign(np.sin(2*np.pi*150*t)),600)*np.minimum(1,(.8-t)/.1),.06);A(TW('f2','walk'),chime([81,88],.12),.13)
t=T(3.0);A(S0['G_10k']+.6,np.sin(2*np.pi*np.cumsum(180+420*(t/3))/SR)*.5*np.minimum(1,np.minimum(t/.3,(3-t)/.2)),.05)
A(TW('f4','Push')+.12,click(),.55)
for q in range(11): A(S0['F6']+.15+.39*q,step(),.2)
A(TW('f6','Leave'),pop(),.25);A(TW('f6','subscribe'),pop(),.3);A(TW('f6','subscribe')+.15,ding(1319),.13)
# music: per chapter key/tempo/pattern
def pad(ms,d): t=T(d);e=np.minimum(1,np.minimum(t/.5,(d-t)/.5));return sum(np.sin(2*np.pi*hz(m)*t+m)+.4*np.sin(2*np.pi*hz(m)*2.003*t) for m in ms)*e
def groove(a,b,bpm,prog,pat,sw=.5,dr=1,oc=0,plk=.16,bs=.38,pd=.018,stops=()):
    B=60/bpm;bar=0;t=a
    while t<b-.05:
        ch=prog[bar%len(prog)]
        if not any(x<=t<y for x,y in stops): add(mu,t,pad([c for c in ch[1:]],min(B*4,b-t)),pd)
        for k in range(8):
            tt=t+(k//2)*B+(B*sw if k%2 else 0)
            if tt>=b-.05 or any(x<=tt<y for x,y in stops): continue
            g=pat[k%len(pat)]
            if g is not None: add(mu,tt,pl(ch[1+g%3]+12*(g//3)+oc),plk)
            if k in(0,4) or (k==7 and bar%2): add(mu,tt,bass(ch[0]),bs)
            if dr:
                if k in(0,4): add(mu,tt,kick(),.36*dr)
                if k in(2,6): add(mu,tt,bp(nz(.12),1200,5000)*np.exp(-T(.12)*32),.13*dr)
                add(mu,tt,hat(),.045*dr if k%2==0 else .025*dr)
        t+=B*4;bar+=1
o=OFF;e=[OFF[c]+ends[c]/SP for c in range(6)]
groove(o[0]-.1,o[1]-.35,132,[(36,60,64,69),(33,60,64,67),(38,62,65,69),(31,59,62,65)],[0,None,1,2,3,None,2,1],sw=.64,dr=.8,stops=[(S0['A6']+.1,S0['A7'])])
groove(o[1]-.05,TT('b5')-.05,116,[(38,62,65,69),(34,58,62,65),(36,60,64,67),(33,57,61,64)],[0,2,1,2,3,2,1,2],stops=[(TW('b4','one')-.1,TT('b5'))])
add(mu,TT('b5')-.1,pad([50,57,62,65],TT('b6')-TT('b5')+.2),.045)
groove(TT('b6'),TW('b6','Buttons')-.1,116,[(38,62,65,69),(34,58,62,65)],[0,2,1,2,3,2,1,2],dr=.9)
groove(o[2],o[3]-.35,104,[(38,62,65,69),(38,62,65,70),(34,58,62,65),(33,57,61,64)],[0,None,2,None,1,None,2,None],dr=.6)
groove(o[3],o[4]-.35,122,[(41,65,69,72),(38,62,65,69),(34,58,62,65),(36,60,64,67)],[0,1,2,None,3,2,1,None],sw=.58,dr=.85,stops=[(TW('d2','Nothing')-.35,TT('d3')-.1),(TT('d6')-.05,TW('d6','In')-.05)])
groove(o[4],o[5]-.35,108,[(40,64,67,71),(36,60,64,67),(43,62,67,71),(38,62,66,69)],[0,2,1,3,2,4,3,1],dr=.55,stops=[(TT('e5')-.05,TW('e5','More')-.02)])
add(mu,o[5]-.1,pad([45,52,57,60,64],TT('f2')-o[5]+.2),.040)
groove(TT('f2'),TT('f4')-.1,92,[(41,65,69,72),(36,60,64,67),(38,62,65,69),(34,58,62,65)],[0,None,1,None,2,None,3,None],dr=.25,plk=.18,pd=.030)
groove(TT('f5')-.05,TT('f6')-.1,92,[(41,65,69,72),(36,64,67,72)],[0,1,2,3,4,3,2,1],dr=.45,plk=.19,pd=.034)
groove(TT('f6'),D-.2,122,[(41,65,69,72),(38,62,65,69),(34,58,62,65),(36,60,64,67)],[0,1,2,None,3,2,1,None],sw=.58,dr=.85)
duck=1-.60*np.clip(rms/.10,0,1);duck=np.convolve(duck,np.ones(4800)/4800,'same')
mix=v+fx*.36+mu*duck*.24+amb*.55
f=int(1.2*SR);mix[-f:]*=np.linspace(1,0,f)**1.2
def lvl(x): x=x[np.abs(x)>1e-4];return np.sqrt((x**2).mean())
print('lvl',lvl(mix[int(15.2*SR):]),lvl(smp));k=lvl(mix[int(15.2*SR):])/lvl(smp[:int(14*SR)])
p=int(14.98*SR);mix[:p]=0;s=smp[:p]*k;f=int(.10*SR);s[-f:]*=np.linspace(1,0,f);mix[:p]+=s
w=wave.open('raw.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(mix/np.abs(mix).max()*.92,-1,1)*32767).astype('<i2').tobytes());w.close()
subprocess.run('ffmpeg -v error -y -i raw.wav -af "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140:makeup=2,loudnorm=I=-14:TP=-1.3:LRA=8,aresample=48000" -ac 2 full.wav',shell=True)
