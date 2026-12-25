import sys,os,time
from lib import *
import random
FPS=15
E3=lambda x:1-(1-min(max(x,0),1))**3
def SM(x): x=min(max(x,0),1);return x*x*(3-2*x)
def back(x): x=min(max(x,0),1);c=1.9;return 1+(c+1)*(x-1)**3+c*(x-1)**2
R=lambda t,a,b:min(max((t-a)/(b-a),0),1)
Y=lambda:mat('yel',(1,.76,.08),.35,spec=.5);BK=lambda:mat('blk',(.07,.09,.10),.4);ST=lambda:mat('steel',(.62,.66,.68),.3,spec=.7)
def bldg(x,y,w,d,h,col,k):
    b=box((x,y,h/2),(w,d,h),mat(f'br{k}',col,.8,brick=2.2),ol=.03,bev=0)
    box((x,y,h+.12),(w+.25,d+.25,.28),mat('corn',(.93,.86,.74),.7),ol=.02)
    rnd=random.Random(k);nx=max(2,int(w/1.15));nz=int((h-2.4)/1.5)
    for face in(0,1):
        n=nx if face==0 else max(2,int(d/1.3))
        for i in range(n):
            for j in range(nz):
                z=2.9+j*1.5;lit=rnd.random()<.45;m=mat('wl',(1,.78,.36),.3,em=.7) if lit else mat('wd',(.16,.36,.42),.12,spec=.8)
                if face==0:
                    px=x-w/2+(i+.5)*w/n;box((px,y-d/2-.02,z),(.62,.08,.92),mat('fr',(.95,.90,.80),.6),ol=0,bev=0);box((px,y-d/2-.05,z),(.48,.08,.78),m,ol=0,bev=0);box((px,y-d/2-.08,z-.5),(.76,.16,.08),mat('fr'),ol=0,bev=0)
                else:
                    sx=-1 if x>0 else 1;py=y-d/2+(i+.5)*d/n;box((x+sx*(w/2+.02),py,z),(.08,.62,.92),mat('fr',(.95,.90,.80)),ol=0,bev=0);box((x+sx*(w/2+.05),py,z),(.08,.48,.78),m,ol=0,bev=0)
    # shopfront
    aw=mat(f'aw{k%3}',[(.92,.30,.16),(.10,.50,.47),(1,.62,.12)][k%3],.6)
    box((x,y-d/2-.04,1.05),(w*.86,.1,1.7),mat('shop',(1,.80,.45),.2,em=.6),ol=.012,bev=0);box((x,y-d/2-.4,2.1),(w*.94,.8,.12),aw,ol=.014,rot=(.35,0,0))
    for q in range(3): box((x-w*.43+w*.86*(q+.0)/2,y-d/2-.1,1.05),(.09,.12,1.8),mat('fr',(.95,.9,.8)),ol=0,bev=0)
def cab(x,y,dirx=1):
    c=empty((x,y,0));y_=Y();box((0,0,.55),(2.5,1.05,.5),y_,c,ol=.02,bev=.12);box((-.1*dirx,0,1.0),(1.35,.92,.5),y_,c,ol=.02,bev=.15);box((-.1*dirx,-.0,1.0),(1.22,.96,.34),mat('wd',(.16,.36,.42),.12,spec=.8),c,ol=0,bev=.05)
    box((-.1*dirx,0,1.36),(.55,.25,.2),mat('taxi',(1,1,1),.4,img='t_taxi.png',em=0),c,ol=.012,bev=.03);t=plane((-.1*dirx,-.132,1.36),(.5,.18),mat('taxi2',img='t_taxi.png',em=.6),par=c)
    for sx in(-1,1):
        for sy in(-1,1): cyl((.75*sx,.45*sy,.28),.28,.2,BK(),c,rot=(math.pi/2,0,0),ol=.012,bev=.04);cyl((.75*sx,.56*sy,.28),.13,.02,ST(),c,rot=(math.pi/2,0,0),ol=0)
    for k in range(9):
        box((-1.0+.25*k,-.53,.60 if k%2 else .66),(.12,.02,.06),BK(),c,ol=0,bev=0)
    sph((1.24*dirx,-.35,.6),(.05,.1,.09),mat('hl2',(1,.95,.7),em=2),c,ol=.006,seg=16)
    return c
def button(x,y,z0=0,face=0,box_z=1.02,sc=1,pole=2.6):
    g=empty((x,y,z0));g.rotation_euler=(0,0,face)
    cyl((0,.09,pole/2),.055,pole,mat('pole',(.10,.30,.29),.4,spec=.5),g,ol=.009);cyl((0,.09,.06),.13,.12,mat('pole'),g,ol=.009,bev=.02)
    box((0,-.02,box_z),(.26,.13,.34),Y(),g,ol=.010,bev=.035);tor((0,-.092,box_z),.085,.018,ST(),g,rot=(math.pi/2,0,0),ol=.005)
    for sx in(-1,1):
        for sz in(-1,1): sph((.10*sx,-.088,box_z+.135*sz),(.014,.008,.014),ST(),g,ol=0,seg=12)
    b=empty((0,0,0),g);cyl((0,-.105,box_z),.068,.06,ST(),b,rot=(math.pi/2,0,0),ol=.006,bev=.014);
    s=plane((0,-.035,box_z+.43),(.33,.44),mat('sign',img='t_sign.png',em=.15,rough=.5),par=g);box((0,-.018,box_z+.43),(.36,.02,.47),BK(),g,ol=.006,bev=.01)
    return g,b
def pedsig(x,y,z=2.75,face=0,par=None,sc=1):
    g=empty((x,y,z),par);g.rotation_euler=(0,0,face);g.scale=(sc,)*3
    box((0,.12,0),(.62,.28,.62),mat('sbox',(.10,.12,.13),.45),g,ol=.016,bev=.05);box((0,-.12,.33),(.66,.3,.04),mat('sbox'),g,ol=.01,bev=.01)
    for sx in(-1,1): box((.32*sx,-.10,.18),(.04,.26,.32),mat('sbox'),g,ol=.008,bev=.01)
    h=plane((0,-.028,0),(.5,.5),mat('sh',img='t_hand.png',em=2.6),par=g);w=plane((0,-.030,0),(.5,.5),mat('sw',img='t_walk.png',em=2.2),par=g);o=plane((0,-.026,0),(.5,.5),mat('so',img='t_off.png'),par=g)
    def st(k): h.hide_render=k!='hand';w.hide_render=k!='walk'
    st('hand');return g,st
def street(night=False,rich=True):
    if night: world((.03,.10,.16),(.10,.24,.28),.55);sun((.9,.1,-.7),.5,(.55,.75,1))
    else: world((.36,.72,.84),(.98,.90,.76),1.0);sun((.72,.18,.62),4.2)
    plane((0,8,-.12),(60,60),mat('road',(.23,.27,.30),.85,noise=5),rot=(0,0,0))
    box((0,-1.6,-.07),(60,6.4,.16),mat('walk',(.80,.76,.69),.85,noise=3),ol=.012,bev=.02);box((0,1.62,-.055),(60,.16,.17),mat('curb',(.90,.86,.78),.8),ol=.01,bev=.03)
    for i in range(-14,15): box((i*1.3,-1.6,.0105),(.025,6.3,.004),mat('joint',(.55,.52,.47)),ol=0,bev=0)
    for j in(-3.2,-1.6,0): box((0,j,.0105),(60,.025,.004),mat('joint'),ol=0,bev=0)
    for i in range(7): box((1.6,2.2+i*.95,-.112),(2.6,.5,.012),mat('zebra',(.97,.95,.88),.7),ol=0,bev=0)
    box((0,10.6,-.05),(60,3.2,.2),mat('walk'),ol=.012,bev=.02)
    if rich:
        cols=[(.76,.36,.26),(.88,.66,.42),(.36,.55,.55),(.80,.45,.32),(.62,.30,.28),(.90,.78,.58)]
        x=-19
        for k in range(8):
            w=[4.6,5.4,4.2,5.0][k%4];bldg(x+w/2,14.2,w,4.2,[10,13,8.6,15,11,9,12.4,10][k],cols[k%6],k);x+=w+.12
        for x in(-7.5,7.2): 
            cyl((x,10,1.0),.11,2.0,mat('trunk',(.42,.27,.18),.9),ol=.012)
            for q in((0,0,2.7,1.0),(-.6,.1,2.4,.7),(.6,0,2.4,.75),(.1,-.3,3.3,.75)): sph((x+q[0],10+q[1],q[2]),q[3],mat('leaf',(.16,.55,.42),.8,noise=4),ol=.02,seg=24)
def hydrant(x,y):
    m=mat('hyd',(.90,.22,.12),.35,spec=.5);cyl((x,y,.25),.12,.5,m,ol=.01,bev=.02);sph((x,y,.5),(.13,.13,.1),m,ol=.01,seg=24);cyl((x,y,.32),.06,.36,m,rot=(0,math.pi/2,0),ol=.01);cyl((x,y,.04),.16,.07,m,ol=.01)
SH={}
def shot(n,a,b): 
    def d(f): SH[n]=(a,b,f);return f
    return d
@shot('s1',0,1.30)
def s1():
    street(rich=True);g,b=button(0,0);A=empty((0,0,0));O=mat('coat',(1,.58,.06),.38,spec=.5);K=mat('mask',(.17,.15,.17),.75)
    cyl((0,0,-.62),.135,.95,O,A,ol=.012);tor((0,0,-.16),.115,.032,mat('coatin',(.86,.42,.03),.6),A,ol=.008);sph((0,0,-.06),(.105,.10,.10),K,A,ol=.010)
    sph((-.045,.0,.09),(.037,.037,.115),K,A,ol=.008);sph((.0,-.045,.03),(.04,.04,.05),K,A,ol=.008);sph((.045,-.045,.03),(.04,.04,.05),K,A,ol=.008);sph((.085,-.03,.02),(.036,.04,.046),K,A,ol=.008);sph((-.10,-.045,-.03),(.034,.036,.06),K,A,ol=.008,rot=(0,.6,0))
    def f(t):
        p=SM(R(t,.18,.52));rel=SM(R(t,.80,1.0));k=p-rel
        b.location=(0,.032*(1 if .5<t<.84 else 0),0)
        d=V((-.42,.80,.36)).normalized();A.rotation_euler=d.to_track_quat('Z','Y').to_euler();tip=V((.02,-.140+b.location.y,1.02));A.location=tip-d*(.205+.42*(1-k))-d.to_track_quat('Z','Y')@V((-.045,0,0))
        cam((-.42+.12*t,-1.55+.20*t,1.20),(.04,-.1,1.03),52,dof=(0,-.1,1.02),f=1.6)
    return f
@shot('s2',1.30,2.45)
def s2():
    street();g,b=button(.75,.55);_,st=pedsig(2.6,1.35,2.35,-.35);cyl((2.6,1.5,1.2),.055,2.4,mat('pole',(.10,.30,.29),.4),ol=.009);r=Raccoon((-.05,.35,0),.12);c=cab(-6,3.6);c2=cab(5,6.4,-1);hydrant(-1.7,.7)
    def f(t):
        c.location.x=-5.2+5.6*t;c2.location.x=5-4.5*t
        tap=abs(math.sin(t*math.pi*4.2));r.legs[1].rotation_euler=(-.35*tap,0,0);r.hand(0,(-.40,-.10,.17),rot=(0,2.6,0));r.hand(1,(.40,-.10,.17),rot=(0,-2.6,0))
        r.pose(look=(.95,.55),lid=(.42,.42),brow=((-.012,.12),(.02,.05)),smile=.12,head=(.02,.10*math.sin(t*2.7),.28),squash=1+.012*math.sin(t*13))
        cam((-.75+.18*t,-4.3,1.15),(.62,.4,1.20),42,dof=(0,.1,1.1),f=2.0)
    return f
@shot('s3',2.45,3.10)
def s3():
    street();_,st=pedsig(0,0,3.0);cyl((0,.33,1.6),.06,3.4,mat('pole',(.10,.30,.29),.4),ol=.01)
    def f(t):
        st('hand' if t<.24 else 'walk');k=back(R(t,.24,.40));_.scale=(1+.10*(k if t>=.24 else 0)*(1-R(t,.4,.65)*.6),)*3
        cam((-.55+.1*t,-2.0+.25*t,2.72),(0,0,3.0),58,dof=(0,0,3.0),f=1.8)
    return f
@shot('s3b',3.10,3.85)
def s3b():
    street();g,b=button(.80,.45);r=Raccoon((0,.3,0),.05);c=cab(-3.4,3.6);
    def f(t):
        j=math.sin(min(t/.42,1)*math.pi)*.16;r.root.location=(0,.3,j);sq=1+.10*math.sin(min(t/.5,1)*math.pi*2)
        u=back(R(t,.0,.28));r.hand(1,(.40,-.20,.30+.50*u),rot=(0,.1,0));r.hand(0,(-.40,-.12,.16),rot=(0,2.6,0))
        r.pose(look=(-.1,.1),lid=(.05,.05),brow=((.035,-.10),(.035,-.10)),smile=1.5,op=1.0,head=(-.08,.10,-.05),squash=sq,ear=.1)
        cam((.35,-3.3,.95),(.05,.2,1.12+.3*j),50,dof=(0,0,1.2),f=2)
    return f
@shot('s4',3.85,5.35)
def s4():
    street();g,b=button(.80,.45);r=Raccoon((0,.3,0),.0)
    def f(t):
        k=SM(R(t,.30,.52));bl=1 if .62<t<.70 or 1.02<t<1.10 else 0
        r.hand(0,(-.40,-.12,.16),rot=(0,2.6,0));r.hand(1,(.40,-.20,.78-.55*SM(R(t,.35,.7))),rot=(0,.1-2.6*SM(R(t,.35,.7)),0))
        lk=.9*SM(R(t,.86,.98));r.pose(look=(lk,-.0),lid=(max(bl,.05+.22*k),max(bl,.05+.02*k)),brow=((.035-.05*k,-.1+.42*k),(.035+.03*k,-.1-.12*k)),smile=1.5-1.75*k,op=0 if k>.3 else 1-k,head=(.03*k,.10-.10*k,.12*lk),ear=.25*k)
        z=E3(R(t,.28,.55));cam((.05,-2.6+.50*z+.10*t,1.20),(0,0,1.16),58,dof=(0,-.1,1.32),f=1.5)
    return f
@shot('s5',5.35,7.00)
def s5():
    street();bs=[];rr=[]
    for i in range(7):
        g,b=button(-4.8+1.75*i,.75,face=-.75);bs.append((g,b))
        if i in(1,3,5): q=Raccoon((-4.8+1.75*i-.62,.42,0),.25);q.bx=-4.8+1.75*i;rr.append(q)
    cs=[cab(-7,3.6),cab(-1.5,3.6),cab(6,6.6,-1)]
    def f(t):
        cs[0].location.x=-7+2.6*t;cs[1].location.x=-1+2.6*t;cs[2].location.x=6-3*t
        for k,q in enumerate(rr):
            m=math.sin((t*2.6+k*.33)*math.pi*2);q.press(1,(q.bx-.08,.75-.085,1.02),(.68,.73,.12),.10*(1-max(m,0)));q.hand(0,(-.40,-.1,.16),rot=(0,2.6,0));q.pose(look=(.6,.1),lid=(.2,.2),smile=.5,head=(0,.03*m,.35),squash=1+.02*m)
        cam((-3.4+2.5*SM(t/1.65),-6.4+.5*t,2.9-.3*t),(.0+.5*t,2.6,1.75),32)
    return f
@shot('s6',7.00,9.45)
def s6():
    world((.05,.24,.25),(.10,.36,.36),.8);sun((.7,.2,.5),2.6);area((-3,-4,4),(0,0,1),160,2.5,(1,.85,.6))
    soil=mat('soil',(.45,.29,.20),.95,noise=4);box((0,1.0,-1.55),(14,2.0,2.9),soil,ol=0,bev=0);box((0,1.0,-.05),(14,2.0,.14),mat('walk',(.80,.76,.69),.85,noise=3),ol=.012,bev=.02)
    for i in range(16):
        q=random.Random(i);sph((q.uniform(-4,4),-.0,q.uniform(-2.6,-.4)),(q.uniform(.06,.16),.05,q.uniform(.05,.11)),mat('stone',(.66,.56,.46),.9),ol=.006,seg=16)
    g,b=button(-.55,.02,box_z=1.02,pole=2.2,face=-.7)
    cop=mat('wire',(1,.46,.10),.35,em=.45);dead=mat('wdead',(.30,.32,.33),.5)
    a=[(-.55,-.10,.86),(-.55,-.12,.4),(-.55,-.12,-.1),(-.55,-.12,-.75),(-.30,-.12,-1.0),(.05,-.12,-1.0)]
    w1=tube(a,.028,cop);w1d=tube(a,.028,dead);pl=empty((0,0,0));w1.parent=pl;w1d.parent=pl
    pA=box((.13,-.12,-1.0),(.20,.16,.18),Y(),pl,ol=.008,bev=.03);[cyl((.27,-.12,-1.0+.045*k),.013,.10,ST(),pl,rot=(0,math.pi/2,0),ol=.003) for k in(-1,1)]
    box((.44,-.12,-1.0),(.20,.18,.24),Y(),ol=.008,bev=.03);tube([(.52,-.12,-1.0),(.9,-.12,-1.0),(1.2,-.12,-.85),(1.55,-.12,-.85)],.028,dead)
    # timer cabinet
    cb=empty((1.75,-.05,0));box((0,0,.62),(.95,.5,1.25),mat('cab',(.55,.66,.66),.4),cb,ol=.012,bev=.04);cyl((0,-.26,.78),.31,.05,mat('clk',(1,.95,.84),.4),cb,rot=(math.pi/2,0,0),ol=.01);hd=empty((0,-.30,.78),cb);box((0,0,.12),(.035,.02,.24),mat('red',(.88,.16,.08),.4),hd,ol=0,bev=.005);sph((0,-.30,.78),(.035,.02,.035),BK(),cb,ol=0)
    for k in range(12): 
        an=k*math.pi/6;box((.26*math.sin(an),-.288,.78+.26*math.cos(an)),(.022,.01,.05 if k%3 else .08),BK(),cb,ol=0,bev=0,rot=(0,an,0))
    for k in range(3): box((-.25+.25*k,-.255,.22),(.12,.02,.09),mat('led',(.2,1,.5),em=1.5) if k==0 else BK(),cb,ol=.004,bev=.01)
    _,st=pedsig(1.75,.1,1.72,0,sc=.9)
    r=Raccoon((-1.17,-.22,0),.30,.92)
    def f(t):
        out=t>=1.50;k=back(R(t,1.50,1.72));w1.hide_render=out;w1d.hide_render=not out;pl.location=(-.17*k,0,-.03*k);pl.rotation_euler=(0,0,0)
        b.location=(0,.03 if (t%.5)<.2 and t<1.9 else 0,0);hd.rotation_euler=(0,t*3.4,0);st('hand' if (t%1.2)<.6 else 'walk')
        m=math.sin(t*math.pi*4);r.press(1,(-.55-.075,.02-.09,1.02),(.70,.70,.12),.05*(1-m));r.hand(0,(-.38,-.12,.16),rot=(0,2.6,0))
        s_=SM(R(t,1.5,1.8));r.pose(look=(.5-.1*s_,.05-.9*s_),lid=(.2,.12),brow=((.0,.12),(.03*s_,-.1)),smile=.6-.9*s_,head=(.12*s_,0,.45))
        z=SM(R(t,1.05,1.55));cam((.25-.10*z,-5.6+2.35*z,.85-1.25*z),(.18+.02*z,0,.45-1.15*z),42,dof=(0,-.1,0),f=5)
    return f
@shot('s7',9.45,10.60)
def s7():
    world((.10,.20,.21),(.25,.30,.28),.7);area((-2.5,-1.5,4),(0,0,0),190,1.6,(1,.80,.52));area((3,-2,3),(0,0,0),50,2,(.5,.9,.9))
    plane((0,0,0),(12,12),mat('desk',(.52,.32,.20),.45,noise=2),rot=(0,0,0))
    fl=empty((0,0,0));fl.rotation_euler=(0,0,.06);box((.0,0,.02),(2.0,2.5,.03),mat('fold',(.93,.72,.38),.7),fl,ol=.012,bev=.01);p=plane((0,-.05,.045),(1.62,2.09),mat('pap',img='t_paper.png',rough=.7),rot=(0,0,0),par=fl)
    piv=empty((-1.0,0,.06),fl);cv=box((1.0,0,.0),(2.0,2.5,.03),mat('fold'),piv,ol=.012,bev=.01);box((1.0,.45,.02),(1.2,.42,.012),mat('lab',(1,.96,.86),.6),piv,ol=.008,bev=.01)
    cyl((1.75,.75,.22),.24,.44,mat('mug',(.06,.42,.41),.3,spec=.6),ol=.012,bev=.03);cyl((1.75,.75,.442),.20,.01,mat('cof',(.16,.08,.05),.2),ol=0);tor((2.05,.75,.24),.13,.035,mat('mug'),rot=(math.pi/2,0,0),ol=.008)
    cyl((-1.65,-.5,.05),.045,1.4,Y(),rot=(math.pi/2,0,.3),ol=.008,seg=6);gx,b=button(-1.72,.95,z0=-.93,box_z=1.02,pole=.6);gx.rotation_euler=(-1.35,0,.4);gx.location=(-1.75,.05,.10)
    def f(t):
        piv.rotation_euler=(0,-2.9*SM(R(t,.10,.52)),0);z=SM(t/1.15);cam((.15,-1.75+.35*z,3.3-.75*z),(.05,-.02-.12*z,0),42,dof=(0,0,0),f=2.2)
    return f
@shot('s8',10.60,11.95)
def s8():
    street();g,b=button(.62,.20,face=-.75);r=Raccoon((-.06,.0,0),.02);cs=[cab(-5,3.6),cab(5,6.6,-1)]
    def f(t):
        cs[0].location.x=-5+4*t;cs[1].location.x=5-4*t;m=max(0,math.sin(t*math.pi*10));fr=R(t,.0,.95)<1
        if t>.98: m=0
        b.location=(0,.03*(m>.55),0);r.press(1,(.62-.08,.20-.085,1.02),(.70,.72,.10),.09*(1-m));r.hand(0,(-.40,-.12,.16),rot=(0,2.6,0))
        q=SM(R(t,.98,1.12));r.pose(look=(.85-.85*q,.05),lid=(.05+.42*q,.05+.42*q),brow=((-.02+.02*q,.38-.3*q),(-.02+.02*q,.38-.3*q)),smile=-.7+.6*q,head=(.05,.05*m*(1-q),.42-.42*q),squash=1+.03*m,ear=.15)
        g.rotation_euler=(0,.018*m,0);cam((.15,-3.15+.25*t,1.18),(.18,.1,1.08),50,dof=(0,-.1,1.2),f=2)
    return f
@shot('s9',11.95,15.0)
def s9():
    street(night=True);g,b=button(0,0);r=Raccoon((-1.05,-.10,0),.75);tagp=empty((.13,-.10,1.19))
    T=empty((0,0,0),tagp);tube([(0,0,0),(.01,-.02,-.10),(.0,-.02,-.22)],.007,mat('str',(.95,.9,.8)),T);box((0,-.02,-.36),(.50,.022,.30),mat('tg',(1,.95,.86),.6),T,ol=.008,bev=.03);plane((0,-.034,-.36),(.47,.28),mat('tagt',img='t_tag.png',em=.12),par=T)
    fl=empty((0,0,0),r.body);cyl((0,0,.0),.042,.24,BK(),fl,ol=.007);cyl((0,0,.16),.055,.10,BK(),fl,r2=.085,ol=.007);cyl((0,0,.115),.045,.02,mat('coat'),fl,ol=0);cyl((0,0,.212),.074,.006,mat('lens',(1,.93,.75),em=9),fl,ol=0)
    bm=D.materials.new('beam');bm.use_nodes=True;bn=bm.node_tree.nodes;bl_=bm.node_tree.links;bn.clear();bo=bn.new('ShaderNodeOutputMaterial');bt=bn.new('ShaderNodeBsdfTransparent');be=bn.new('ShaderNodeEmission');be.inputs[0].default_value=(1,.80,.45,1);be.inputs[1].default_value=.10;btc=bn.new('ShaderNodeTexCoord');bsx=bn.new('ShaderNodeSeparateXYZ');bmr=bn.new('ShaderNodeMapRange');bmr.inputs[1].default_value=-.5;bmr.inputs[2].default_value=.5;bmr.inputs[3].default_value=.20;bmr.inputs[4].default_value=0;bl_.new(btc.outputs['Object'],bsx.inputs[0]);bl_.new(bsx.outputs[2],bmr.inputs[0]);bl_.new(bmr.outputs[0],be.inputs[1]);ba=bn.new('ShaderNodeAddShader');bl_.new(bt.outputs[0],ba.inputs[0]);bl_.new(be.outputs[0],ba.inputs[1]);bl_.new(ba.outputs[0],bo.inputs[0])
    co=[cyl((0,0,0),.07,1.0,bm,ol=0,r2=.07+.27*q) for q in(1,.72,.45)]
    for c in co: c.visible_shadow=False;c.visible_diffuse=False;c.visible_glossy=False
    L=spot((0,0,0),(0,0,-1),900,36,(1,.86,.62),.35);area((2.4,1.5,3),(0,0,1),35,1,(.35,.8,1));area((-2.6,-2.5,2.4),(-1,0,1),26,1.5,(.6,.85,1))
    def f(t):
        sw=SM(R(t,.12,.62));hp=(.34,-.26,.58);r.hand(1,hp,rot=(-.2,0,.2));r.hand(0,(-.38,-.12,.18),rot=(0,2.6,0))
        r.pose(look=(.75,.05),lid=(.18,.10),brow=((-.0,.16),(.05*SM(R(t,1.0,1.25)),-.18)),smile=.8,head=(.02,.02*math.sin(t*3),.12));C.view_layer.update()
        W=r.body.matrix_world@V((hp[0],hp[1]-.02,hp[2]+.05));tg=V((1.7-1.7*sw,.2,1.9-.93*sw));tg2=tg if t<1.12 else V((.05,0,.97-.02*SM(R(t,1.1,1.4))));d=(tg2-W).normalized()
        fl.parent=None;fl.location=W+d*.05;fl.rotation_euler=d.to_track_quat('Z','Y').to_euler();L.location=W+d*.30;L.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
        for c in co: LN=1.5-1.02*SM(R(t,1.0,1.3));c.location=W+d*(.27+LN/2);c.scale=(1,1,LN);c.rotation_euler=fl.rotation_euler
        dr=R(t,1.12,1.42);T.hide_render=False;off=1.6*(1-back(dr)) if t>1.12 else 3;tagp.location=(.13,-.12,1.19+off);T.rotation_euler=(0,.30*math.exp(-1.9*max(t-1.3,0))*math.sin((t-1.3)*6.5) if t>1.3 else 0,0)
        z=SM(R(t,.9,2.4));cam((.62-.35*z,-3.5+1.35*z,1.30-.12*z),(-.38+.33*z,0,1.12-.17*z),48,dof=(0,-.1,1),f=1.8)
    return f
def run(name,times=None,res=(1280,720),samples=14,out='fr',pref=None):
    a,b,fn=SH[name];s=reset();s.render.resolution_x,s.render.resolution_y=res;s.cycles.samples=samples;s.render.image_settings.file_format='PNG';s.render.image_settings.compression=15
    f=fn();n0=round(a*FPS);n1=round(b*FPS);os.makedirs(out,exist_ok=True)
    fr=[n0+round(x*FPS) for x in times] if times else range(n0,n1)
    for n in fr:
        p=f'{os.getcwd()}/{out}/{n:04d}.png'
        if os.path.exists(p) and not times: continue
        f(n/FPS-a);t=time.time();s.render.filepath=p[:-4]+'_tmp.png';bpy.ops.render.render(write_still=True);os.rename(p[:-4]+'_tmp.png',p);print('DONE',name,n,round(time.time()-t,1),flush=True)
