import sys,os,time
from sets import *
from tl import T,TW,TOTAL
import sets
OL=[];SH={}
def shot(name,t0,box=None,act=None,z=(1.0,1.06),c=(.5,.5)):
    def d(f): SH[name]=dict(f=f,t0=t0,box=box,act=act,z=z,c=c);OL.append((t0,name));return f
    return d
def g2(name,t0): OL.append((t0,name))
IDLE=(-.40,-.12,.16);IR=(0,2.6,0)
def idle(r,i=None):
    if i in(None,0): r.hand(0,(-.40,-.12,.16),rot=(0,2.6,0))
    if i in(None,1): r.hand(1,(.40,-.12,.16),rot=(0,-2.6,0))
def blink(t,*ts): return any(a<=t<a+.12 for a in ts)
def lid(t,a,b,*ts): return (1,1) if blink(t,*ts) else (a,b)
def prs(r,bx,by,m,z=1.02): r.press(1,(bx-.08,by-.085,z),(.70,.72,.10),.09*(1-m))
def day(): street()
def vintage():
    world((.55,.70,.72),(1,.90,.70),1.0);street();
def c64(x,y,dx=1,col='mint'):
    cc=dict(mint=(.45,.78,.68),red=(.80,.20,.16),cream=(.95,.88,.70),blue=(.32,.52,.72),pink=(.93,.58,.56))[col];m=mat('c64'+col,cc,.28,spec=.6);w=mat('c64w',(.97,.95,.90),.3);g=mat('wd',(.16,.36,.42),.12,spec=.8);s=ST()
    c=empty((x,y,0));box((0,0,.50),(3.0,1.1,.42),m,c,ol=.02,bev=.16);box((-.05*dx,0,.90),(1.35,.96,.46),w,c,ol=.02,bev=.16);box((-.05*dx,0,.90),(1.2,1.0,.28),g,c,ol=0,bev=.05)
    for sy in(-1,1): box((-1.15*dx,.46*sy,.76),(.75,.08,.18),m,c,ol=.012,rot=(0,.16*dx,0),bev=.03)
    box((0,-.56,.50),(2.7,.03,.05),s,c,ol=0,bev=0);box((1.5*dx,0,.36),(.1,1.1,.12),s,c,ol=.01,bev=.03);box((-1.5*dx,0,.36),(.1,1.1,.12),s,c,ol=.01,bev=.03)
    for sx in(-1,1):
        for sy in(-1,1): cyl((.92*sx,.46*sy,.28),.28,.18,BK(),c,rot=(math.pi/2,0,0),ol=.012);cyl((.92*sx,.56*sy,.28),.19,.02,w,c,rot=(math.pi/2,0,0),ol=0);cyl((.92*sx,.575*sy,.28),.09,.02,s,c,rot=(math.pi/2,0,0),ol=0)
    return c
def tlight(x,y,z=3.0,sc=1):
    g=empty((x,y,z));g.scale=(sc,)*3;y_=mat('tl',(.93,.70,.10),.4);box((0,.1,0),(.46,.36,1.24),y_,g,ol=.016,bev=.05);L=[]
    for k,(cc,nm) in enumerate((((.95,.14,.08),'r'),((1,.74,.08),'y'),((.12,.90,.36),'g'))):
        zz=.40-.40*k;on=cyl((0,-.10,zz),.145,.03,mat('tn'+nm,cc,.3,em=2.4),g,rot=(math.pi/2,0,0),ol=0);of=cyl((0,-.10,zz),.145,.03,mat('tf'+nm,tuple(q*.28 for q in cc),.3),g,rot=(math.pi/2,0,0),ol=.006);L.append((on,of));tor((0,-.16,zz),.155,.025,y_,g,rot=(math.pi/2,0,0),ol=.005)
    def st(k):
        for i,(a,b) in enumerate(L): a.hide_render=i!=k;b.hide_render=i==k
    st(2);return g,st
def fedora(r,col=(.42,.30,.20)):
    e=empty((0,-.02,.62),r.head);e.rotation_euler=(-.10,0,0);m=mat('fed',col,.75);lathe([(0,.0),(.44,.02),(.46,.035),(.27,.06),(.26,.16),(.235,.27),(.10,.30),(0,.28)],m,e,ol=.012,sy=.92);cyl((0,0,.09),.273,.07,BK(),e,ol=0);r.earL.location.z-=.06;r.earR.location.z-=.06;r.earL.location.x-=.06;r.earR.location.x+=.06;return e
def glasses(r,dark=False):
    m=BK()
    for E in r.eye:
        x=.165*E['sx'];tor((x,-.425,.375),.115,.014,m,r.head,ol=0,rot=(math.pi/2,0,0))
        if dark: sph((x,-.40,.375),(.115,.04,.115),mat('dkg',(.03,.04,.05),.08,spec=.9),r.head,ol=0)
    tube([(-.05,-.43,.385),(0,-.445,.395),(.05,-.43,.385)],.012,m,r.head)
    for sx in(-1,1): tube([(.275*sx,-.41,.39),(.36*sx,-.28,.40),(.43*sx,-.05,.42)],.012,m,r.head)
def crown(r):
    g=mat('gold',(1,.76,.14),.22,spec=.9);e=empty((0,-.02,.70),r.head);cyl((0,0,.03),.20,.11,g,e,r2=.215,ol=.01)
    for k in range(7): a=k*2*math.pi/7;cyl((.19*math.cos(a),.19*math.sin(a),.14),.05,.14,g,e,r2=.004,ol=.007,seg=12);sph((.19*math.cos(a),.19*math.sin(a),.215),.02,mat('gem',(.9,.2,.2),.2),e,ol=0,seg=12)
    return e
def helmet(r):
    m=mat('hyd',(.90,.22,.12),.35,spec=.5);e=empty((0,-.0,.52),r.head);lathe([(0,.36),(.20,.33),(.34,.20),(.40,.04),(.56,.0),(.56,-.03),(.38,-.02)],m,e,ol=.012);box((0,-.36,.17),(.20,.05,.22),mat('gold',(1,.76,.14),.22,spec=.9),e,ol=.008,bev=.03,rot=(-.35,0,0));box((0,0,.33),(.05,.6,.06),m,e,ol=.008,bev=.02)
    r.earL.scale=(.01,)*3;r.earR.scale=(.01,)*3
def headset(r):
    tor((0,0,.36),.47,.022,BK(),r.head,rot=(math.pi/2,0,0),ol=.004,arc=.52)
    for sx in(-1,1): cyl((.46*sx,0,.36),.10,.08,mat('teal2',(.08,.52,.50),.4),r.head,rot=(0,math.pi/2,0),ol=.01,bev=.02)
    tube([(-.46,-.05,.32),(-.44,-.34,.16),(-.20,-.50,.09)],.012,BK(),r.head);sph((-.18,-.51,.09),.03,BK(),r.head,ol=0,seg=16)
def scarf(r): tor((0,.0,.66),.27,.085,mat('scf',(.86,.22,.16),.8),r.body,scale=(1.05,1,.9),ol=.01);box((.16,-.27,.46),(.13,.05,.34),mat('scf'),r.body,ol=.01,bev=.02)
def room(wall,floor,w=9,d=5,h=5):
    plane((0,2.2,h/2),(w*2,h),mat('wall'+str(wall),wall,.9));plane((0,0,0),(w*2,d*3),mat('flr'+str(floor),floor,.6,noise=2),rot=(0,0,0));box((0,2.17,.09),(w*2,.05,.18),mat('fr',(.95,.90,.80),.6),ol=0,bev=0)
def indoor(top=(.5,.55,.55),e=1): world(top,(.55,.5,.45),.75);area((-3,-3.5,4.2),(0,0,1),230*e,2,(1,.88,.70));area((3.5,-3,3),(0,0,1),80*e,2,(.65,.9,1))
def tkt(par,loc,img,rot=(math.pi/2,0,0),s=1):
    e=empty(loc,par);e.rotation_euler=rot;box((0,0,0),(.34*s,.21*s,.012),mat('cream2',(1,.95,.86),.6),e,ol=.007,bev=.004);plane((0,0,.0085),(.33*s,.20*s),mat(img,img=img,rough=.6),rot=(0,0,0),par=e);return e

# ---- chapter A
@shot('A1',T('a1'),(.0,0,.62,1))
def _(D):
    day();g,b=button(.62,.20,face=-.45);r=Raccoon((-.12,.05,0),.08);cab(-3.6,3.7);cab(4.2,6.5,-1);cam((.12,-3.25,1.20),(.20,.1,1.10),50,dof=(0,-.1,1.2),f=2)
    def f(t):
        idle(r,0);u=SM(R(t,1.9,2.3));r.press(1,(.42,.0,1.0),(.95,.30,.18),.18*(1-u));r.pose(look=(.85*u,.0),lid=lid(t,.15,.05,1.4,3.3),brow=((.02,.10),(.03+.03*u,-.18)),smile=.7,head=(.02,.05*math.sin(t*2.2),.10+.26*u))
    return f
@shot('A2',T('a2'),(0,.30,1,1),act=(0,9),z=(1.10,1.0))
def _(D):
    vintage();g,b=button(-1.5,.75,face=0);C_=[(c64(-4.0,3.5,1,'mint'),-4.6,2.3),(c64(.6,3.5,1,'cream'),.2,2.3),(c64(4.5,6.4,-1,'red'),5,-2.2)];hydrant(1.7,.5);cam((0,-7.2,2.3),(0,2,1.75),34)
    def f(t):
        for c,x,v in C_: c.location.x=x+v*t
    return f
@shot('A3',TW('a2','New'),(.2,0,1,1),z=(1.0,1.08))
def _(D):
    vintage();r=Raccoon((.25,0,0),-.06,coat='tan');fedora(r);glasses(r);cam((.0,-3.3,1.35),(.12,.1,1.30),46,dof=(.2,-.2,1.3),f=2);bl=empty((.98,-.05,1.74));ylw=mat('bulb',(1,.88,.35),.2,em=2.6);sph((0,0,0),(.17,.17,.18),ylw,bl,ol=.012);cyl((0,0,-.21),.08,.14,ST(),bl,ol=.01)
    c64(-3,3.6,1,'blue')
    t1=TW('a2','idea')-TW('a2','New')
    def f(t):
        k=back(R(t,t1-.05,t1+.25));bl.scale=(max(k,.001),)*3;idle(r,0);r.hand(1,(.40,-.22,.20+.60*k),rot=(0,.05-2.6*(1-min(k,1)),0),point=k>.5);r.pose(look=(.2+.5*k,.7*k),lid=lid(t,.25-.2*min(k,1),.2-.15*min(k,1),.9,2.2),brow=((.04*k,.05),(.05*k,-.1)),smile=.4+.8*k,head=(-.05*k,.04*math.sin(t*2),.05+.12*k))
    return f
@shot('A4',T('a3'),(0,.35,1,1),z=(1.0,1.05))
def _(D):
    vintage();tl,st=tlight(-1.55,.6,2.55);cyl((-1.55,.8,1.2),.055,2.4,mat('pole',(.10,.30,.29),.4),ol=.01);C_=[c64(-9+3.7*i,3.4,1,['mint','red','cream','pink'][i%4]) for i in range(5)];cam((-.4,-4.4,2.0),(0,2,1.75),36,dof=(-1.55,.5,2.5),f=4)
    def f(t):
        for i,c in enumerate(C_): c.location.x=-9+3.7*i+2.6*t
    return f
@shot('A5',T('a4'),(0,0,.72,1),z=(1.0,1.10))
def _(D):
    vintage();g,b=button(.62,.20,face=-.75);r=Raccoon((-.06,0,0),.02);tl,st=tlight(2.1,2.2,2.6);cyl((2.1,2.4,1.2),.055,2.4,mat('pole'),ol=.01);cam((-.1,-3.7,1.25),(.45,.2,1.22),44,dof=(0,-.1,1.1),f=2.4);c64(-2.6,3.6,1,'red');c64(4.6,3.6,1,'cream')
    tp=TW('a4','push')-T('a4')
    def f(t):
        w=min(1,t/1.0);r.root.location.x=-1.5+1.44*w;s_=math.sin(t*14)*(w<1);r.legs[0].rotation_euler.x=.5*s_;r.legs[1].rotation_euler.x=-.5*s_;idle(r,0);m=SM(R(t,tp,tp+.25))-SM(R(t,tp+.6,tp+.9))
        if t>tp-.5: prs(r,.62,.20,m)
        else: idle(r,1)
        r.pose(look=(.8,.1),lid=lid(t,.1,.05,1.6),brow=((.02,0),(.03,-.1)),smile=.7,head=(0,.03*s_,.3),squash=1+.02*abs(s_))
    return f
@shot('A6',T('a5'),(.3,0,.75,1),z=(1.0,1.12))
def _(D):
    vintage();tl,st=tlight(0,0,3.0,1.0);cam((-.6,-2.6,2.7),(0,0,3.0),44,dof=(0,0,3),f=2)
    def f(t): st(2 if t<1.0 else 1 if t<1.75 else 0)
    return f
@shot('A7',TW('a5','whole'),(.12,.05,.9,1),z=(1.0,1.05))
def _(D):
    vintage();r=Raccoon((0,3.3,-.12),0);[c64(x,y,dx,c) for x,y,dx,c in((-2.9,3.6,1,'mint'),(-6.4,3.6,1,'cream'),(-2.9,5.9,1,'blue'),(4.2,3.6,-1,'red'),(7.6,3.6,-1,'pink'),(4.2,5.9,-1,'cream'))];cam((1.2,-2.6,1.5),(.55,3.3,1.0),40)
    def f(t):
        r.root.location=(1.3-.62*t+ .0,3.2,-.12);r.root.rotation_euler=(0,0,-.75);s_=math.sin(t*11);r.legs[0].rotation_euler.x=.7*s_;r.legs[1].rotation_euler.x=-.7*s_;r.hand(0,(-.42,-.12-.16*s_,.24),rot=(.3,2.4,0));r.hand(1,(.42,-.12+.16*s_,.24),rot=(.3,-2.4,0));r.pose(look=(.4,.1),lid=(.38,.38),brow=((.03,.05),(.05,-.1)),smile=1.1,head=(-.10,.07*s_,.35),squash=1+.03*abs(s_))
    return f
@shot('A8',T('a6'),(.12,0,.88,1),z=(1.0,1.12))
def _(D):
    vintage();r=Raccoon((0,0,0),0);crown(r);cam((0,-2.9,.55),(0,.1,1.28),36);
    def f(t):
        u=back(R(t,.5,.9));w=.03*math.sin(t*5);r.hand(0,(-.46-.04*u,-.14,.18+.62*u+w),rot=(0,2.6*(1-min(u,1))-.25,0));r.hand(1,(.46+.04*u,-.14,.18+.62*u-w),rot=(0,-2.6*(1-min(u,1))+.25,0));r.pose(look=(0,.35),lid=lid(t,.22,.22,1.9,3.5),brow=((.04,-.1),(.04,-.1)),smile=1.4,head=(-.06,.04*math.sin(t*2.5),0),squash=1+.015*math.sin(t*5))
    return f
# ---- chapter B
@shot('B1',T('b1'),(0,.28,1,1),z=(1.12,1.0))
def _(D):
    day();C_=[]
    for j,(y,dx) in enumerate(((3.2,1),(5.0,1),(6.9,-1),(8.4,-1))):
        for i in range(5):
            q=(i+j)%3;x=-7.2+3.1*i+(j%2)*1.2;c=cab(x,y,dx) if q else c64(x,y,dx,['blue','red','cream'][(i+j)%3 if 0 else (i*2+j)%3]);C_.append((c,x,random.Random(i*7+j).random()))
    cam((-.6,-4.6,3.1),(0,4.2,.9),36)
    def f(t):
        for c,x,p in C_: c.location.x=x+.06*math.sin(t*6+p*6);c.location.z=.025*abs(math.sin(t*9+p*9))
    return f
g2('G_cars',T('b2'))
@shot('B3',T('b3'),(.22,.10,.78,1),z=(1.0,1.10))
def _(D):
    world((.05,.12,.14),(.08,.16,.18),.7);area((0,-2.6,3.6),(0,0,1.2),70,2,(1,.8,.6));area((0,1.2,2.2),(0,-.6,1),60,2.5,(.4,1,.9));area((-1.6,-3.2,2.0),(0,.2,1.4),75,1.2,(1,.86,.70));plane((0,0,0),(14,14),mat('cf',(.14,.20,.22),.5),rot=(0,0,0));plane((0,2.3,2),(14,6),mat('cw',(.10,.20,.22),.8))
    for i in range(4):
        for j in range(2): x=-2.55+1.7*i;z=1.35+1.1*j;box((x,2.0,z),(1.6,.1,1.0),BK(),ol=.012,bev=.03);plane((x,1.94,z),(1.48,.90),mat(f'mn{(i+j*2)%4}',img=f't_mon{(i+j*2)%4}.png',em=1.1))
    r=Raccoon((0,.35,0),math.pi*0+.0,coat='navy');headset(r);box((0,-.55,.42),(2.6,.55,.84),mat('dsk',(.30,.40,.42),.4),ol=.014,bev=.04)
    ks=[box((-1.0+.2*i,-.62,.87),(.12,.12,.05),mat('kk%d'%(i%3),[(.95,.3,.15),(1,.76,.1),(.2,.85,.5)][i%3],.3,em=.5),ol=.005,bev=.015) for i in range(11)]
    cam((0,-3.9,1.65),(0,.6,1.35),42,dof=(0,.2,1.3),f=4)
    def f(t):
        a=max(0,math.sin(t*9));b_=max(0,-math.sin(t*9));r.hand(0,(-.32,-.62,.58+.10*a),rot=(1.6,0,0));r.hand(1,(.32,-.62,.58+.10*b_),rot=(1.6,0,0));r.pose(look=(.5*math.sin(t*1.7),-.35),lid=lid(t,.3,.3,1.2,3),brow=((-.01,.15),(-.01,.15)),smile=.3,head=(.10,.02*math.sin(t*9),.10*math.sin(t*1.7)))
    return f
g2('G_grid',TW('b3','Every'))
@shot('B4',T('b4'),(.18,.12,.95,.95),z=(1.0,1.06))
def _(D):
    indoor(e=.8);plane((0,.4,1),(12,8),mat('pw',(.12,.34,.34),.8));box((0,.2,1),(3.3,.25,1.5),mat('cab',(.55,.66,.66),.4),ol=.016,bev=.05);sw=[];L=[]
    for i in range(5):
        x=-1.2+.6*i;box((x,.05,.95),(.30,.06,.62),BK(),ol=.008,bev=.03);e=empty((x,.0,.95));box((0,-.09,.10),(.13,.2,.26),mat('red',(.88,.16,.08),.35,spec=.6),e,ol=.010,bev=.03);sw.append(e);on=sph((x,.06,1.46),.075,mat('ledg',(.2,1,.5),em=2.2),ol=.008,seg=24);of=sph((x,.06,1.46),.075,mat('ledo',(.20,.10,.09),.4),ol=.008,seg=24);L.append((on,of))
    r=Raccoon((-2.05,-1.05,-.55),.62);cam((-.25,-4.1,1.05),(-.15,0,.98),46);t0=TW('b4','one')-T('b4');t1=TW('b4','Off')-T('b4')
    def f(t):
        n=0
        for i in range(5):
            tt=t0+(t1-t0)*i/4;k=SM(R(t,tt,tt+.12));sw[i].rotation_euler.x=.55-1.1*k;L[i][0].hide_render=k>.5;L[i][1].hide_render=k<=.5;n+=k
        idle(r);r.pose(look=(.6,.3),lid=lid(t,.1,.05,1.1),brow=((.02,-.2+.0*n),(.03,-.2)),smile=.4-.25*n,head=(0,0,.35),ear=.06*n)
    return f
@shot('B5',T('b5'),(.05,.05,.56,1),z=(1.0,1.10))
def _(D):
    world((.22,.36,.44),(.70,.62,.52),.8);sun((.95,.15,-.6),1.9,(1,.78,.55));plane((0,6,0),(50,40),mat('grs',(.24,.42,.30),.9,noise=5),rot=(0,0,0));st=mat('stn',(.59,.62,.61),.9,noise=9)
    e=empty((.75,.35,0));box((0,0,.62),(1.02,.22,1.25),st,e,ol=.016,bev=.05);cyl((0,0,1.24),.51,.22,st,e,rot=(math.pi/2,0,0),ol=.016,bev=.03);plane((0,-.118,.84),(.88,1.0),mat('tomb',img='t_tomb.png',rough=.9),par=e);box((0,0,.06),(1.3,.5,.14),st,e,ol=.014,bev=.03)
    for k,x in enumerate((-4.5,-2.7,2.7,4.4)): box((x,3+.4*k,.45),(.7,.18,.95),st,ol=.014,bev=.08,rot=(0,.05*(-1)**k,0))
    for q in((-3.4,6,2.6),(3.8,6.5,3.0)): cyl((q[0],q[1],1.2),.13,2.4,mat('trunk',(.42,.27,.18),.9),ol=.012);sph((q[0],q[1],q[2]+.4),1.2,mat('leaf',(.16,.45,.40),.8,noise=4),ol=.02,seg=24)
    for k in range(5): cyl((.55+.09*k,-.12,.20),.008,.25,mat('stm',(.2,.5,.25)),ol=0,rot=(.2,.1*(k-2),0));sph((.55+.09*k+.012*(k-2),-.15,.33),.045,mat(f'fl{k%2}',[(1,.45,.15),(1,.92,.8)][k%2],.6),ol=.005,seg=14)
    yb=box((.75,-.35,.10),(.26,.13,.34),Y(),ol=.010,bev=.035,rot=(-1.2,0,.2))
    r=Raccoon((-.62,-.1,0),.28);cam((-.05,-3.6,1.15),(.05,.2,1.0),44,dof=(0,0,1),f=2.8)
    def f(t):
        r.hand(0,(-.10,-.38,.26),rot=(.4,.5,0));r.hand(1,(.10,-.38,.26),rot=(.4,-.5,0));k=SM(R(t,.6,1.2));r.pose(look=(.4,-.6*k),lid=lid(t,.45,.45,1.8,3.6),brow=((0,-.32),(0,-.32)),smile=-.7,head=(.20*k,0,.18),ear=.2)
    return f
@shot('B6',TW('b5','signs'),(.3,.0,.7,1),z=(1.0,1.18),c=(.5,.42))
def _(D):
    day();g,b=button(0,0);cam((.55,-1.9,1.50),(0,0,1.30),46,dof=(0,0,1.4),f=1.6);cb=mat('web',(.95,.95,.95),.6);sp=empty((-.13,-.08,1.27));sph((0,0,0),(.03,.03,.04),BK(),sp,ol=0,seg=16);[tube([(0,0,0),(.05*math.cos(a),-.01,.05*math.sin(a)+.02),(.075*math.cos(a),0,.075*math.sin(a))],.004,BK(),sp) for a in(-.6,0,.5,2.6,3.14,3.7)];th=tube([(0,0,0),(0,0,.24)],.003,cb,sp)
    def f(t): sp.location.z=1.27+.05*math.sin(t*3)
    return f
g2('G_x',T('b6'))
# ---- chapter C
def nightbase():
    street(night=True);button(0,0);area((2.4,1.5,3),(0,0,1),35,1,(.35,.8,1));area((-1.5,-2.5,2.2),(0,0,1),60,1.2,(1,.85,.62))
@shot('C1',T('c1'),(.0,.0,1,1),z=(1.0,1.06))
def _(D):
    nightbase();r=Raccoon((-.95,-.05,0),.45);tp=empty((.13,-.12,1.19));T_=empty((0,0,0),tp);tube([(0,0,0),(.01,-.02,-.10),(.0,-.02,-.22)],.007,mat('str',(.95,.9,.8)),T_);box((0,-.02,-.36),(.50,.022,.30),mat('tg',(1,.95,.86),.6),T_,ol=.008,bev=.03);plane((0,-.034,-.36),(.47,.28),mat('tagt',img='t_tag.png',em=.25),par=T_);cam((-.25,-3.1,1.25),(-.38,0,1.18),46,dof=(-.4,-.2,1.1),f=3)
    ta=TW('c1','Remember')-T('c1')
    def f(t):
        u=SM(R(t,ta,ta+.3));T_.rotation_euler=(0,.22*math.exp(-1.2*max(t-ta,0))*math.sin((t-ta)*6) if t>ta else 0,0);idle(r,0);r.hand(1,(.34,-.30,.30+.22*(1-u)),rot=(.0,.3-1.5*u,0));r.pose(look=(.9*u,-.35*u),lid=lid(t,.2,.05,1.2),brow=((.0,.15),(.05,-.18)),smile=.1+.5*u,head=(.05*u,.10*(1-u),.10+.30*u))
    return f
@shot('C2',T('c2'),(.1,.2,.95,1),z=(1.0,1.10),c=(.5,.6))
def _(D):
    nightbase();tp=empty((.13,-.30,1.19));T_=empty((0,0,0),tp);tube([(0,0,0),(.01,-.02,-.10),(.0,-.02,-.22)],.007,mat('str',(.95,.9,.8)),T_);X=empty((0,-.02,-.36),T_);box((0,0,0),(.50,.022,.30),mat('tg',(1,.95,.86),.6),X,ol=.008,bev=.03);a=plane((0,-.014,0),(.47,.28),mat('tA',img='t_tagA.png',em=.3),par=X);b=plane((0,-.0142,0),(.47,.28),mat('tB',img='t_tagB.png',em=.3),par=X);cam((.10,-1.75,.98),(.10,0,.92),50,dof=(.1,-.14,.85),f=2)
    tm=TW('c2','About')-T('c2')
    def f(t):
        k=SM(R(t,tm-.05,tm+.35));sg=k<.5;a.hide_render=not sg;b.hide_render=sg;X.rotation_euler=(0,0,.96*(math.pi*k if k<.5 else math.pi*k-math.pi));T_.rotation_euler=(0,.12*math.exp(-1.2*t)*math.sin(t*6),0)
    return f
@shot('C3',T('c3'),(.0,.0,.55,1),z=(1.0,1.10))
def _(D):
    indoor(e=1.0);room((.15,.40,.39),(.50,.34,.24));q=random.Random(3);bm=mat('bill',img='t_bill.png',rough=.7);gb=mat('bside',(.60,.76,.56),.8);bd=mat('band',(1,.95,.86),.6)
    for lv,n in enumerate((5,4,3,2)):
        for i in range(n):
            for j in range(2 if lv<3 else 1):
                x=.95+(i-(n-1)/2)*.44;y=.35+.24*j;z=.10+.20*lv;box((x,y,z),(.42,.22,.18),gb,ol=.008,bev=.01,rot=(0,0,q.uniform(-.06,.06)));plane((x,y,z+.0925),(.41,.21),bm,rot=(0,0,0));box((x,y,z),(.10,.226,.186),bd,ol=0,bev=0)
    box((.95,.35,.98),(.26,.13,.34),Y(),ol=.010,bev=.035);tor((.95,.278,.98),.085,.018,ST(),rot=(math.pi/2,0,0),ol=.005);cyl((.95,.262,.98),.068,.06,ST(),rot=(math.pi/2,0,0),ol=.006,bev=.014)
    r=Raccoon((-.55,0,0),.18);cam((.15,-4.0,1.25),(.25,.2,.92),46,dof=(0,0,1),f=4);tr=TW('c3','remove')-T('c3')
    def f(t):
        u=SM(R(t,tr,tr+.4));r.hand(0,(-.44,-.22,.16+.26*u),rot=(-.6*u,2.6-1.6*u,0));r.hand(1,(.44,-.22,.16+.26*u),rot=(-.6*u,-2.6+1.6*u,0));lk=.8 if t<1.2 else .8-.8*SM(R(t,1.2,1.5));r.pose(look=(lk,.05),lid=lid(t,.42,.42,1.35,2.9),brow=((.01,.05),(.05,-.05)),smile=-.35,head=(.02,.12*u,.35*lk))
    return f
@shot('C4',T('c4'),(.05,.05,.95,1),z=(1.0,1.05))
def _(D):
    indoor(e=1.05);room((.86,.72,.50),(.46,.32,.24));box((0,-.45,.45),(2.8,.8,.9),mat('dsk2',(.50,.30,.18),.45),ol=.016,bev=.03);r=Raccoon((.15,.35,.30),0,coat='navy');glasses(r)
    for k in range(3):
        for j in range([9,5,3][k]): box((-1.22+.31*k,-.62,.925+.04*j),(.28,.36,.036),mat('pp%d'%(j%2),[(1,.97,.9),(.95,.80,.5)][j%2],.8),ol=.004,bev=0,rot=(0,0,.05*math.sin(j*2+k)))
    fr=empty((1.6,2.1,1.9));box((0,0,0),(1.5,.05,1.0),mat('fr'),fr,ol=.012);plane((0,-.03,0),(1.38,.88),mat('mn1',img='t_mon1.png',em=.4),par=fr);cam((0,-3.9,1.45),(0,.2,1.18),44,dof=(0,.2,1.3),f=4);tb=TW('c4','better')-T('c4')
    def f(t):
        u=SM(R(t,tb-.4,tb-.1))-SM(R(t,tb+1.0,tb+1.3));r.hand(0,(-.48,-.30,.42+.16*u),rot=(-.3,.2-1.0*u,0));r.hand(1,(.48,-.30,.42+.16*u),rot=(-.3,-.2+1.0*u,0));r.pose(look=(.0,.1),lid=lid(t,.35,.35,.7,2.5),brow=((.05*u,.0),(.05*u,-.0)),smile=.25,head=(-.03*u,.14*u,.03*math.sin(t*2)))
    return f
@shot('C5',TW('c4','So'),(.05,.12,1,1),z=(1.0,1.08))
def _(D):
    day();P=[];cs=[None,'teal','red','purple']
    for i in range(4): P.append(Raccoon((-.06-1.02*i,.0+.10*i,0),.10+.12*i,[1,.92,.78,.98][i],coat=cs[i]))
    g,b=button(.62,.20,face=-.75);cam((-.85,-4.9,1.55),(-.95,.2,.98),42,dof=(-.8,0,1),f=5)
    def f(t):
        m=max(0,math.sin(t*math.pi*5));prs(P[0],.62,.20,m);idle(P[0],0);P[0].pose(look=(.85,0),lid=(.05,.05),brow=((-.02,.35),(-.02,.35)),smile=-.4,head=(.05,.04*m,.40))
        for i,r in enumerate(P[1:]): idle(r);s_=math.sin(t*4+i*1.7);r.legs[1].rotation_euler.x=-.25*max(0,s_);r.pose(look=(.8,.1),lid=lid(t,.35,.35,.5+i*.6,2+i*.5),brow=((0,.05*i),(.02,-.05)),smile=[.1,.7,-.4][i],head=(0,.05*s_,.35))
    return f
# ---- chapter D
def elevset(door=0):
    world((.45,.48,.46),(.5,.48,.44),.7);area((0,-1.6,3.2),(0,0,1),120,1.8,(1,.93,.80));area((-2.4,-3,2),(0,0,1),50,2,(.7,.95,1));w=mat('ew',(.74,.62,.46),.35,spec=.5);plane((0,1.25,1.5),(5,4),mat('ebk',(.12,.36,.36),.6));plane((0,0,0),(6,5),mat('ef',(.34,.22,.20),.5,noise=3),rot=(0,0,0))
    for i in range(4): box((-1.8+1.2*i,1.2,1.55),(1.08,.06,2.7),w,ol=.012,bev=.02)
    cyl((0,1.08,.95),.03,4.6,ST(),rot=(0,math.pi/2,0),ol=.006)
def panel(x,y,z=1.15,face=0):
    g=empty((x,y,z));g.rotation_euler.z=face;box((0,.04,0),(.50,.08,1.05),ST(),g,ol=.012,bev=.03);bs=[]
    for k in range(8): bx=-.11+.22*(k%2);bz=.36-.17*(k//2);cyl((bx,-.015,bz),.07,.03,mat('bz',(.30,.34,.35),.3),g,rot=(math.pi/2,0,0),ol=.004);plane((bx,-.032,bz),(.09,.09),mat(f'n{k+1}',img=f't_n{k+1}.png',em=.3),par=g)
    e=empty((0,0,-.36),g);cyl((0,-.03,0),.095,.06,mat('bzo',(1,.48,.10),.3),e,rot=(math.pi/2,0,0),ol=.006,bev=.012);a=plane((0,-.062,0),(.125,.125),mat('cl',img='t_close.png',em=.3),par=e);return g,e
@shot('D1',T('d1'),(.1,0,.9,1),z=(1.0,1.14),c=(.5,.45))
def _(D):
    day();button(.92,.45);r=Raccoon((0,.2,0),0);cab(-3,3.7);cam((0,-3.0,1.30),(0,0,1.25),50,dof=(0,-.1,1.3),f=1.8)
    def f(t):
        idle(r,0);r.hand(1,(.30,-.40,.34+.12*SM(R(t,.3,.6))),rot=(-.5,-.2,0),point=True);r.pose(look=(0,.05),lid=lid(t,.35,.12,1.3),brow=((-.02,.22),(.06,-.15)),smile=.5,head=(.06,-.06,.0))
    return f
@shot('D2',T('d2'),(.0,.05,.70,1),z=(1.0,1.10),c=(.6,.55))
def _(D):
    elevset();g,e=panel(.72,.30,1.18,-.55);r=Raccoon((-.05,-.0,0),.05);w=box((-.33,-.40,.68),(.02,.02,.02),BK(),ol=0);cam((-.05,-3.3,1.25),(.25,.2,1.10),48,dof=(0,0,1.2),f=3);h1=TW('d2','hit')-T('d2');h2=TW('d2','hit',1)-T('d2');tn=TW('d2','Nothing')-T('d2')
    def f(t):
        m=0
        for h in(h1+.25,h2+.1,h2+.35,h2+.6,h2+.85): m=max(m,math.sin(R(t,h,h+.22)*math.pi))
        e.location.y=.025*m;idle(r,0);r.press(1,(.70,.22,.83),(.72,.62,-.12),.10*(1-m));n=SM(R(t,tn-.3,tn));r.pose(look=(.8-.8*n,-.1*(1-n)),lid=lid(t,.08+.36*n,.08+.36*n,tn+.3),brow=((-.02+.02*n,.36-.3*n),(-.02+.02*n,.36-.3*n)),smile=-.5+.2*n,head=(.05,.04*m,.42-.42*n),squash=1+.02*m)
    return f
@shot('D3',T('d3'),(.0,.0,1,1),z=(1.0,1.05))
def _(D):
    world((.5,.52,.5),(.5,.48,.44),.75);area((0,-3,3.4),(0,0,1),190,2.4,(1,.92,.80));area((0,1.9,2.6),(0,1,1),60,1,(1,.9,.7));plane((0,0,0),(12,9),mat('lf',(.56,.50,.44),.4,noise=2),rot=(0,0,0));wl=mat('lw',(.16,.42,.41),.8)
    for sx in(-1,1): box((2.65*sx,1.3,1.7),(3.4,.2,3.4),wl,ol=.012,bev=0)
    box((0,1.3,3.0),(2,.2,.9),wl,ol=.012,bev=0);plane((0,2.7,1.4),(2.2,3),mat('ew',(.74,.62,.46),.35))
    for sx in(-1,1): box((1.0*sx,1.18,1.3),(.10,.2,2.6),ST(),ol=.01,bev=.01)
    dl=box((-.82,1.32,1.28),(.9,.05,2.5),ST(),ol=.01,bev=.01);dr=box((.82,1.32,1.28),(.9,.05,2.5),ST(),ol=.01,bev=.01)
    wc=empty((0,0,0));r=Raccoon((0,0,.16),0,.92,coat='teal');r.root.parent=wc
    for l in r.legs: l.rotation_euler.x=-1.35;l.location.z=.34
    for sx in(-1,1): tor((.50*sx,.12,.42),.38,.035,BK(),wc,rot=(0,math.pi/2,0),ol=.008);tor((.54*sx,.12,.42),.32,.012,ST(),wc,rot=(0,math.pi/2,0),ol=0);cyl((.50*sx,.12,.42),.05,.10,ST(),wc,rot=(0,math.pi/2,0),ol=.005);[tube([(.50*sx,.12,.42),(.50*sx,.12+.36*math.cos(a),.42+.36*math.sin(a))],.006,ST(),wc) for a in(0,1.05,2.1,3.14,4.2,5.2)];tor((.36*sx,-.42,.12),.09,.03,BK(),wc,rot=(0,math.pi/2,0),ol=.006)
    box((0,.38,.72),(.80,.06,.62),mat('seat',(.86,.22,.16),.6),wc,ol=.01,bev=.03);box((0,.08,.38),(.80,.6,.06),mat('seat'),wc,ol=.01,bev=.02)
    r2=Raccoon((1.55,-.3,0),-.35,coat=None);cam((.4,-5.0,1.5),(.25,.8,1.15),40)
    def f(t):
        k=SM(R(t,.6,4.6));wc.location=(-1.9+1.9*k,-.9+2.2*k,0);wc.rotation_euler=(0,0,.7-.7*k+math.pi*0);p=math.sin(t*5)*(k<.98);r.hand(0,(-.46,-.02+.12*p,.24),rot=(1.3,0,0));r.hand(1,(.46,-.02+.12*p,.24),rot=(1.3,0,0));r.pose(look=(.3,.1),lid=lid(t,.15,.15,1,3.4),brow=((.02,0),(.02,0)),smile=1,head=(0,.02*p,.15));idle(r2);r2.pose(look=(-.8,0),lid=lid(t,.2,.2,2,4.2),brow=((.03,0),(.03,0)),smile=.6,head=(0,0,-.35))
    return f
@shot('D4',T('d4'),(.3,.3,.9,1),act=(.2,1.6),z=(1.0,1.12),c=(.5,.6))
def _(D):
    elevset();g,e=panel(0,0,1.15,0);cam((-.25,-1.55,1.0),(0,0,.98),46,dof=(0,0,.85),f=2);L=empty((0,-.12,.79));G=mat('gold',(1,.76,.14),.22,spec=.9);box((0,0,-.02),(.24,.08,.20),G,L,ol=.008,bev=.03);tor((0,0,.08),.075,.018,ST(),L,rot=(math.pi/2,0,0),ol=.005,arc=.52);cyl((0,-.045,-.01),.022,.01,BK(),L,rot=(math.pi/2,0,0),ol=0);box((0,-.045,-.05),(.016,.01,.06),BK(),L,ol=0,bev=0)
    tc=TW('d4',"can't")-T('d4')
    def f(t): k=back(R(t,tc-.6,tc-.35));L.scale=(max(k,.001),)*3;L.rotation_euler.y=.25*math.sin(t*16)*math.exp(-3*max(t-tc+.35,0))
    f.act=(0,tc+.8);return f
@shot('D5',TW('d4','Firefighters'),(.05,.0,.95,1),z=(1.0,1.10))
def _(D):
    elevset();g,e=panel(.95,.35,1.18,-.45);r=Raccoon((-.05,0,0),.05,coat='navy');helmet(r);cam((0,-3.4,1.30),(.22,.1,1.18),46,dof=(0,0,1.2),f=3);K=empty((0,-.06,.05),r.arm[1]['h']);G=mat('gold',(1,.76,.14),.22,spec=.9);tor((0,0,.06),.065,.018,G,K,rot=(math.pi/2,0,0),ol=.006);box((0,0,.20),(.028,.028,.18),G,K,ol=.006,bev=.005);box((.035,0,.27),(.05,.024,.03),G,K,ol=.005,bev=.004);box((.03,0,.22),(.04,.024,.025),G,K,ol=.005,bev=.004);tk=TW('d4','They')-TW('d4','Firefighters')
    def f(t):
        u=back(R(t,tk,tk+.3));idle(r,0);r.hand(1,(.36,-.36,.18+.44*u),rot=(-.1,.1-2.4*(1-min(u,1)),0));r.pose(look=(.3*u,.1),lid=lid(t,.3,.1,.8,2.2),brow=((.0,.1),(.05,-.18)),smile=.6+.6*u,head=(-.03,.06*u,.10))
    return f
def office(cold):
    if cold: world((.36,.52,.66),(.5,.6,.68),.75);area((-3,-3.5,4),(0,0,1),130,2,(.65,.85,1));area((3,-3,3),(0,0,1),60,2,(.55,.8,1))
    else: world((.60,.50,.38),(.6,.5,.4),.75);area((-3,-3.5,4),(0,0,1),220,2,(1,.78,.50));area((3,-3,3),(0,0,1),70,2,(1,.85,.65))
    room((.62,.70,.70) if cold else (.90,.74,.52),(.36,.42,.46) if cold else (.50,.36,.26))
    wn=empty((-1.9,2.15,1.9));box((0,0,0),(1.5,.06,1.3),mat('fr'),wn,ol=.012);box((0,-.03,0),(1.32,.05,1.12),mat('sky',(.62,.82,.92),.3,em=.6),wn,ol=0,bev=0);box((0,-.06,0),(.05,.05,1.2),mat('fr'),wn,ol=0,bev=0)
def thermostat(x,y,z,sc=1,cold=True):
    g=empty((x,y,z));g.scale=(sc,)*3;box((0,.03,0),(.44,.07,.56),mat('cream2',(1,.95,.86),.5),g,ol=.010,bev=.03);a=plane((0,-.008,.14),(.34,.15),mat('s61',img='t_61.png',em=.9),par=g);b=plane((0,-.0085,.14),(.34,.15),mat('s72',img='t_72.png',em=.9),par=g);d=empty((0,-.02,-.10),g);cyl((0,-.02,0),.12,.07,mat('coat',(1,.58,.06),.38,spec=.5),d,rot=(math.pi/2,0,0),ol=.008,bev=.015);box((0,-.062,.07),(.022,.012,.07),BK(),d,ol=0,bev=0)
    def st(k): a.hide_render=k>.5;b.hide_render=k<=.5;d.rotation_euler.y=-1.0+2.0*k
    st(0);return g,st
@shot('D6',T('d5'),(.15,.05,.85,1),z=(1.0,1.08))
def _(D):
    office(True);thermostat(1.05,2.1,1.55);r=Raccoon((-.1,0,0),.05);scarf(r);cam((.1,-3.5,1.25),(.15,.2,1.15),46,dof=(0,0,1.2),f=4);box((-1.75,.5,.42),(1.1,.7,.84),mat('dsk2',(.50,.30,.18),.45),ol=.014,bev=.03);box((-1.75,.6,1.08),(.62,.05,.42),BK(),ol=.012,bev=.02)
    def f(t):
        s_=.012*math.sin(t*46);r.body.location.x=s_;r.hand(0,(.12,-.36,.36+s_),rot=(1.2,1.2,0));r.hand(1,(-.12,-.40,.30-s_),rot=(1.2,-1.2,0));r.pose(look=(.4,.0),lid=lid(t,.25,.25,1.1),brow=((0,-.32),(0,-.32)),smile=-.5,head=(.06,s_*2,.12),ear=.2)
    return f
@shot('D7',TW('d5','You',1),(.1,.05,1,1),z=(1.0,1.10))
def _(D):
    office(True);g,st=thermostat(0,2.1,1.5,1.6);A=empty((0,0,0));O=mat('coat',(1,.58,.06),.38,spec=.5);K=mat('mask',(.17,.15,.17),.75);cyl((0,0,-.62),.135,.95,O,A,ol=.012);tor((0,0,-.16),.115,.032,mat('coatin',(.86,.42,.03),.6),A,ol=.008);sph((0,0,-.06),(.11,.10,.10),K,A,ol=.010)
    for x,y,z in((-.06,-.02,.06),(0,-.05,.06),(.06,-.03,.05)): sph((x,y,z),(.04,.04,.075),K,A,ol=.008)
    sph((-.09,.03,.0),(.035,.036,.07),K,A,ol=.008);cam((-.25,.05,1.55),(.05,2.1,1.42),46,dof=(0,2,1.4),f=2)
    def f(t):
        q=SM(R(t,0,.25));k=SM(R(t,.35,1.1));st(k);d=V((-.45,.75,.40)).normalized();tw=d.to_track_quat('Z','Y');A.rotation_mode='QUATERNION';from mathutils import Quaternion as Q;A.rotation_quaternion=tw@Q((0,0,1),-.5+1.0*k);A.location=V((.06,1.88,1.27))-d*(.08+.5*(1-q))
    return f
@shot('D8',TW('d5','And',1),(.1,.0,.9,1),z=(1.0,1.12))
def _(D):
    office(False);g,st=thermostat(1.05,2.1,1.55);st(1);r=Raccoon((-.1,0,0),.03);cam((.05,-3.2,1.25),(.05,.1,1.18),46,dof=(0,0,1.2),f=3)
    def f(t):
        k=SM(R(t,.3,.9));r.hand(0,(-.16,-.36,.30),rot=(.9,.8,0));r.hand(1,(.16,-.36,.30),rot=(.9,-.8,0));r.pose(look=(0,.2),lid=(.2+.75*k,.2+.75*k),brow=((.03*k,-.1),(.03*k,-.1)),smile=1.4*k,head=(-.10*k,.07*math.sin(t*2.5)*k,0),squash=1-.02*k)
    return f
@shot('D9',T('d6'),(.3,.0,1,1),z=(1.0,1.08))
def _(D):
    indoor(e=.95);room((.13,.36,.36),(.42,.30,.24));wl=box((-.85,.5,1.4),(.16,2.0,2.8),mat('plw',(.90,.82,.66),.9),ol=.012,bev=0);t_=empty((-.98,-.40,1.35));gg=empty((-1.02,-.1,0));
    g,st=thermostat(-.80,-.62,1.42,1.25);st(1);g.rotation_euler.z=.0;wr=mat('wire',(1,.46,.10),.35,em=.3);wv=tube([(-.55,-.50,1.42),(-.25,-.50,1.40),(-.05,-.50,1.15),(-.02,-.50,.80),(.10,-.50,.62)],.022,wr);[tube([(.10,-.50,.62),(.14+.03*k,-.5,.55-.02*abs(k)),(.16+.05*k,-.5,.50)],.008,ST()) for k in(-1,0,1)]
    r=Raccoon((.85,-.2,0),-.30);cam((.0,-3.6,1.25),(.10,0,1.12),44,dof=(.3,-.3,1.2),f=4);ta=TW('d6','about')-T('d6')
    def f(t):
        u=SM(R(t,ta,ta+.4));idle(r,1);r.hand(0,(-.36,-.36,.18+.26*u),rot=(-.5,.3+1.6*(1-u),0),point=u>.4);r.pose(look=(-.85*u,-.35*u),lid=lid(t,.3,.08,1.5,2.7),brow=((.05,-.15),(-.0,.15)),smile=-.15,head=(.05*u,.0,-.10-.30*u))
    return f
g2('G_survey',TW('d6','trade')-.35)
g2('G_5170',T('d7'))
@shot('D10',T('d8'),(.0,.0,1,1),z=(1.0,1.08))
def _(D):
    indoor(e=.95);room((.13,.36,.36),(.42,.30,.24));box((0,.30,1.4),(.16,2.6,2.8),mat('plw',(.90,.82,.66),.9),ol=.012,bev=0);g,st=thermostat(-.32,-1.02,1.45,1.0);st(1);r=Raccoon((-1.30,-.35,0),.25,coat='purple');r2=Raccoon((1.55,-.2,0),-.30,coat='green');cyl((0,0,.55),.36,.10,mat('hyd',(.9,.22,.12),.35),r2.head,ol=.01);sph((0,0,.60),(.35,.33,.18),mat('hyd'),r2.head,ol=.01)
    H=mat('hose',(.10,.50,.47),.4);tube([(1.15,-.55,.72),(.85,-.60,.45),(.55,-.60,.50),(.35,-.60,.95),(.22,-.60,1.30)],.035,H);cyl((.20,-.60,1.36),.05,.10,ST(),ol=.006,rot=(0,-.4,0));pf=[sph((0,0,0),1,mat('puff',(1,1,1),.9,em=.35),ol=0,seg=20) for _ in range(5)];cam((.10,-4.9,1.35),(.10,0,1.12),40)
    def f(t):
        for i,p in enumerate(pf): a=(t*1.6+i/5)%1;p.location=(.16-.30*a*math.sin(i),-.62,1.45+.45*a);s_=.03+.09*a;p.scale=(s_*(1-a**3),)*3
        idle(r,0);r.hand(1,(.30,-.36,.30),rot=(.6,-.6,0));k=SM(R(t,TW('d8','complaints')-T('d8')-.3,TW('d8','complaints')-T('d8')));r.pose(look=(.5*(1-k),.25),lid=lid(t,.1+.6*k,.1+.6*k,1.2),brow=((.02,-.1),(.02,-.1)),smile=.2+1.1*k,head=(-.05*k,.05*math.sin(t*2),.2));r2.hand(0,(-.30,-.38,.38),rot=(-.3,0,0));idle(r2,1);r2.pose(look=(-.7,.2),lid=lid(t,.35,.12,.9,3),brow=((.05,-.15),(0,.15)),smile=.9,head=(0,.04*math.sin(t*2+1),-.25))
    return f
# ---- chapter E
@shot('E1',T('e1'),(.1,0,.9,1),z=(1.0,1.12),c=(.5,.45))
def _(D):
    world((.06,.30,.30),(.12,.44,.42),.9);area((-2.5,-3,3.5),(0,0,1.2),170,2,(1,.88,.70));area((3,-2,2),(0,0,1.2),60,2,(.6,1,.95));plane((0,2.5,2),(16,9),mat('tb',(.06,.34,.33),.9));r=Raccoon((0,0,0),0);cam((0,-2.8,1.30),(0,0,1.26),50)
    Q_=[]
    for k,(x,z,s_) in enumerate(((-.95,1.75,.8),(.98,1.6,1),(.75,2.1,.6))):
        e=empty((x,.5,z));m=mat('coat',(1,.58,.06),.38);tube([(-.12,0,.10),(-.10,0,.24),(.06,0,.28),(.14,0,.16),(.04,0,.04),(.0,0,-.06)],.045,m,e);sph((0,0,-.19),.052,m,e,ol=.006,seg=20);e.scale=(s_,)*3;Q_.append(e)
    def f(t):
        for k,e in enumerate(Q_): e.rotation_euler.y=.18*math.sin(t*3+k*2);e.location.z=[1.75,1.6,2.1][k]+.04*math.sin(t*2.4+k)
        idle(r,0);r.hand(1,(.16,-.46,.62),rot=(-.2,-.5,0),point=False);r.pose(look=(.3,.7),lid=lid(t,.2,.1,1.1),brow=((.0,.15),(.06,-.15)),smile=.0,head=(-.02,.12,.05))
    return f
def lotto():
    indoor(e=1.05);room((.80,.46,.30),(.42,.30,.24));box((0,-.55,.72),(3.0,.75,.10),mat('dsk2',(.50,.30,.18),.45),ol=.014,bev=.02);[cyl((1.35*sx,-.55,.35),.05,.7,mat('dsk2'),ol=.01) for sx in(-1,1)]
@shot('E2',T('e2'),(.0,.0,.75,1),z=(1.0,1.08))
def _(D):
    lotto();r=Raccoon((-.45,.15,.22),.05,coat='white');glasses(r);bk=mat('band',(1,.95,.86),.6);R_=[]
    bx=empty((.75,-.5,.77));box((0,0,.17),(.62,.42,.34),mat('hyd',(.9,.22,.12),.35),bx,ol=.012,bev=.03);TK=[tkt(bx,(-.18+.12*i,0,.40),'t_tk1.png' if i%2 else 't_tk2.png',rot=(math.pi/2,0,.15*(i-1.5)),s=1.1) for i in range(4)]
    h=tkt(r.arm[1]['h'],(0,-.06,.20),'t_tk2.png',rot=(math.pi/2,0,0),s=1.15);cam((.05,-3.9,1.55),(.12,0,1.22),44,dof=(-.2,0,1.3),f=4)
    def f(t):
        s_=math.sin(t*3);r.hand(0,(-.42,-.42,.56),rot=(1.2,0,0));r.hand(1,(.38,-.40,.60+.03*s_),rot=(-.1,.12*s_,0));r.pose(look=(.2+.3*math.sin(t*1.1),-.05),lid=lid(t,.2,.2,1,2.8,5),brow=((.02,0),(.05,-.1)),smile=.7,head=(0,.04*s_,.10*math.sin(t*1.1)))
    return f
@shot('E3',T('e3'),(.0,.0,1,1),z=(1.0,1.06))
def _(D):
    lotto();a=Raccoon((-.95,.15,.22),.12,coat='teal');b=Raccoon((.95,.15,.22),-.12,coat='red');cam((0,-4.4,1.55),(0,0,1.22),42);t1=tkt(None,(-.75,-.5,.79),'t_tk1.png',rot=(-.0,0,.1),s=1.2);F_=[tkt(None,(.45+.22*i,-.55,.79),'t_tk1.png' if i%2 else 't_tk2.png',rot=(0,0,.25*(2-i)),s=.9) for i in range(5)];h=tkt(b.arm[0]['h'],(0,-.06,.20),'t_tk2.png',rot=(math.pi/2,0,0),s=1.1);to=TW('e3','pick')-T('e3')
    def f(t):
        k=SM(R(t,.1,.6));t1.location=(-.75,-.5-1.2*(1-k),.79+.3*(1-k));a.hand(0,(-.40,-.40,.56),rot=(1.2,0,0));a.hand(1,(.36,-.40,.54),rot=(1.2,0,0));a.pose(look=(.2,-.6),lid=lid(t,.42,.42,1.3,3),brow=((0,.0),(0,.0)),smile=-.15,head=(.10,0,.05))
        u=SM(R(t,to,to+.6));h.scale=(1 if u>.5 else .001,)*3;F_[3].scale=(.001 if u>.5 else 1,)*3;sc=math.sin(min(t,to)*4)*.15;b.hand(0,(-.30+sc*(1-u),-.44,.56+.18*u),rot=(1.2*(1-u)-.1,0,0),point=u<.4);b.hand(1,(.40,-.40,.56),rot=(1.2,0,0));b.pose(look=(-.4,-.6*(1-u)+.1*u),lid=lid(t,.12,.12,to+1.2),brow=((.03*u,-.0),(.03*u,0)),smile=.3+1.0*u,head=(.10*(1-u),.08*u,-.1))
    return f
g2('G_bars',T('e4'))
@shot('E6',T('e6'),(.0,.0,1,1),z=(1.0,1.08))
def _(D):
    day();c=empty((0,.2,0));bx=mat('cbx',(.78,.58,.36),.9,noise=6)
    r=Raccoon((-.0,.35,-.05),0);[box((0,-.42*s_+.35,.30),(1.5,.05,.60),bx,c,ol=.012,bev=0) for s_ in(-1,1)];[box((.75*sx,.35,.30),(.05,.88,.60),bx,c,ol=.012,bev=0) for sx in(-1,1)];r.root.parent=c;S_=box((0,-.105,.30),(1.2,.012,.24),BK(),c,ol=0,bev=0);plane((0,-.115,.30),(1.18,.235),mat('ctl',img='t_ctrl.png',em=.2),par=c)
    for sx in(-1,1): cyl((.52*sx,-.12,.09),.14,.04,BK(),c,rot=(math.pi/2,0,0),ol=.008)
    w=empty((0,-.10,.78),c);w.rotation_euler.x=-.45;ww=empty((0,0,0),w);tor((0,0,0),.24,.032,mat('hyd',(.9,.22,.12),.35),ww,rot=(math.pi/2,0,0),ol=.008);[box((.11*math.cos(q),0,.11*math.sin(q)),(.22,.03,.04),ST(),ww,ol=.004,bev=.005,rot=(0,-q,0)) for q in(.5,2.64,4.71)];tube([(0,0,0),(0,.12,-.30)],.03,ST(),w)
    C_=[(cab(-5,3.6),-5,3.4),(cab(-10,3.6),-10,3.4),(cab(5,6.4,-1),6,-3)];cam((.3,-3.7,1.45),(0,.3,1.02),44,dof=(0,.2,1.1),f=4)
    def f(t):
        s_=math.sin(t*3.2);ww.rotation_euler.y=.6*s_;c.rotation_euler.y=.03*s_;c.location.z=.015*abs(math.sin(t*9));r.hand(0,(-.24+.03*s_,-.42,.50+.12*s_),rot=(-.3,.3,0));r.hand(1,(.24+.03*s_,-.42,.50-.12*s_),rot=(-.3,-.3,0));r.pose(look=(.5*s_,.05),lid=lid(t,.1,.1,1.5,4),brow=((.02,.12),(.02,.12)),smile=1.4,head=(0,.10*s_,.12*s_));
        for q,x,v in C_: q.location.x=x+v*t
    return f
# ---- chapter F
def aps(x,y,z=1.05):
    g=empty((x,y,0));cyl((0,.12,1.4),.06,2.8,mat('pole',(.10,.30,.29),.4,spec=.5),g,ol=.009);box((0,0,z),(.32,.16,.62),BK(),g,ol=.010,bev=.05);plane((0,-.083,z+.09),(.25,.33),mat('aps',img='t_aps.png',em=.5),par=g);b=empty((0,0,0),g);cyl((0,-.09,z-.19),.075,.06,mat('apb',(1,.86,.45),.3,em=1.3),b,rot=(math.pi/2,0,0),ol=.007,bev=.015);return g,b
def eve(): street(night=True);area((-2,-3,3),(0,0,1),150,2,(1,.82,.60));area((2.6,1.2,3),(0,0,1),40,1,(.35,.8,1))
@shot('F1',T('f1'),(.0,.0,1,1),z=(1.0,1.06))
def _(D):
    eve();aps(.70,.30);r=Raccoon((0,0,0),0);cam((.15,-3.9,1.3),(.2,.2,1.15),44,dof=(.2,0,1.1),f=4);tl_=TW('f1','look')-T('f1')
    def f(t):
        k=min(1,t/tl_);r.root.location.x=-1.9+1.75*k;w=k<1;s_=math.sin(t*9)*w;r.legs[0].rotation_euler.x=.5*s_;r.legs[1].rotation_euler.x=-.5*s_;r.root.rotation_euler.z=.75-.60*SM(R(t,tl_-.2,tl_+.1));r.hand(0,(-.40,-.12-.1*s_,.18),rot=(0,2.6,0));r.hand(1,(.40,-.12+.1*s_,.18),rot=(0,-2.6,0));u=SM(R(t,tl_,tl_+.25));r.pose(look=(.2+.7*u,-.1*u),lid=lid(t,.35-.3*u,.35-.3*u,1),brow=((.05*u,0),(.06*u,-.1*u)),smile=.2,head=(0,.03*s_,.05+.4*u))
    return f
@shot('F2',T('f2'),(.30,.35,1,1),z=(1.0,1.08),c=(.5,.5))
def _(D):
    eve();g,b=aps(0,0);area((0,-1.6,1.4),(0,0,1),18,.6,(1,.85,.55));A=empty((0,0,0));O=mat('coat_teal',(.08,.52,.50),.42,spec=.5);K=mat('mask',(.17,.15,.17),.75);cyl((0,0,-.62),.135,.95,O,A,ol=.012);tor((0,0,-.16),.115,.032,mat('ctd',(.05,.38,.37),.6),A,ol=.008);sph((0,0,-.06),(.105,.10,.10),K,A,ol=.010);sph((-.045,.0,.09),(.037,.037,.115),K,A,ol=.008);[sph((x,-.04,.03),(.04,.04,.05),K,A,ol=.008) for x in(0,.045,.085)];cam((-.35,-1.55,1.12),(.03,0,1.02),46,dof=(0,-.1,1),f=2);tp=TW('f2','Push')-T('f2')
    def f(t):
        k=SM(R(t,tp-.25,tp+.05));b.location.y=.02*(tp<t<tp+.5);d=V((-.42,.82,.30)).normalized();q=d.to_track_quat('Z','Y');A.rotation_euler=q.to_euler();v=.004*math.sin(t*90)*(t>tp+1.1);A.location=V((v,-.125,.86))-d*(.205+.5*(1-k))-q@V((-.045,0,0))
    return f
@shot('F3',TW('f2','tells'),(.0,.0,1,1),z=(1.0,1.07))
def _(D):
    eve();g,b=aps(.72,.25);r=Raccoon((-.06,0,0),.04,coat='teal');glasses(r,True);cn=mat('cane',(1,1,1),.3,em=.15);tube([(-.44,-.30,.44),(-.62,-.62,.02)],.018,cn,r.root);tube([(-.60,-.585,.07),(-.63,-.64,.0)],.021,mat('hyd',(.9,.22,.12),.35),r.root);s_,st=pedsig(2.0,1.4,2.45,-.3);cyl((2.0,1.6,1.2),.055,2.4,mat('pole'),ol=.009);cam((.0,-4.0,1.35),(.50,.2,1.28),42,dof=(.1,0,1.2),f=4);tw=TW('f2','walk')-TW('f2','tells')
    def f(t):
        st('walk' if t>tw else 'hand');r.hand(0,(-.44,-.30,.16),rot=(1.2,0,0));r.press(1,(.70,.13,.86),(.78,.55,-.18),0);k=SM(R(t,tw,tw+.4));r.pose(look=(0,0),lid=(.2,.2),brow=((.03*k,-.05),(.03*k,-.05)),smile=.4+.9*k,head=(-.03,.10-.05*k,.25),ear=-.05)
    return f
g2('G_10k',T('f3'))
@shot('F5',T('f4'),(.25,.2,1,1),z=(1.0,1.10))
def _(D):
    day();g,b=button(0,0);A=empty((0,0,0));O=mat('coat',(1,.58,.06),.38,spec=.5);K=mat('mask',(.17,.15,.17),.75);cyl((0,0,-.62),.135,.95,O,A,ol=.012);tor((0,0,-.16),.115,.032,mat('coatin',(.86,.42,.03),.6),A,ol=.008);sph((0,0,-.06),(.105,.10,.10),K,A,ol=.010);sph((-.045,.0,.09),(.037,.037,.115),K,A,ol=.008);[sph((x,-.045,.03),(.04,.04,.05),K,A,ol=.008) for x in(0,.045,.085)];cam((-.42,-1.55,1.20),(.04,-.1,1.03),52,dof=(0,-.1,1.02),f=1.6);tp=TW('f4','Push')-T('f4')
    def f(t):
        k=SM(R(t,tp-.2,tp+.12))-SM(R(t,tp+.55,tp+.8))*.35;on=tp+.08<t<tp+.6;b.location.y=.032*on;d=V((-.42,.80,.36)).normalized();q=d.to_track_quat('Z','Y');A.rotation_euler=q.to_euler();A.location=V((.02,-.140+b.location.y,1.02))-d*(.205+.42*(1-k))-q@V((-.045,0,0))
    return f
@shot('F6',T('f5'),(.0,.05,1,1),z=(1.0,1.06))
def _(D):
    world((.50,.50,.62),(1,.72,.48),1.0);street();world((.42,.48,.62),(1,.74,.50),.95)
    for o in D_.objects:
        if o.type=='LIGHT' and o.data.type=='SUN': o.data.color=(1,.70,.42);o.rotation_euler=(1.05,.2,.75)
    r=Raccoon((0,3.3,-.12),-.75,coat='teal');glasses(r,True);cn=empty((0,0,0),r.root);tube([(-.40,-.40,.46),(-.40,-.95,.03)],.018,mat('cane',(1,1,1),.3,em=.15),cn);[cab(x,y,dx) for x,y,dx in((-3.0,3.6,1),(-6.0,3.6,1),(-3.2,5.9,1),(4.4,3.6,-1),(4.6,5.9,-1))];cam((1.2,-2.4,1.4),(.45,3.3,1.0),40)
    def f(t):
        r.root.location=(1.5-.50*t,3.2,-.12);s_=math.sin(t*8);r.legs[0].rotation_euler.x=.5*s_;r.legs[1].rotation_euler.x=-.5*s_;cn.rotation_euler.z=.18*math.sin(t*8+1);r.hand(0,(-.40,-.38,.18),rot=(1.2,0,0));r.hand(1,(.42,-.12+.12*s_,.24),rot=(.3,-2.4,0));r.pose(look=(0,0),lid=(.2,.2),brow=((.02,0),(.02,0)),smile=1.2,head=(-.05,.05*s_,.25),squash=1+.02*abs(s_))
    return f
@shot('F7',T('f6'),(.0,.0,.66,1),z=(1.0,1.08),c=(.4,.5))
def _(D):
    day();r=Raccoon((-.75,-.1,0),.12);cab(-3.4,3.7);P=[button(.35+.62*i,.6,face=-.1) for i in range(3)];cam((.1,-3.6,1.25),(.10,.1,1.20),46,dof=(-.7,-.2,1.2),f=3);tl_=TW('f6','Leave')-T('f6')
    def f(t):
        s_=math.sin(t*2.6);idle(r,0);u=SM(R(t,.4,.7));v=SM(R(t,tl_,tl_+.3));r.hand(1,(.32+.04*v,-.40,.20+.34*u-.10*v+.02*s_),rot=(-.6+.4*v,-.1+.3*v,0),point=v<.5);r.pose(look=(.1+.5*v,.05),lid=lid(t,.18,.08,1.2,3.1,5.2,7),brow=((.0,.1),(.05,-.15)),smile=.9,head=(.02,.06*s_,.05+.20*v),squash=1+.008*math.sin(t*5))
    return f
D_=D
OL.sort()
SEQ=[(n,t0,(OL[i+1][0] if i+1<len(OL) else TOTAL)) for i,(t0,n) in enumerate(OL)]
W_,H_=1280,720
def setup(name):
    d=SH[name];a,b=[(x,y) for n,x,y in SEQ if n==name][0];s=reset();s.render.resolution_x,s.render.resolution_y=W_,H_;s.render.image_settings.file_format='PNG';s.render.image_settings.compression=15
    f=d['f'](b-a);return d,a,b,C.scene,f
def rend(s,p,box=None,smp=5):
    s.cycles.samples=smp
    if box: s.render.use_border=True;s.render.use_crop_to_border=True;x0,y0,x1,y1=box;s.render.border_min_x=round(x0*W_)/W_+1e-5;s.render.border_max_x=round(x1*W_)/W_+1e-5;s.render.border_min_y=1-round(y1*H_)/H_+1e-5;s.render.border_max_y=1-round(y0*H_)/H_+1e-5
    else: s.render.use_border=False
    q=p[:-4]+'_tmp.png';s.render.filepath=q;bpy.ops.render.render(write_still=True);os.rename(q,p)
