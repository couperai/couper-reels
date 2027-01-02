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
def rustle(d): return bp(nz(d),1500,6000)*np.exp(-((T_(d)-d*.35)/(d*.22))**2)
def s4():
    c=[L[k][0][1] for k in L]
    def typ(a,n,g=.16,step=.13): [A(a+step*i,scr(.10),g) for i in range(n)]
    # 1 the easy plan
    a=c[0];tune(a+.1,a+5.3,(60,64,67,71,69,67,64,62),.27,.05);A(a+1.9,whoosh(.35,300,1800),.16);A(a+2.18,pop(),.4);A(a+3.3,ding(1047),.10);typ(a+4.72,6);[A(a+4.74+.13*i,ding(784*2**(i*2/12)),.08) for i in range(6)];A(a+5.47,boom(.5,130,52),.45);A(a+5.47,chime([72,76,79,84,88],.05),.24);[A(a+5.5+.07*i,tick(1700+rng_.random()*1600),.07,rng_.uniform(-.6,.6)) for i in range(34)];tune(a+5.6,c[1]-.2,(72,76,79,84),.14,.05,False);A(a+6.66,ding(1760),.14)
    # 2 the count
    a=c[1];A(a,tone(420,160,.4),.07);tune(a+.2,a+6.0,(57,60,64,60,55,59,62,59),.36,.05);[A(a+t,clink(m),.13) for t,m in((1.95,86),(2.93,88),(3.23,90),(4.0,84),(4.2,82),(4.45,86))];[A(a+6.34+.11*i,boom(.25,160-8*i,60),.34,-.3) for i in range(7)];A(a+6.6,whoosh(.5,1400,250),.16);A(a+6.95,boom(.8,95,36),.5);A(a+7.1,clink(79),.14);A(a+7.0,pad([45,48,51],2.1),.10);A(w('d2','anywhere')-.03,note(45,1.3,.4),.12)
    # 3 alarm, then quiet work
    a=c[2];[A(a+.25+.42*i,tone(620 if i%2 else 830,620 if i%2 else 830,.38),.055*(1 if i<7 else .5),.3*(-1)**i) for i in range(9)];A(a+.24,boom(.6,110,40),.45);[A(a+.3+.5*i,lp(tone(60,48,.15),170),.34) for i in range(7)];[A(a+4.72+.17*i,scr(.15),.12) for i in range(6)];A(a+4.0,tone(300,120,.9),.05);[A(a+6.8+.18*i,scr(.15),.12) for i in range(6)];A(a+7.95,ding(1319),.12);A(a+8.0,pad([57,60,64],1.4),.08);[A(a+5.95+.22*i,tone(1180+90*(i%3),1180+90*((i+1)%3),.2),.030) for i in range(9)]
    # 4 evidence board
    a=c[3];A(a,pad([33,40,45],9.8),.13);[(A(a+t-.02,whoosh(.18,1400,300),.16),A(a+t+.10,boom(.22,170,70),.5),A(a+t+.10,click(.8),.35)) for t in(.45,2.0,2.35,2.7,5.45)];A(a+5.56,boom(1.0,85,34),.6);A(a+5.6,note(45,2.2,.5),.14);[A(a+5.95+.1*i,scr(.08),.08) for i in range(3)];A(a+8.62,lp(nz(.06),900)*np.exp(-T_(.06)*50),1.4);A(a+8.65,squeak(500,1),.06)
    # 5 the trick
    a=c[4];A(a+.1,pad([45,52,57],6.8),.08);tune(a+.3,a+2.0,(57,64,60,64),.36,.04,False);[A(a+2.1+.15*i,scr(.13),.13) for i in range(3)];[A(a+2.95+.15*i,scr(.13),.13) for i in range(5)];A(a+3.55,chime([76,81,88],.05),.14);A(a+5.28,pop(),.35);A(a+5.35,whoosh(.9,300,3200),.30,.4);A(a+6.32,clink(90),.14);A(a+5.5,tone(420,880,.7),.06,.3)
    # 6 you look: fine
    a=c[5];tune(a+.1,a+5.2,(64,67,72,67,65,69,72,69),.31,.05);A(a+1.5,pop(),.25);A(a+1.55,ding(1568),.10);A(a+3.75,ding(1047),.08);A(a+4.3,tone(500,720,.18),.06)
    # 7 behind your back
    a=c[6];tune(a,a+6.6,(72,71,72,76,74,72,71,67),.33,.038,False);[(A(a+.95+1.35*i,clink(83+i),.12,-.5),A(a+.6+1.35*i,whoosh(.35,300,1300),.10,-.5)) for i in range(5)];A(a+2.5,whoosh(.5,300,1600),.14);A(a+2.6,pad([45,51,57],4.0),.09);A(w('d7','was')-.03,boom(.8,90,36),.4)
    # 8 who pays
    a=c[7];A(a+.5,tone(200,420,.25),.08);A(a+.52,ding(587),.10);A(a+2.38,note(50,1.6,.4),.12);tune(a+2.9,a+8.7,(62,65,69,65,60,64,67,64),.44,.05);[(A(a+3.84+d+.30,clink(84-i),.13,-.2),A(a+3.84+d+.33,lp(nz(.06),1300)*np.exp(-T_(.06)*50),.9)) for i,d in enumerate((.55,1.35,2.15,2.95,3.75,4.55))];A(a+9.0,ding(1319),.10);A(a+10.1,tone(620,150,1.3),.09);[A(a+10.15+.06*i,tick(2200-60*i),.10) for i in range(21)];A(w('d7a','own')-.03,boom(.8,85,34),.45)
    # 9 a hundred banks, a lost number
    a=c[8];A(a,pad([38,45,50],6.5),.09);[A(a+1.1+.0235*i,tick(1200+12*i),.07,-.6+1.2*rng_.random()) for i in range(88)];A(w('d8','banks')-.03,boom(.5,110,44),.35);A(a+3.9,pop(),.4);[A(a+3.95+.285*i,tick(900+240*(i%2)),.13) for i in range(9)];A(a+6.64,whoosh(.25,1600,300),.16);[A(a+6.7+.285*i,tick(900+240*(i%2)),.12,-.4+.15*i) for i in range(6)];A(a+8.4,pad([45,52],3.4),.07);[A(a+9.95+.45*i,click(.6),.16) for i in range(4)];A(w('d8','cash')-.02,note(69,1.6),.08)
def s5():
    c=[L[k][0][1] for k in L];B=lambda i:c[i]
    def brr(a,d,g=.14): n=int(d/.045);[A(a+.045*i,bp(nz(.03),900,3200)*np.exp(-T_(.03)*60),g*1.6) for i in range(n)];A(a,tone(140,150,d),g*.45)
    a=B(0);[A(a+.05+.058*i,lp(nz(.05),700)*np.exp(-T_(.05)*45),.55+.02*i) for i in range(16)];A(a+1.0,whoosh(.9,250,1500),.26);A(a+1.15,chime([72,76,79,84],.07),.20);[A(a+1.4+.2*i,tick(1000+200*(i%2)),.12,-.5+.1*i) for i in range(5)];A(a+2.35,tone(500,1500,.5),.08);A(a+2.85,pop(),.4);brr(a+3.2,.75);A(a+3.95,chime([79,83,86,91],.05),.22);tune(a+4.2,B(1)-.2,(60,64,67,72,67,64),.27,.045)
    a=B(1);tune(a,a+4.2,(57,60,57,62,57,60,55,59),.34,.045);A(a+.85,click(.9),.5);A(a+.9,ding(1175),.08);A(a+1.35,tone(300,210,.5),.06);A(a+3.0,tone(260,330,.3),.06);A(a+4.4,tone(330,880,.5),.08);[A(a+4.9+.22*i,ding(1568+120*(i%3)),.045,(-1)**i*.4) for i in range(13)];A(a+4.9,pad([45,52,59],4.4),.09);A(a+7.76,pop(),.4);A(w('e2','is',0)-.02,note(64,1.6),.10)
    a=B(2);A(a,pad([45,51],1.0),.09);A(a+.84,boom(.35,150,60),.6);A(a+.90,chime([76,80,83,88],.05),.20);A(a+1.3,tone(880,440,.4),.05);brr(a+1.8,.85);A(a+2.95,rustle(.4),.4);tune(a+2.7,a+6.1,(67,71,74,79),.25,.045)
    a=B(3);A(a+.05,tone(500,250,.3),.09);A(a+1.95,pop(),.35);tune(a+.9,a+3.6,(60,62,64,62),.30,.045);A(a+4.0,click(.5),.5);A(a+4.05,bp(nz(.5),80,300)*env(.5,.05,.2),1.0);[A(a+4.3+.060*i,lp(nz(.05),260)*np.exp(-T_(.05)*40),1.0) for i in range(46)];A(a+4.4,tone(880,870,.16),.06);A(a+4.62,tone(880,870,.16),.06)
    a=B(4);A(a,tone(420,180,.25),.10);A(a+.35,whoosh(.55,1700,250),.24);A(a+.92,boom(.6,110,42),.5);A(a+1.0,pad([45,52,57,60],5.2),.09);A(a+2.9,ding(988),.09);tune(a+1.2,a+6.0,(57,64,60,64,55,62,59,62),.37,.04);[A(a+6.95+.15*i,scr(.12),.12) for i in range(3)];A(a+7.35,tone(700,420,.3),.09);A(a+7.35,clink(80),.12);[A(a+9.4+.15*i,scr(.12),.12) for i in range(3)];A(a+9.75,tone(420,700,.3),.09);A(a+9.75,clink(90),.13)
    a=B(5);A(a,note(57,2.0),.09);A(a+1.3,pop(),.3);A(a+1.9,tone(330,660,1.5),.06,-.3);A(a+3.4,tone(660,440,1.3),.05,.3);[A(a+1.9+.14*i,ding(1568+90*(i%5)),.045,-.6+.06*i) for i in range(20)];A(a+4.9,chime([81,85,88],.05),.18,.4);A(a+5.15,click(.5),.5);A(a+5.2,tone(160,60,.5),.12);A(a+6.0,pad([38,45,50,57],3.8),.12);A(w('e3c','without')-.03,boom(.9,85,34),.45)
    a=B(6);A(a,pad([33,39,45],4.0),.16);[A(a+.8+.11*i,lp(nz(.03),1800)*np.exp(-T_(.03)*90),.7,.3*(-1)**i) for i in range(4)];A(a+1.45,tone(90,170,.7),.14);A(w('e4','notebook')-.03,boom(1.0,85,32),.55)
    a=B(7);A(a,pad([33,40,45],6.1),.12);[(A(a+.25+.25*i,whoosh(.15,900,2600),.12,-.5+.25*i),A(a+.45+.25*i,lp(nz(.05),1500)*np.exp(-T_(.05)*55),1.0,-.5+.25*i)) for i in range(5)];tune(a+1.8,a+6.0,(45,48,51,48,45,48,52,48),.30,.065,False);A(a+4.9,whoosh(.5,300,1500),.14)
    for i in range(4): t=a+6.2+.55+.667*i;A(t,bp(nz(.28),300,1800)*env(.28,.03,.1),.42);A(t+.02,tone(180+60*i,320+90*i,.26),.07)
    [A(a+6.9+.062*i,tick(1300+45*i),.085) for i in range(42)];A(a+9.45,ding(1760),.12);A(a+9.5,whoosh(.3,300,1700),.16);A(a+10.35,click(.35),1.0);A(a+10.36,boom(.9,120,34),.75);A(a+10.5,tone(700,200,.5),.08);A(a+10.6,pad([33,39,45],1.6),.13)
    a=B(8);A(a,pad([38,45,53],2.9),.11);[(A(a+.25+.075*i,whoosh(.16,700,2400),.05,-.7+.06*i),A(a+.8+.075*i,ding(1175+50*(i%8)),.05,-.7+.06*i)) for i in range(24)];[A(a+3.0+.5*i,tick(2100 if i%2 else 1700),.28) for i in range(6)];A(a+2.95,pad([33,40],3.1),.12);A(w('e6','waiting')-.03,note(45,1.2,.4),.14)
    a=B(9);A(a,boom(1.2,140,32),.95);A(a+.05,click(.3),1.0);A(a+.3,chime([81,88,93],.03),.20)
    a=B(10);brr(a,7.9,.10);[A(a+.25*i,lp(tone(70,48,.16),180),.55) for i in range(32)];[A(a+.125*i,tick(2600),.05,.3*(-1)**i) for i in range(64)];tune(a,a+7.9,(57,60,64,67,57,60,65,69),.125,.05,False);[A(a+.07*i,rustle(.12),.10,rng_.uniform(-.7,.7)) for i in range(110)];A(w('e8','dollars')-.03,boom(.6,110,40),.5)
    a=B(11);A(a,lp(nz(10.3),300)*env(10.3,.5,.5),.30);tune(a,a+10.2,(45,52,48,52,43,50,47,50),.24,.06);
    for p,q in((0,1.0),(2.3,4.0),(5.3,7.0),(8.6,10.2)):
        t=p
        while t<q: A(a+t,lp(nz(.06),700)*np.exp(-T_(.06)*55),1.0);t+=.35
    for t in(1.25,4.25,7.3): brr(a+t,.42,.11);A(a+t+.45,rustle(.3),.3);A(a+t+.85,pop(),.25)
    a=B(12);A(a,pad([45,52,57],5.2),.08);tune(a+.2,a+3.4,(57,64,60,64),.40,.04,False);A(a+1.65,tone(300,420,.2),.06);[A(a+4.1+.14*i,scr(.13),.13) for i in range(8)];A(a+5.3,tone(300,1400,.9),.08);[A(a+5.4+.045*i,ding(1400+40*i),.035,-.6+.06*i) for i in range(20)];brr(a+6.1,.7);A(a+7.1,rustle(.45),.4,.4);A(w('e10','cash')-.03,chime([76,81,85],.05),.16)
    a=B(13);A(a+.05,note(45,1.2,.4),.12);A(a+.74,click(.3),1.0);A(a+.76,clink(94),.20);A(a+.96,click(.3),1.0);A(a+.98,clink(97),.20);[A(a+1.9+.5*i,tone(740 if i%2 else 560,560 if i%2 else 740,.48),.035) for i in range(5)];A(w('e11','seven')-.02,boom(.5,110,42),.4);A(a+4.55,whoosh(.3,1500,300),.18);A(a+4.92,boom(.5,120,46),.7);A(a+5.6,tone(60,120,3.2),.20);A(a+5.6,pad([33,40,45,52],3.3),.18);A(w('e11','backpack')-.05,boom(1.2,70,28),.6)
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
