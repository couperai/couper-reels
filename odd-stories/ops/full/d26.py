import sh,sys,json,random,math
sh.W_,sh.H_=720,1280
from sh import *
import look
AL=json.load(open('/home/claude/odd/d26/al.json'))
def tw(k,l,w,n=0): return [x for x in AL[k]['L'][l] if x[0].lower().startswith(w)][n][1]+.08
def ls(k,l): return AL[k]['L'][l][0][1]+.08
CB=lambda:mat('cardb',(.74,.54,.34),.85);CBD=lambda:mat('cardd',(.56,.38,.22),.9);WHT=lambda:mat('plw',(.96,.96,.93),.28,spec=.6)
def saver(loc,s=1,par=None,ol=.006,shades=False):
    e=empty(loc,par);e.scale=(s,)*3;cyl((0,0,.115),.10,.018,WHT(),e,ol=ol,bev=.006,seg=32);tor((0,0,.120),.095,.010,WHT(),e,ol=0)
    for k in range(3): a=k*2.094+.52;cyl((.062*math.cos(a),.062*math.sin(a),.055),.011,.11,WHT(),e,ol=ol*.7,seg=14,r2=.016)
    if shades:
        g=empty((0,-.112,.080),e);m=mat('dkg',(.03,.04,.05),.08,spec=.9)
        for sx in(-1,1): sph((.042*sx,0,0),(.036,.012,.026),m,g,ol=.003,seg=20)
        cyl((0,-.004,.006),.006,.05,m,g,rot=(0,math.pi/2,0),ol=0,seg=10);SV['g']=g
    return e
SV={}
def pizza(loc,R_=.42,par=None,seed=2):
    r=random.Random(seed);e=empty(loc,par);cr=mat('crust',(.86,.56,.24),.7,noise=9);ch=mat('cheese',(1,.78,.30),.32,noise=6,spec=.5);pp=mat('pepp',(.74,.16,.09),.38,noise=30,spec=.5);bs=mat('basil',(.20,.48,.16),.5)
    cyl((0,0,.012),R_*.98,.03,cr,e,ol=.006);tor((0,0,.030),R_*.94,.036,cr,e,ol=.007);cyl((0,0,.030),R_*.90,.022,ch,e,ol=0,seg=48)
    P=[]
    for _ in range(200):
        a=r.uniform(0,6.28);d=R_*math.sqrt(r.uniform(.07,.62))
        q=(d*math.cos(a),d*math.sin(a))
        if all(math.hypot(q[0]-p[0],q[1]-p[1])>R_*.25 for p in P): P.append(q);cyl((*q,.046),R_*.105,.012,pp,e,ol=.003,bev=.004,seg=24)
        elif r.random()<.12: sph((*q,.045),(.022,.012,.006),bs,e,ol=0,seg=12,rot=(0,0,a))
    for _ in range(26): a=r.uniform(0,6.28);d=R_*r.uniform(.1,.85);sph((d*math.cos(a),d*math.sin(a),.040),(r.uniform(.02,.05),r.uniform(.02,.05),.010),ch,e,ol=0,seg=14)
    look._bump(ch,14,.5,.02);look._bump(cr,20,.5,.012);return e
def kitchen(wall=(.72,.34,.26),night=True,seed=1):
    r=random.Random(seed);world((.30,.24,.20),(.40,.28,.20),.55)
    b=box((0,2.6,2),(9,.2,6),mat('br9',wall,.85,brick=3.2),ol=0,bev=0);wd=mat('woodk',(.46,.27,.14),.45,noise=3);plane((0,0,0),(16,12),mat('flk',(.50,.36,.26),.5,noise=2),rot=(0,0,0))
    for z in(1.55,2.25):
        box((0,2.38,z),(4.6,.30,.05),wd,ol=.01)
        x=-2.1
        while x<2.1:
            h=r.uniform(.16,.34);c=r.randrange(6);cyl((x,2.36,z+.025+h/2),r.uniform(.05,.10),h,mat(f'jr{c}',[(.80,.20,.12),(.93,.72,.24),(.22,.46,.26),(.90,.86,.74),(.60,.30,.14),(.16,.42,.44)][c],.25,spec=.7),ol=.006,seg=20,bev=.01);x+=r.uniform(.18,.30)
    for x in(-1.25,1.25):
        cyl((x,1.3,3.3),.012,1.4,BK(),ol=0);lathe([(.03,.22),(.07,.20),(.24,.02),(.25,0)],mat('lampk',(.10,.42,.40),.3,spec=.6),loc=(x,1.3,2.42),ol=.01);sph((x,1.3,2.42),.075,mat('bulb',(1,.84,.52),em=7),ol=0,seg=20)
    area((-2.3,-2.6,3.0),(0,0,1.0),150,1.8,(1,.86,.68));area((2.4,1.7,2.8),(0,.2,1.2),85,1.0,(1,.66,.36));area((2.6,-2.4,1.6),(0,0,1.0),35,2,(.60,.84,1))
def table(z=.80,y=-.15,w=2.6,d=1.25):
    box((0,y,z-.04),(w,d,.08),mat('woodt',(.60,.36,.19),.38,noise=2.5),ol=.012);cl=mat('cloth',(.86,.20,.14),.8);wt=mat('clothw',(.96,.92,.84),.8);n=13;s=w/n
    for i in range(n):
        for j in range(5): box((-w/2+(i+.5)*s,y-d/2+.02+(j+.5)*s,z+.002),(s,s,.006),cl if (i+j)%2 else wt,ol=0,bev=0)
    counter(y-d/2+.04,z-.08,w)
def counter(y,z,w=2.6):   # panelled front so nothing floats
    g=mat('ctr',(.12,.40,.38),.45,noise=3);wd=mat('woodt',(.60,.36,.19),.38,noise=2.5);box((0,y+.10,z/2),(w-.06,.12,z),g,ol=.01,bev=0);n=4;s=(w-.06)/n
    for i in range(n): x=-(w-.06)/2+(i+.5)*s;box((x,y+.03,z/2),(s-.12,.03,z-.20),mat('ctr2',(.16,.50,.47),.45,noise=3),ol=.006,bev=.012);sph((x,y-.0,z-.17),.022,mat('gold',(1,.76,.14),.22,spec=.9),ol=.003,seg=14)
    box((0,y+.03,.05),(w,.06,.10),wd,ol=.006)
def obox(z=.81,y=-.15,w=.98):   # open pizza box, lid hangs over the front
    c=CB();box((0,y,z+.008),(w,w,.016),c,ol=.006,bev=0)
    for a,b,s,t in((0,w/2,w,.018),(-w/2,0,.018,w),(w/2,0,.018,w),(0,-w/2,w,.018)): box((a,y+b,z+.045),(s,t,.09),c,ol=.006,bev=0)
    return c
def finish(wet=False): look.upgrade(wet=wet); look._bump(CB(),40,.25,.006) if 'cardb' in sh.MAT else None
def cv(l,t,z,dof=None,f=3): cam(l,t,z,dof=dof,f=f);C.scene.camera.data.sensor_fit='HORIZONTAL'
# ---------- PIZZA
def PA():
    kitchen();table();obox();pizza((0,-.15,.826),.42);s=saver((0,-.15,.866),1.0);r=Raccoon((0,.72,.18),0);cv((.05,-3.0,1.85),(0,.12,1.10),70,(0,.3,1.3),3.5);finish()
    def f(t):
        u=back(R(t,.35,.75));r.hand(0,(-.36,-.50+.0*u,.40),rot=(-.5,.2,0));r.hand(1,(.40-.16*u,-.30-.27*u,.34+.10*u),rot=(1.9*u,0,-.35*u),point=u>.5)
        r.pose(look=(.0,-.95),lid=lid(t,.0,.0,2.3),brow=((.06+.02*u,.14),(.06+.02*u,-.14)),smile=-.2,op=.8 if .5<t<1.1 or 1.7<t<2.0 else 0,head=(.16,.04*math.sin(t*2.4),.05*math.sin(t*1.7)))
    return f,(0,3.4)
def PB():
    kitchen();table();obox();pizza((0,-.15,.826),.42);s=saver((0,-.15,.866),1.0);cv((.30,-1.20,1.22),(0,-.15,.925),52,(0,-.17,.94),2.2);finish()
    def f(t): s.scale=(1,1,1+.10*math.exp(-3*t)*math.sin(t*16));
    return f,(0,1.2)
def cross(sv=False):
    kitchen(seed=4);box((0,-.1,.70),(2.6,1.3,.12),mat('woodt',(.60,.36,.19),.38,noise=2.5),ol=.012);counter(-.72,.64);area((0,-1.5,.95),(0,0,.90),9,.5,(1,.85,.62))
    c=CB();W=1.72;box((0,-.05,.775),(W,1.1,.03),c,ol=.008,bev=0)
    for sx in(-1,1): box((sx*W/2,-.05,.93),(.03,1.1,.34),c,ol=.008,bev=0)
    box((0,.49,.93),(W,.03,.34),c,ol=0,bev=0);p=pizza((0,-.05,.80),.74);n=28;v=[];F=[]
    for i in range(n+1):
        x=-W/2+W*i/n
        for y in(-.62,.52):
            for z in(0,.035): v.append((x,y,z))
    for i in range(n): a=4*i;b=a+4;F+=[(a,b,b+1,a+1),(a+2,a+3,b+3,b+2),(a+1,b+1,b+3,a+3),(a,a+2,b+2,b)]
    lid_=mesh('lid',v,F);lid_.location=(0,0,1.10);fin(lid_,c,None,.008,False);base=[tuple(q) for q in v]
    def sag(s):
        for q,b in zip(lid_.data.vertices,base): q.co.z=b[2]-s*(1-(b[0]/(W/2))**2)**2
        lid_.data.update()
    return lid_,sag,p
def PC():
    L,sag,p=cross();r=Raccoon((.0,.95,.42),0);ch=mat('cheese');ST_=[cyl((x,-.35+.1*k,0),.020,1,ch,ol=.004,seg=12) for k,x in enumerate((-.16,-.05,.07,.18))];bl=sph((0,-.3,0),(.26,.22,.035),ch,ol=.004);cv((0,-4.1,1.42),(0,0,1.30),75,(0,-.3,1.0),4);finish()
    a=ls('pizza','c')-ls('pizza','b');st=tw('pizza','c','steals')-ls('pizza','b')
    def f(t):
        s=.03*SM(R(t,1.6,a))+.225*SM(R(t,a,a+.55));u=E3(R(t,st,st+.45));sag(s*(1-.35*u));L.location.z=1.10+.40*u;zt=1.10+.40*u-s*(1-.35*u);bl.hide_render=u<=0;bl.location.z=zt-.02
        for o in ST_: o.hide_render=u<=0.02;h=max(zt-.85,.02);o.scale=(max(.35,1-.6*u),max(.35,1-.6*u),h);o.location.z=.85+h/2
        r.hand(0,(-.42,-.36,.30),rot=(-.4,.2,0));r.hand(1,(.42,-.36,.30),rot=(-.4,-.2,0));sad=t>a+.3
        r.pose(look=(0,-1),lid=lid(t,.05,.05,.9,2.9),brow=((.03,.04),(.03,-.04)) if not sad else ((.05,.30),(.05,-.30)),smile=.8 if not sad else -1,op=.9 if st<t<st+.8 else 0,head=(.12,.03*math.sin(t*2),0))
    return f,(0,st+.9)
def PF():
    L,sag,p=cross();s=saver((0,-.34,.845),2.05,shades=True);g=SV['g'];r=Raccoon((.0,.95,.42),0);cv((0,-3.8,1.12),(0,0,1.22),76,(0,-.35,1.0),4);finish()
    gz=g.location.z
    def f(t):
        u=E3(R(t,.10,.50));k=.05*math.exp(-6*max(t-.5,0))*math.sin(max(t-.5,0)*26);L.location.z=1.75-.63*u+k*.4;sag(.0);w=back(R(t,.85,1.1));g.location.z=gz+.25*(1-w);g.hide_render=False
        for o in g.children: o.hide_render=w<=.02
        r.hand(0,(-.42,-.36,.30),rot=(-.4,.2,0));r.hand(1,(.42,-.36,.30),rot=(-.4,-.2,0));r.pose(look=(0,-1),lid=(.0,.0) if t<1.1 else (.35,.35),brow=((.08,.1),(.08,-.1)),smile=1 if t>.6 else 0,head=(.12,0,.06*math.sin(t*4)))
    return f,(0,2.2)
def PE():
    kitchen((.30,.48,.46),seed=7);table();r=Raccoon((0,.62,.10),0,coat='purple');h=mat('hair',(.24,.12,.07),.55,noise=20);rr=random.Random(3)
    for k in range(46):
        a=rr.uniform(-1.25,1.25);sph((.40*math.sin(a),rr.uniform(-.16,.16),.36+.38*math.cos(a)+rr.uniform(-.01,.05)),rr.uniform(.07,.10),h,r.head,ol=.006,seg=16)
    sph((0,.10,.86),(.17,.15,.14),h,r.head,ol=.01,seg=24)
    for k in range(13): a=-1.2+k*.2;sph((.25*math.sin(a),-.27*math.cos(a)+.02,.615-.03*math.cos(a)),.024,mat('pearl',(.98,.95,.90),.15,spec=.9),r.body,ol=.003,seg=12)
    glasses(r);obox(w=.90);pizza((0,-.15,.826),.39,seed=5);s=saver((0,0,0),1.5,None);cv((-.05,-3.1,1.72),(0,.2,1.20),62,(0,.3,1.35),3.2);finish()
    def f(t):
        u=back(R(t,.5,.95));r.hand(1,(.56,-.26,.36+.30*u),rot=(-.3,.45,0));r.hand(0,(-.36,-.36,.40),rot=(-.5,.2,0));C.view_layer.update();m=r.arm[1]['h'].matrix_world.translation;s.location=(m.x,m.y-.05,m.z+.10);s.rotation_euler=(.35,.1,t*.9)
        r.pose(look=(.75*u,.45*u-.2),lid=lid(t,.08,.08,1.9,3.8),brow=((.05,.08),(.05,-.08)),smile=1,op=.8 if 2.2<t<2.35 or 2.6<t<2.8 else 0,head=(.02,.05*math.sin(t*2),.12*u+.03*math.sin(t*1.5)))
    return f,(0,4.6)
def PG():
    kitchen();r=Raccoon((0,.2,.0),0);cv((.0,-2.15,1.42),(0,0,1.32),50,(0,-.25,1.35),2.4);finish();n=tw('pizza','f','nope')-ls('pizza','f')
    def f(t):
        idle(r,0);u=back(R(t,n-.15,n+.05));r.hand(1,(.34,-.42,.30+.42*u),rot=(-.2,.0,.5*math.sin((t-n)*13) if t>n else 0),point=True);sm=t>n;r.pose(look=(0,0),lid=(.10,.10) if not sm else (.42,.36),brow=((.07,.12),(.07,-.12)) if not sm else ((-.01,-.16),(.06,-.20)),smile=.3 if not sm else 1.2,head=(.05,0,.16*math.sin((t-n)*13)*math.exp(-1.6*(t-n)) if sm else 0))
    return f,(0,1.9)
def PH():
    street(night=True);r=Raccoon((-.12,-.35,0),.05,coat='navy');fedora(r,(.30,.22,.17));m=mat('mous',(.10,.07,.06),.5)
    for sx in(-1,1): tube([(.01*sx,-.505,.20),(.09*sx,-.515,.185),(.17*sx,-.485,.20),(.22*sx,-.45,.245)],.026,m,r.head)
    s=saver((0,0,0),1.7)
    # corner pizzeria with awning + neon
    box((0,1.55,1.6),(3.6,.2,3.4),mat('br8',(.60,.36,.28),.85,brick=3.0),ol=.012,bev=0);box((.0,1.42,1.15),(2.5,.06,1.5),mat('shop',(1,.80,.45),.2,em=.6),ol=.012,bev=0)
    for k in range(9): box((-1.32+k*.33,1.20,2.02),(.33,.62,.05),mat('awA',(.85,.18,.13),.6) if k%2 else mat('awB',(.96,.92,.85),.6),ol=.008,rot=(.42,0,0),bev=0)
    c=D.curves.new('tx','FONT');c.body='PIZZERIA';c.font=D.fonts.load('/home/claude/odd/full/fr700.ttf');c.size=.42;c.align_x='CENTER';c.extrude=.02;c.bevel_depth=.012;o=D.objects.new('tx',c);C.scene.collection.objects.link(o);o.location=(0,1.38,2.50);o.rotation_euler=(math.pi/2,0,0);c.materials.append(mat('neon',(1,.22,.10),em=5));area((0,.9,2.6),(0,0,1.6),26,1.2,(1,.25,.12))
    area((0,.9,1.6),(0,-.6,.8),70,1.8,(1,.66,.30));area((-2.2,-2.9,2.6),(0,-.3,1.1),110,1.5,(1,.84,.66));area((2.4,.6,3.0),(0,-.3,1.2),90,1,(.45,.72,1));cv((.0,-4.2,1.25),(-.02,0,1.32),62,(-.1,-.5,1.3),2.4);look.upgrade(wet=True)
    def f(t):
        u=back(R(t,1.5,1.9));r.hand(1,(.56,-.26,.30+.30*u),rot=(-.3,.45,0));idle(r,0);C.view_layer.update();q=r.arm[1]['h'].matrix_world.translation;s.location=(q.x,q.y-.05,q.z+.10);s.rotation_euler=(.35,.1,t*.9)
        r.pose(look=(.7*u,.35*u),lid=lid(t,.12,.12,1.2,3.3),brow=((.05,.10),(.05,-.10)),smile=1,head=(.02,.04*math.sin(t*2),.10*u))
    return f,(0,4.1)
def PI():
    world((.12,.40,.40),(.05,.24,.25),.9);plane((0,4,2),(20,14),mat('bgt',(.07,.40,.38),.9));plane((0,0,0),(20,14),mat('bgf',(.06,.34,.33),.7),rot=(0,0,0));area((-2.4,-3,3.4),(0,0,.8),190,1.8,(1,.90,.76));area((2.6,-1,3),(0,0,1),90,1.5,(.6,.88,1));area((0,2.6,2.6),(0,0,1.2),70,1,(1,.7,.4))
    r=Raccoon((0,.15,.12),0);src=saver((0,0,-9),1.35);rr=random.Random(8);ob=[o for o in src.children]
    def inst(loc,rot,s=1.35):
        e=empty(loc);e.rotation_euler=rot;e.scale=(s,)*3
        for o in ob: c=o.copy();C.scene.collection.objects.link(c);c.parent=e;c.location=o.location
        return e
    for k in range(230):
        a=rr.uniform(0,6.28);d=rr.uniform(.30,1.9);z=max(0,.78-.42*d)*rr.random()**.6;inst((d*math.cos(a),.1+.75*d*math.sin(a),z),[rr.uniform(-.9,.9)*(1 if z>.02 else .2) for _ in range(2)]+[rr.uniform(0,6)])
    top=inst((0,.13,1.88),(.05,.08,0));fall=[(inst((rr.uniform(-1.1,1.1),rr.uniform(-.7,.3),9),(0,0,0),1.2),rr.uniform(0,1.6),rr.uniform(-6,6)) for _ in range(14)];cv((0,-4.4,1.5),(0,0,1.12),62,(0,-.3,1.1),4);finish()
    def f(t):
        for e,t0,w in fall: z=3.2-1.2*(t-t0+.35)-2.2*max(t-t0+.35,0)**2;e.location.z=z if t>=t0-.35 and z>.35 else 9;e.rotation_euler=(w*t*.5,w*t*.3,w*t)
        r.hand(0,(-.42,-.30,.50),rot=(-.3,-.5,0));r.hand(1,(.42,-.30,.50),rot=(-.3,.5,0));r.pose(look=(0,.8 if t<1.2 else 0),lid=lid(t,.1,.1,1.5),brow=((.06,.22),(.06,-.22)),smile=-.6,head=(-.03,.05*math.sin(t*5),0));top.location.x=.03*math.sin(t*5)
    return f,(0,2.3)
def PZ():
    kitchen(seed=9);table(y=-.35,d=1.0);obox(y=-.35,w=.9);pizza((0,-.35,.826),.39,seed=6);s=saver((0,-.35,.866),1.0);r=Raccoon((0,.55,.14),0);e=empty((0,0,0));cr=mat('crust');ch=mat('cheese');pp=mat('pepp')
    v=[(0,0,0),(-.17,.46,0),(.17,.46,0),(0,0,.025),(-.17,.46,.025),(.17,.46,.025)];o=mesh('sl',v,[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)]);fin(o,ch,e,.006,False);cyl((0,.47,.015),.045,.38,cr,e,rot=(0,math.pi/2,0),ol=.006,bev=.02)
    for q in((-.03,.33),(.05,.22),(.0,.11)): cyl((*q,.03),.038,.012,pp,e,ol=.003,seg=20)
    cv((.0,-3.0,1.75),(0,.15,1.20),60,(0,.2,1.4),3);finish();P=2.4
    def f(t):
        q=t%P;c=.5-.5*math.cos(2*math.pi*q/P);r.hand(1,(.46,-.34,.36+.05*c),rot=(-.4,.1,0));r.hand(0,(-.38,-.36,.42+.03*c),rot=(-.5,.2,0));C.view_layer.update();m=r.arm[1]['h'].matrix_world.translation;e.location=(m.x-.10,m.y-.10,m.z+.50);e.rotation_euler=(-1.35,.22,math.pi+.15*c)
        r.pose(look=(0,0),lid=(1,1) if 1.5<q<1.62 else (.12,.12),brow=((.04+.03*c,.06),(.04+.03*c,-.06)),smile=1.1,head=(.02+.03*c,.05*math.sin(2*math.pi*q/P),.05*math.sin(2*math.pi*q/P)))
    return f,(0,P)
# ---------- SIDEWALK
def crack(pts,w,axis,m=None,seed=1,n=6,tier=None):   # list of ribbon segments along a polyline; axis 'z' (on ground) or 'y' (front face)
    r=random.Random(seed);P=[]
    for a,b in zip(pts,pts[1:]):
        for k in range(n): u=k/n;P.append([a[i]+(b[i]-a[i])*u for i in range(3)])
    P.append(list(pts[-1]));m=m or mat('crk',(.03,.03,.035),.9);S=[];side=0 if axis=='y' or abs(pts[0][0]-pts[-1][0])<abs(pts[0][1]-pts[-1][1]) else 1
    for i,p in enumerate(P):
        if 0<i<len(P)-1: p[side]+=r.uniform(-1,1)*w*1.7
    for i in range(len(P)-1):
        a,b=P[i],P[i+1];wa=w*(.75+.4*r.random())*(1 if i else .3);wb=w*(.75+.4*r.random())*(1 if i<len(P)-2 else .15);v=[]
        for p,q in((a,wa),(b,wb)):
            for s in(-1,1): x=list(p);x[side]+=s*q/2;v.append(tuple(x))
        o=mesh('c',v,[(0,1,3,2)]);fin(o,m,None,0,False);S.append(o)
    def grow(u):
        for i,o in enumerate(S): o.hide_render=i>=u*len(S)
    return grow
def dayset(): street();hydrant(2.3,1.0);area((-2.4,-3.4,2.8),(0,0,1),60,1.6,(1,.92,.80))
def WA():
    dayset();g=crack([(0,-2.6,.017),(0,-1.4,.017),(0,-.15,.017)],.034,'z',seed=4,n=16);r=Raccoon((.62,-.35,0),-.25);cv((.18,-4.7,1.55),(.30,-.5,.92),74,(.5,-.6,1.2),5);finish()
    def f(t):
        u=back(R(t,.4,.7));g(max(.35,R(t,0,1.0)));r.hand(0,(-.40-.02*u,-.12-.26*u,.16+.10*u),rot=(2.3*u,0,.5),point=u>.4);r.hand(1,(.34,-.38,.62),rot=(-.6,.5,0));r.pose(look=(-.8,-1),lid=lid(t,0,0,2.2),brow=((.09,.15),(.09,-.15)),smile=-.3,op=1 if .1<t<1.2 or 1.6<t<1.9 else 0,head=(.16,.03*math.sin(t*3),-.12))
    return f,(0,2.8)
def WB():
    dayset();g=crack([(0,-3.0,.017),(0,-1.4,.017),(0,.6,.017)],.030,'z',seed=9,n=18);r=Raccoon((-.36,-.65,0),0);cv((.10,-3.5,.80),(.04,-.6,.66),50,(0,-1.0,.2),4);finish()
    def f(t):
        g(SM(R(t,.9,2.4)));u=SM(R(t,1.6,2.1));r.root.location=(-.36+.76*u,-.65,.16*math.sin(math.pi*u));idle(r);r.pose(look=(.3,-1),head=(.2,0,0),lid=(0,0))
    return f,(0,2.6)
def dio(split=.32,groove=False):
    world((.10,.44,.46),(.96,.80,.52),.95);plane((0,5,3),(24,16),mat('bgt2',(.12,.50,.48),.95));plane((0,0,-.02),(24,16),mat('bgf2',(.10,.44,.43),.8),rot=(0,0,0));area((-2.6,-3.4,3.8),(0,0,1),230,2,(1,.90,.74));area((2.8,-1.5,2.4),(0,0,1),80,1.6,(.62,.88,1));area((0,2.8,3.2),(0,0,1.4),90,1.2,(1,.72,.42))
    so=mat('soil',(.40,.25,.15),.95,noise=7);look._bump(so,16,.9,.04);box((0,0,.32),(2.5,1.3,.64),so,ol=.014,bev=.03);r=random.Random(5)
    for _ in range(70): sph((r.uniform(-1.2,1.2),-.65,r.uniform(.06,.56)),(r.uniform(.02,.06),.02,r.uniform(.015,.04)),mat(f'peb{r.randrange(3)}',[(.62,.56,.48),(.30,.22,.17),(.50,.40,.32)][r.randrange(3)],.8),ol=0,seg=12)
    co=mat('concr',(.80,.78,.73),.85,noise=5);look._bump(co,30,.35,.015);H=.46;z=.64+H/2;a=box(((-1.25+split)/2,0,z),(split+1.25,1.3,H),co,ol=.012,bev=.008);b=box(((split+1.25)/2,0,z),(1.25-split,1.3,H),co,ol=.012,bev=.008)
    for _ in range(46): sph((r.uniform(-1.18,1.18),-.652,r.uniform(.69,1.05)),(r.uniform(.012,.035),.006,r.uniform(.01,.025)),mat('agg',(.60,.58,.54),.8),ol=0,seg=10)
    return a,b
def arrow(x,z,d,m=None):
    m=m or mat('arr',(1,.46,.08),.35,em=.5);e=empty((x,-.80,z));box((-.10*d,0,0),(.22,.05,.09),m,e,ol=.008,bev=.01);cyl((.08*d,0,0),.12,.17,m,e,r2=.002,rot=(0,d*math.pi/2,0),ol=.008,seg=4);return e
def WC():
    a,b=dio(.32);g1=crack([(.32,-.668,1.10),(.40,-.668,.95),(.26,-.668,.80),(.34,-.668,.64)],.05,'y',seed=3,n=4);g2_=crack([(.32,-.66,1.107),(.42,0,1.107),(.30,.66,1.107)],.05,'z',seed=6,n=5);r=Raccoon((-.35,.10,1.10),.12);A=[arrow(-.95,.87,1),arrow(.95,.87,-1)];B=[arrow(-.6,.38,-1,mat('arr2',(.30,.72,.72),.4,em=.4)),arrow(.6,.38,1,mat('arr2'))];cv((.05,-5.2,2.05),(0,0,1.42),74,(0,-.4,1.6),6);finish()
    sn=tw('walk','c','snap')-ls('walk','b');gr=tw('walk','b','ground')-ls('walk','b');ax,bx=a.location.x,b.location.x
    def f(t):
        k=1 if t>=sn else 0;j=0 if k else .012*math.sin(t*55)*SM(R(t,ls('walk','c')-ls('walk','b'),sn));a.location.x=ax+j-.03*k;b.location.x=bx-j+.03*k;g1(k and R(t,sn-.05,sn+.12));g2_(k and R(t,sn-.05,sn+.12))
        for q,s in((A[0],1),(A[1],-1)): v=SM(R(t,.5,.8));q.scale=(v+.001,)*3;q.location.x=-s*(.95-.10*(.5+.5*math.sin(t*6)))
        for q,s in((B[0],-1),(B[1],1)): v=SM(R(t,gr-.1,gr+.2));q.scale=(v+.001,)*3
        J=.22*math.sin(math.pi*R(t,sn,sn+.38));r.root.location.z=1.10+J;up=t>sn-.02;tn=SM(R(t,3.6,sn))
        r.hand(0,(-.40,-.20,.20+.45*up),rot=(0,2.6*(1-up),0));r.hand(1,(.40,-.20,.20+.45*up),rot=(0,-2.6*(1-up),0));r.pose(look=(.5*(t>1),-.95),lid=(0,0) if tn>.3 else lid(t,.2,.2,1.1,2.6),brow=((.03+.07*tn,.2*tn),(.03+.07*tn,-.2*tn)),smile=.6-1.3*tn,op=1.1 if up else 0,head=(.14,.02*math.sin(t*50)*tn,.0))
    return f,(0,sn+.6)
def hardhat(r):
    e=empty((0,0,.52),r.head);lathe([(0,.36),(.20,.33),(.34,.20),(.40,.04),(.52,.0),(.52,-.03),(.38,-.02)],mat('yel',(1,.76,.08),.35,spec=.5),e,ol=.012);box((0,0,.33),(.10,.62,.05),mat('yel'),e,ol=.008,bev=.02);r.earL.scale=(.01,)*3;r.earR.scale=(.01,)*3
def WE():
    dayset();w=mat('wetc',(.56,.56,.54),.18,spec=.7,noise=4);look._bump(w,9,.25,.02);box((0,-1.55,.025),(2.45,2.2,.05),w,ol=.01,bev=.02);wd=mat('woodt',(.60,.36,.19),.6,noise=2.5)
    for x in(-1.28,1.28): box((x,-1.55,.06),(.10,2.4,.14),wd,ol=.01)
    r=Raccoon((.10,.02,.0),0);hardhat(r);L=box((.10,-2.6,.055),(.05,1,.012),mat('crk',(.10,.10,.10),.9),ol=0,bev=0);T_=empty((.10,-1,.05));box((0,0,.04),(.30,.16,.05),ST(),T_,ol=.008,bev=.02);tube([(0,0,.06),(0,.35,.42),(0,.72,.80)],.022,wd,T_);cv((.55,-4.6,1.75),(.08,-.75,.86),62,(.1,-.4,1.1),4.5);finish()
    def f(t):
        u=SM(R(t,.25,2.7));y=-2.35+1.25*u;T_.location.y=y;h=max(y+2.55,.02);L.scale.y=h;L.location.y=-2.62+h/2;C.view_layer.update();q=r.body.matrix_world.inverted()@V((.10,y+.62,.80));r.hand(0,(-.12,max(q.y,-.62),.30),rot=(-1,.3,0));r.hand(1,(.14,max(q.y+.06,-.60),.36),rot=(-1,-.3,0));r.pose(look=(0,-1),lid=lid(t,.22,.22,1.4),brow=((-.02,-.12),(-.02,.12)),smile=.5,head=(.22,0,.03*math.sin(t*3)))
    return f,(0,3.0)
def WF():
    a,b=dio(0.0);k_=mat('crk',(.03,.03,.035),.9);G=box((0,-.655,1.04),(.045,.02,.125),k_,ol=0,bev=0);G2=box((0,0,1.101),(.045,1.3,.006),k_,ol=0,bev=0);g=crack([(0,-.668,.98),(.05,-.668,.86),(-.04,-.668,.76),(.02,-.668,.64)],.034,'y',seed=12,n=4);B_=empty((0,-.35,1.6));cyl((0,0,0),.30,.035,ST(),B_,rot=(0,math.pi/2,0),ol=.01);cyl((0,0,0),.09,.07,mat('hyd',(.90,.22,.12),.35),B_,rot=(0,math.pi/2,0),ol=.006);hs=empty((0,0,0));rd=mat('hyd');box((0,.0,.24),(.20,.50,.22),rd,hs,ol=.01,bev=.05);box((.0,.30,.42),(.14,.34,.18),mat('sbox',(.10,.12,.13),.45),hs,ol=.01,bev=.04);tube([(0,.0,.34),(0,.10,.52),(0,.34,.58),(0,.46,.50)],.026,BK(),hs);r=Raccoon((.66,.15,1.10),-.18);cv((.05,-5.2,2.05),(0,0,1.42),74,(0,-.4,1.6),6);finish()
    hd=tw('walk','f','crack')-ls('walk','e')
    def f(t):
        d=SM(R(t,.15,.85));up=SM(R(t,1.5,2.0));B_.location.z=1.95-.62*d+1.6*up;B_.rotation_euler=(t*22,0,0);hs.location=B_.location;c=SM(R(t,.55,.95));G.scale.z=max(c,.01);G.location.z=1.10-.0625*c;G2.hide_render=c<.05;g(R(t,hd-.1,hd+1.0));w=.012*SM(R(t,hd,hd+.8));a.location.x=-.625-w;b.location.x=.625+w
        ok=t>hd+.6;r.hand(0,(-.40,-.20,.20),rot=(0,2.6,0));r.hand(1,(.40,-.28,.22+.42*ok),rot=(-.3,-2.6*(1-ok),0));r.pose(look=(-.8,-.9),lid=lid(t,.1,.1,1.2,3.4) if not ok else (.3,.3),brow=((.05,.08),(.05,-.08)),smile=.4+.8*ok,head=(.14,0,-.14))
    return f,(0,hd+1.6)
def WZ():
    dayset();g=crack([(-1.3,-3.0,.017),(-1.3,.6,.017)],.045,'z',seed=9,n=16);g3=crack([(1.3,-2.6,.017),(1.3,.6,.017)],.04,'z',seed=2,n=16);r=Raccoon((0,-.55,0),0);cv((.0,-4.5,1.35),(0,-.4,.98),62,(0,-.8,1.2),4.5);finish();P=2.4
    def f(t):
        q=t%P;h=abs(math.sin(math.pi*q/(P/2)));r.root.location=(.10*math.sin(2*math.pi*q/P),-.55,.13*h);r.legs[0].rotation_euler=(-.9*(q<P/2)*h,0,0);r.legs[1].rotation_euler=(-.9*(q>=P/2)*h,0,0)
        r.hand(0,(-.48,-.10,.44+.10*h),rot=(0,-.9,0));r.hand(1,(.48,-.10,.44+.10*h),rot=(0,.9,0));r.pose(look=(0,0) if h<.8 else (0,-.7),lid=(1,1) if 1.18<q<1.28 else (.08,.08),brow=((.05,.08),(.05,-.08)),smile=1.1,head=(.02,.09*math.sin(2*math.pi*q/P),0),squash=1-.05*math.exp(-((q%(P/2))/.12)**2))
    return f,(0,P)
S=dict(PA=PA,PB=PB,PC=PC,PF=PF,PE=PE,PG=PG,PH=PH,PI=PI,PZ=PZ,WA=WA,WB=WB,WC=WC,WE=WE,WF=WF,WZ=WZ)
def vs(n):
    s=reset();s=C.scene;s.render.resolution_x,s.render.resolution_y=720,1280;s.render.image_settings.file_format='PNG';f,act=S[n]();return s,f,act
if __name__=='__main__' and sys.argv[1]=='still':
    for x in sys.argv[2:]:
        n,t=x.split(':')
        try: s,f,act=vs(n);f(float(t));s.render.resolution_percentage=50;t0=time.time();rend(s,f'/home/claude/odd/d26/st_{n}_{t}.png',None,8);print('OK',n,round(time.time()-t0,1),flush=True)
        except Exception as e:
            import traceback;print('BAD',n,traceback.format_exc()[-500:],flush=True)

if __name__=='__main__' and sys.argv[1]=='go':
    from PIL import Image,ImageChops,ImageFilter
    O='/home/claude/odd/d26/rn/';W_,H_=720,1280;FP=dict(PF=12,WC=12)
    for n in sys.argv[2:]:
        if os.path.exists(O+n+'.json'): continue
        s,f,act=vs(n);fps=FP.get(n,10);i1=int(round(act[1]*fps));t0=time.time();s.cycles.denoising_quality='HIGH';f(0);rend(s,O+n+'_plate.png',None,14)
        def tiny():
            s.render.use_border=False;s.cycles.use_denoising=False;s.cycles.samples=1;s.render.resolution_percentage=25;p=O+f'tiny{os.getpid()}.png';s.render.filepath=p;bpy.ops.render.render(write_still=True);s.cycles.use_denoising=True;s.render.resolution_percentage=100;return Image.open(p).convert('RGB').copy()
        base=tiny();bx={};ar=0
        for i in range(1,i1+1):
            f(i/fps);bb=ImageChops.difference(tiny(),base).convert('L').filter(ImageFilter.MedianFilter(3)).point(lambda v:255 if v>14 else 0).getbbox()
            if bb is None: bx[i]=None;continue
            x0=max(0,(bb[0]-5)*4);y0=max(0,(bb[1]-5)*4);x1=min(W_,(bb[2]+5)*4);y1=min(H_,(bb[3]+5)*4);bx[i]=[x0,y0,x1,y1];ar+=(x1-x0)*(y1-y0)/W_/H_
            s.cycles.denoising_quality='BALANCED';rend(s,O+f'{n}_{i:03d}.png',(x0/W_,y0/H_,x1/W_,y1/H_),5)
        json.dump(dict(fps=fps,i0=0,i1=i1,N=i1+1,box=bx),open(O+n+'.json','w'));print('SHOT',n,i1,round(ar/max(1,i1),2),round(time.time()-t0,1),flush=True)
    print('ALLDONE',flush=True)
