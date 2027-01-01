# sound for bank film chapters: python3 ca.py N   (each chapter has its own function sN)
import sys,json,subprocess,re
src=open('/home/claude/odd/w2/oaud.py').read();I=int(sys.argv[1])
import numpy as np
sys.path.insert(0,'/home/claude/odd/w1');import aud;from aud import *
W2='/home/claude/odd/w2/';J=json.load(open(W2+'al.json'))[f'c{I}'];L=J['L'];D=J['D']+.45 if I else 26.45;n=int(D*SR);X=np.zeros((n,2),np.float32)
w=lambda l,s,q=0:[x for x in L[l] if x[0].lower().startswith(s)][q][1]
def A(t,x,g,p=0.):
    t=max(0,t);i=int(t*SR);x=np.asarray(x,np.float32)[:max(0,n-i)]*g;X[i:i+len(x),0]+=x*min(1,1-p);X[i:i+len(x),1]+=x*min(1,1+p)
T_=lambda d:np.arange(int(d*SR))/SR
def tone(a,b,d): t=T_(d);return np.sin(2*np.pi*np.cumsum(a+(b-a)*t/d)/SR)*env(d,.02,.05)
def scr(d): t=T_(d);return bp(rng_.standard_normal(len(t)),2200,6500)*(.5+.5*np.sign(np.sin(2*np.pi*13*t+2*np.sin(2*np.pi*3*t))))*env(d,.02,.03)
def clink(m=92): return note(m,.9,1.6)
def tune(t0,t1,ms,step,g,bass=True):
    i=0;t=t0
    while t<t1: A(t,note(ms[i%len(ms)],.8),g,(-1)**i*.3);(bass and i%4==0) and A(t,note(ms[i%len(ms)]-24,1.0,.3),g*1.2);i+=1;t+=step
def s3():
    c=[L[k][0][1] for k in L]
    # 1 jar lands, cookies fall in
    A(.02,whoosh(.3,1800,300),.2);A(.34,boom(.5,120,55),.4);A(.34,clink(88),.14);[A(2.30+.055*i,lp(nz(.05),1500)*np.exp(-T_(.05)*60),.8,(-1)**i*.3) for i in range(26)];tune(.5,c[1]-.2,(72,76,79,76,74,77,81,77),.24,.045)
    # 2 little feet, hops
    b=c[1];[A(b+.115*i,tick(900+300*(i%2)),.09,-.5+i*.016) for i in range(50)];tune(b,b+5.7,(60,67,64,67,62,69,65,69),.22,.045)
    for i in range(5): h=b+5.9+.52*i;A(h,tone(420+60*i,1150+90*i,.30),.07,-.2);A(h+.55,clink(84+i*2),.13);A(h+.58,lp(nz(.06),1300)*np.exp(-T_(.06)*50),.9)
    # 3 pencil: everything quiet but the scratch
    a=c[2];A(a,whoosh(.35,300,1900),.16);A(a+.1,pad([45,52,57],5.2),.06);[A(a+2.0+.33*i,scr(.25),.13) for i in range(7)];A(a+4.45,ding(1319),.13);A(a+4.45,pop(),.3)
    # 4 street arrives: tune grows
    a=c[3];tune(a,a+4.8,(60,64,67,72,62,65,69,74),.20,.05);tune(a+1.6,a+4.8,(79,76,81,77),.40,.035,False);[A(a+.5+.0717*i,lp(nz(.05),1600)*np.exp(-T_(.05)*60),.5,(-1)**i*.3) for i in range(60)];[A(a+.3+.5*i,pop(),.18,-.6+.15*i) for i in range(8)]
    A(a+5.28,boom(.4,130,60),.35);A(a+5.28,clink(86),.14);[A(a+5.1+.3*i,scr(.2),.12,.3) for i in range(7)];A(w('c4','very')-.02,pad([45,51,57],2.2),.08)
    # 5 pointing: taps on glass, comic wonder
    a=c[4];[A(a+.9+.57*i,clink((93,90,95,91,96,89)[i]),.08,-.3+.1*i) for i in range(6)];tune(a,c[5]-.3,(64,63,64,63,67,66),.36,.05,False);A(w('c5','point')-.03,pop(),.3)
    # 6 the lights go down
    a=c[5];A(a,boom(.6,110,45),.35);A(a+1.9,tone(300,110,2.0),.07);A(a+2.0,pad([33,40,45,48],4.9),.12);A(a+4.1,chime([69,76,81],.10),.14);A(w('c6','bill')-.02,note(57,2.0),.10)
    # 7 turn the page into a phone, coins fly off, promise
    a=c[6];A(a+.02,note(64,1.5),.08);A(a+1.45,whoosh(.55,300,3200),.30);A(a+2.02,ding(1568),.14);A(a+2.0,boom(.4,120,50),.3);A(a+3.9,clink(90),.14);[A(a+4.4+.020*i,clink(84+i%9),.035,(-1)**i*.4) for i in range(48)];A(a+4.5,whoosh(.9,400,4000),.22);A(w('c7','promise')-.02,note(69,2.2),.11);A(w('c7','promise')-.02,note(76,2.2),.07)
    # 8 a hundred coins, then they turn to numbers
    a=c[7];[A(a+.37+.008*i,clink(82+(i*5)%13),.03,-.6+1.2*(i%20)/20) for i in range(100)];tune(a+1.3,a+5.2,(57,64,60,64),.30,.045);[A(a+4.3+.07*i,ding(1175+120*i),.09) for i in range(4)];[A(a+5.75+.019*i,tick(2600-9*i),.075,(-1)**i*.5) for i in range(96)];A(a+5.6,tone(240,90,2.2),.07);A(a+7.5,pad([33,39,45],3.0),.12)
    # 9 the thief looks left, then right
    a=c[8];A(a,tone(180,260,.35),.10);A(a+.2,pop(),.3);tune(a+.3,D-.9,(45,48,51,48),.30,.085,False);[A(a+.3+.30*i,click(.8),.10) for i in range(19)];A(w('c9','jar')-.03,clink(88),.12);A(w('c9','pencil')-.05,chime([76,79,82,88],.06),.18);A(w('c9','pencil')+.05,boom(.9,95,36),.45)
def s11():
    c=[L[k][0][1] for k in L]
    a=c[0];tune(a+.1,a+7.2,(60,64,67,64,62,65,69,65),.27,.05);A(w('k1','why')-.05,chime([72,76,79],.07),.14);[A(a+7.6+.48*i+q,scr(.18),.15,-.2+.2*q) for i in range(7) for q in(0,.22)];A(a+6.7,whoosh(.6,300,1500),.15)
    a=c[1];A(a+.3,pad([45,52,57],6.5),.07);A(a+.35,note(57,1.5),.08);A(a+3.85,whoosh(.6,300,2800),.28);A(a+4.5,lp(nz(.12),900)*np.exp(-T_(.12)*30),1.0);A(a+5.1,ding(1047),.12);A(a+6.8,note(45,1.2,.4),.12)
    a=c[2];A(a+.25,scr(.35),.2);A(a+.62,scr(.35),.2,.3);A(a+2.55,whoosh(.25,400,2400),.15);tune(a+2.7,a+4.9,(57,60,57,56),.30,.05,False);A(a+5.1,whoosh(.5,1500,300),.2);[A(a+5.55+.045*i,lp(nz(.03),2600)*np.exp(-T_(.03)*90),.35,(-1)**i*.4) for i in range(20)];A(a+5.7,tone(330,180,.9),.07);A(a+7.4,squeak(600,2),.05)
    a=c[3];[(A(a+t-.02,whoosh(.35,900,200),.2),A(a+t+.33,boom(.35,120,60),.5),A(a+t+.33,note(m,1.6),.10)) for t,m in((2.3,57),(3.9,60),(5.5,64),(8.0,69))];A(a+.1,pad([45,48,52],2.6),.07);A(a+9.6,whoosh(1.3,300,1400),.2);A(a+9.9,pad([45,52,57,60],1.8),.10)
    a=c[4];[A(a+.3+.5*i,note(m,1.2),.06) for i,m in enumerate((72,76,79,84))];A(a+.2,lp(nz(1.0),500)*env(1.0,.4,.5),.25);[A(a+3.3+.28*i,scr(.22),.15) for i in range(4)];A(a+4.5,ding(1319),.14)
    a=c[5];[A(a+.118*i,lp(nz(.05),900)*np.exp(-T_(.05)*55),1.1,-.6+.016*i) for i in range(72)];tune(a,a+7.0,(45,45,48,45,51,45,48,44),.185,.075,False);[A(a+.25*i,tick(2000+(i%2)*400),.10,.5) for i in range(28)];[A(a+7.0+.055*i,ding(2093),.07,.4) for i in range(22)];A(a+7.1,pop(),.35);A(w('k6','race')-.03,boom(.9,95,36),.5)
def s0():
    k0=.05
    def typ(a,b,g=.2,dens=11):
        t=a
        while t<b: A(t,click(.75+.5*rng_.random()),g*(.6+.5*rng_.random()),rng_.uniform(-.35,.35));A(t,lp(nz(.03),900)*np.exp(-T_(.03)*90),g*1.6);t+=1/dens*(.55+.9*rng_.random())
    A(0,pad([33,40,45],6.2),.13);A(0,lp(nz(26),140)*env(26,.3,.4),.16);typ(k0,5.7,.20);[A(.0+.48*i,lp(tone(62,48,.16),160),.34) for i in range(12)];A(2.30,whoosh(.35,300,1800),.14);A(w('o1','without')-.02,note(64,2.0),.06)
    a=w('o2','no');A(a-.05,note(76,.5),.07);[A(a+.30*i,squeak(900+80*(i%2),1),.045) for i in range(6)];A(8.05,boom(.7,90,38),.55);A(8.1,pad([38,45,50],2.7),.09);A(w('o2','locked')-.04,click(.5),.5);A(w('o2','locked')-.02,boom(.4,140,60),.4);A(w('o2','locked',1)-.03,boom(.5,120,46),.5)
    a=10.86;typ(a+.15,a+1.2,.24,10);A(a+1.35,whoosh(.25,900,200),.16);A(a+1.45,tone(180,520,.66),.10);A(a+2.08,click(.4),.9);A(a+2.10,boom(.9,110,34),.85);A(a+2.12,chime([81,88],.05),.10)
    a=13.94;[A(a+.35+.36*i,ding(880),.10) for i in range(7)];A(a+.1,pad([45,51,57],2.9),.09);A(a+2.93,chime([76,80,83,88],.06),.26);A(a+2.95,boom(.5,130,50),.4);A(a+3.0,pad([52,56,59,64],1.0),.10)
    a=17.70;A(a,whoosh(.9,200,900),.24);A(a+.05,lp(nz(1.6),300)*env(1.6,.3,.5),.5);A(w('o5','still')-.03,note(57,1.3),.09);A(19.92,tone(900,120,1.7),.12);[A(19.95+.06*i,tick(2200-45*i),.10) for i in range(26)];A(w('o5','gone')-.02,boom(1.0,80,30),.75)
    a=21.84;A(a,whoosh(.3,400,2200),.16);[A(a+.15+.42*i,note(m,1.6),.055,(-1)**i*.3) for i,m in enumerate((57,60,64,69,68,64,60,57,56,57))];A(w('o6','secret')-.02,note(81,1.6),.07);A(a+3.78,chime([88,93],.06),.14);A(w('o6','yours')-.02,boom(.5,90,40),.35)
globals()[f's{I}']()
X*=.60;y=np.frombuffer(subprocess.run(f'ffmpeg -v error -i {W2}v/f{I}.wav -ar 48000 -ac 1 -f f32le -',shell=True,capture_output=True).stdout,np.float32)[:n];vv=np.zeros(n,np.float32);vv[:len(y)]=y;vv=vv/np.sqrt((vv[np.abs(vv)>.02]**2).mean())*.15
p=subprocess.run('ffmpeg -v error -f f32le -ar 48000 -ac 1 -i - -af "highpass=f=75,acompressor=threshold=-24dB:ratio=3:attack=5:release=140:makeup=2,equalizer=f=3200:t=q:w=1:g=2" -f f32le -ar 48000 -ac 1 -',shell=True,input=vv.tobytes(),capture_output=True).stdout;vv=np.frombuffer(p,np.float32)[:n];vv=np.pad(vv,(0,n-len(vv)))
en_=np.convolve(np.abs(vv),np.ones(2400)/2400,'same');g_=np.clip(en_/.03,0,1);h=np.hanning(5760);g_=np.convolve(g_,h/h.sum(),'same');Y=X*(10**(-7*g_/20))[:,None]+vv[:,None]*.95;f=f'{W2}M_c{I}.wav'
subprocess.run(f'ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i - -af "alimiter=limit=0.85:level=0" {f}',shell=True,input=Y.astype(np.float32).tobytes(),check=True)
v=float([q for q in subprocess.run(f'ffmpeg -hide_banner -i {f} -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr.split('\n') if ' I: ' in q][-1].split()[1]);subprocess.run(f'ffmpeg -v error -y -i {f} -af "volume={-14.5-v}dB,alimiter=limit=0.84:level=0" -ar 48000 {W2}A_c{I}.wav',shell=True,check=True);print(D,v)
