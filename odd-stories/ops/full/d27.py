import sys,json,random,math,os,time
import d26,sh
from d26 import *
AL27=json.load(open('/home/claude/odd/d27/al.json')) if os.path.exists('/home/claude/odd/d27/al.json') else {}
def LS(k,l): return AL27[k]['L'][l][0][1]+.08
def TWx(k,l,w,n=0): return [x for x in AL27[k]['L'][l] if x[0].lower().strip('"').startswith(w)][n][1]+.08
def rel(k,a,l,w=None,n=0,d=1.0):   # time of a word relative to the start line a
    try: return (TWx(k,l,w,n) if w else LS(k,l))-LS(k,a)
    except Exception: return d
BL=lambda:mat('blueh',(.05,.28,.95),.10,spec=.9,em=.10);GRh=lambda:mat('greenh',(.10,.72,.42),.10,spec=.9,em=.08);HN=lambda:mat('goldh',(1,.62,.08),.12,spec=.9,em=.06)
WD=lambda:mat('woodt',(.60,.36,.19),.38,noise=2.5)
CAND=[(.90,.12,.10),(.10,.36,.92),(.12,.66,.26),(1,.78,.10),(.98,.46,.08),(.44,.25,.14)]
def bee(loc,s=1,par=None,rz=0):
    e=empty(loc,par);e.scale=(s,)*3;e.rotation_euler=(0,0,rz);y=mat('beey',(1,.72,.08),.5);k=mat('beek',(.08,.06,.05),.5);w=mat('beew',(.86,.95,1),.1,spec=.8)
    if 'beewA' not in lib_.MAT: w.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.55;lib_.MAT['beewA']=w
    for i,(x,r,m) in enumerate(((-.075,.050,k),(-.035,.066,y),(.005,.072,k),(.045,.066,y))): sph((x,0,0),(.034,r,r),m,e,ol=.003,seg=18)
    sph((.095,0,.005),(.045,.050,.050),k,e,ol=.003,seg=18)
    for sy in(-1,1): sph((.115,.030*sy,.022),(.014,.012,.018),mat('eyew',(1,.98,.93),.15),e,ol=0,seg=10);tube([(.12,.015*sy,.05),(.15,.03*sy,.09)],.004,k,e)
    W=[]
    for sy in(-1,1): q=empty((.01,.02*sy,.065),e);o=sph((-.02,.06*sy,.02),(.045,.075,.006),w,q,ol=0,seg=14);W.append((q,sy))
    return e,W
def flap(B,t):
    for i,(e,W) in enumerate(B):
        for q,sy in W: q.rotation_euler=(sy*(.5+.5*math.sin(t*61+i)),0,0)
import lib as lib_
def meadow(seed=2,hills=True):
    world((.36,.68,.90),(1,.93,.78),1.0);sun((.80,.22,.7),4.0);gr=mat('grass',(.36,.62,.22),.9,noise=6);plane((0,8,0),(70,60),gr,rot=(0,0,0));r=random.Random(seed)
    if hills:
        for x,y,s in((-9,26,(11,5,4.2)),(6,29,(14,6,5.4)),(17,25,(9,5,3.4))): sph((x,y,-.6),s,mat('hill%d'%int(x),[(.42,.66,.30),(.34,.58,.32),(.46,.68,.28)][int(x)%3],.95,noise=.8),ol=.03,seg=40)
        for x in(-6.2,-4.6,5.2,7.6):
            y=12+r.uniform(-1,2);cyl((x,y,.9),.13,1.8,mat('trunk',(.42,.27,.18),.9),ol=.012)
            for q in((0,0,2.5,1.0),(-.6,.1,2.2,.7),(.6,0,2.2,.75),(.1,-.3,3.1,.75)): sph((x+q[0],y+q[1],q[2]),q[3],mat('leaf',(.20,.52,.24),.8,noise=4),ol=.02,seg=20)
    bl=mat('blade',(.30,.56,.18),.8)
    vs=[];fs=[]
    for _ in range(1500):
        x,y=r.uniform(-4,4),r.uniform(-2.2,6);h=r.uniform(.05,.15);a=r.uniform(0,6);i=len(vs);dx,dy=.014*math.cos(a),.014*math.sin(a);vs+=[(x-dx,y-dy,0),(x+dx,y+dy,0),(x+r.uniform(-.04,.04),y+r.uniform(-.04,.04),h)];fs.append((i,i+1,i+2))
    fin(mesh('gr',vs,fs),bl,None,0,False)
    for _ in range(46):
        x,y=r.uniform(-3.4,3.4),r.uniform(-1.6,5);c=r.randrange(3);h=r.uniform(.12,.24)
        if abs(x)<.7 and y<1: continue
        cyl((x,y,h/2),.006,h,bl,ol=0,seg=6);sph((x,y,h),(.045,.045,.022),mat(f'fl{c}',[(1,.98,.92),(.96,.42,.52),(.72,.50,.92)][c],.6),ol=.003,seg=12);sph((x,y,h+.018),.018,mat('fly',(1,.78,.1),.6),ol=0,seg=10)
def hive(loc,col,boxes=2,lid=True,s=1):
    e=empty(loc);e.scale=(s,)*3;m=mat('hv'+col,dict(w=(.94,.90,.80),b=(.42,.66,.78),y=(.96,.78,.34),t=(.36,.62,.56))[col],.55,noise=3);z=.16
    for sx in(-1,1):
        for sy in(-1,1): box((.24*sx,.20*sy,.08),(.06,.06,.16),WD(),e,ol=.006,bev=0)
    box((0,0,z+.02),(.66,.58,.04),WD(),e,ol=.008,bev=.005);z+=.04
    for k in range(boxes): box((0,0,z+.17),(.60,.52,.33),m,e,ol=.010,bev=.012);box((0,-.27,z+.24),(.16,.03,.035),WD(),e,ol=.004,bev=.005);z+=.34
    box((0,-.262,.23),(.30,.01,.035),BK(),e,ol=0,bev=0)
    if lid: box((0,0,z+.03),(.68,.60,.06),mat('tin',(.72,.75,.76),.3,spec=.7),e,ol=.010,bev=.01)
    return e,z
def comb(par,w=.62,h=.36,m2=None,seed=1,full=.8):
    """hive frame with hexagon cells"""
    wd=WD();r=random.Random(seed);m=m2 or BL();mc=mat("bluec",(.03,.20,.95),.45,spec=.3,em=.35);wx=mat('wax',(.95,.76,.36),.5)
    box((0,0,h/2+.02),(w+.14,.05,.045),wd,par,ol=.006,bev=.005);box((0,0,-h/2),(w,.045,.035),wd,par,ol=.006,bev=.005)
    for sx in(-1,1): box((sx*w/2,0,0),(.035,.045,h),wd,par,ol=.006,bev=.005)
    box((0,.008,0),(w-.03,.022,h-.02),wx,par,ol=0,bev=0);R0=.0265;dx=R0*1.76;dz=R0*1.53;nz=int(h/dz);nx=int(w/dx)
    for j in range(nz):
        for i in range(nx):
            x=-w/2+.035+(i+.5*(j%2))*dx;z=-h/2+.045+j*dz
            if x>w/2-.035 or z>h/2-.02: continue
            tor((x,-.010,z),R0*.86,.0055,wx,par,ol=0,rot=(math.pi/2,0,0)) if (abs(x)<.0) else None
            f=r.random()<full;cyl((x,-.004,z),R0*.93,.030,wx,par,rot=(math.pi/2,0,0),ol=0,seg=6);cyl((x,-.0205,z),R0*.74,.006,mc if f else mat('cellk',(.36,.22,.10),.7),par,rot=(math.pi/2,0,0),ol=0,seg=6)
def jar(loc,m,s=1,par=None,lidc=(.90,.76,.30)):
    e=empty(loc,par);e.scale=(s,)*3;cyl((0,0,.13),.105,.25,m,e,ol=.006,bev=.025,seg=28);cyl((0,0,.275),.095,.05,mat('jl%d'%int(lidc[0]*99),lidc,.3,spec=.7),e,ol=.005,bev=.008,seg=28);box((0,-.103,.13),(.12,.012,.10),mat('cream2',(1,.95,.86),.6),e,ol=.003,bev=.004);return e
def straw(r):   # wide straw hat, ears hidden under it
    e=empty((0,-.01,.60),r.head);e.rotation_euler=(-.07,0,0);m=mat('straw',(.93,.77,.42),.8,noise=26);lathe([(0,.0),(.40,.0),(.62,.01),(.64,.03),(.40,.055),(.30,.09),(.275,.21),(.12,.26),(0,.255)],m,e,ol=.012);cyl((0,0,.10),.300,.055,mat('ribb',(.80,.20,.14),.6),e,r2=.29,ol=0);r.earL.scale=(.01,)*3;r.earR.scale=(.01,)*3;return e
def cv2_(l,t,z,dof=None,f=3): cv(l,t,z,dof=dof,f=f)
def swarm(n,seed,ctr,rad,s=.8):
    r=random.Random(seed);B=[];P=[]
    for i in range(n):
        p=[r.uniform(-1,1)*rad[k]+ctr[k] for k in range(3)];q=(r.uniform(.6,1.3),r.uniform(0,6),r.uniform(.05,.16));B.append(bee(p,s*r.uniform(.8,1.1),rz=r.uniform(0,6)));P.append((p,q))
    def f(t):
        for (e,W),(p,(w,ph,a)) in zip(B,P): e.location=(p[0]+a*math.sin(w*3*t+ph),p[1]+a*.7*math.cos(w*2.6*t+ph),p[2]+a*.6*math.sin(w*4.1*t+ph));e.rotation_euler=(0,0,math.atan2(-math.sin(w*2.6*t+ph),math.cos(w*3*t+ph)))
        flap(B,t)
    return f
def shock(r,t,t0=0,look=(0,-.8),op=1): k=min(1,max(0,(t-t0)*6));r.pose(look=look,lid=lid(t,0,0,2.4),brow=((.10*k,.16),(.10*k,-.16)),smile=-.3,op=op*k*(.8+.25*math.sin(t*9)),head=(.10,.03*math.sin(t*3),.04*math.sin(t*2.3)))
# ---------- HONEY
def HA():
    meadow();hive((0,-.35,-.02),'b',2,False);hive((1.5,1.3,0),'y');hive((-1.55,1.5,0),'w');r=Raccoon((0,.42,.18),0);straw(r);fr=empty((0,-.52,1.22));comb(fr,.70,.44,full=.93);sw=swarm(6,3,(0,1.1,1.9),(1.0,.2,.45),.9);area((0,-2.6,1.5),(0,0,1.3),24,1.2,(.75,.86,1));cv((.04,-3.1,1.72),(0,0,1.27),62,(0,-.3,1.4),3.5);finish()
    def f(t):
        k=E3(R(t,0,.35));z=.93+.08*k+.012*math.sin(t*22)*(t<1.4);fr.location.z=z;fr.rotation_euler=(.10,0,.03*math.sin(t*2));C.view_layer.update()
        for i,sx in((0,-1),(1,1)): q=r.body.matrix_world.inverted()@V((sx*.42,-.50,z+.22));r.hand(i,q,rot=(-.9,-.25*sx,0))
        sw(t);shock(r,t,0,(0,-1));
    return f,(0,2.7)
def HB():
    meadow(4);fr=empty((0,0,1.2));comb(fr,.62,.42,full=.92);B=[];rr=random.Random(5)
    for k in range(7):
        b=bee((rr.uniform(-.24,.24),-.055,rr.uniform(-.14,.15)),.62,fr);b[0].rotation_euler=(math.pi/2,rr.uniform(0,6),0);B.append(b)
    dr=[sph((x,-.03,-.23),(.022,.018,.03),BL(),fr,ol=.002,seg=18) for x in(-.12,.05,.17)];st=[cyl((x,-.03,-.26),.007,1,BL(),fr,ol=0,seg=10) for x in(-.12,.05,.17)];r=Raccoon((-.02,.85,.30),0);straw(r);cv((.22,-1.45,1.24),(0,0,1.17),52,(0,-.04,1.2),2.2);finish()
    def f(t):
        for i,(e,W) in enumerate(B): e.location.x+=0;e.rotation_euler=(math.pi/2,i*1.1+.25*math.sin(t*2+i),0)
        for i,(d,s) in enumerate(zip(dr,st)): L=.05+.10*((t*.45+i*.37)%1.4);d.location.z=-.21-L;s.scale.z=L;s.location.z=-.21-L/2
        flap(B,t);idle(r);r.pose(look=(.1,-.6),lid=lid(t,.0,.0,1.3),brow=((.06,-.12),(.06,.12)),smile=.2,head=(.06,0,.10*math.sin(t*1.7)))
    return f,(0,3.4)
def HC():
    meadow(6);cols='bwyt'
    for i in range(9): x=-2.3+(i%3)*2.3+(.35*(i//3));y=.9+(i//3)*1.7;hive((x,y,0),cols[i%4],2)
    r=Raccoon((-.18,-.75,0),.0);straw(r);J=[jar((.52+.27*k,-1.05-.03*k,.0),[BL(),GRh(),BL()][k],1.15) for k in range(3)];J+= [jar((.66+.27*k,-1.02,.37),[GRh(),BL()][k],1.0) for k in range(2)];sw=swarm(7,8,(0,.6,1.35),(1.5,.8,.5),.75);cv((.05,-5.0,1.75),(.05,-.2,1.02),60,(0,-.7,1.1),5);finish()
    def f(t):
        u=back(R(t,.2,.55));r.hand(1,(.52,-.24,.28),rot=(-.2,.9,0),point=True);r.hand(0,(-.36,-.30,.95),rot=(-.3,.7,0));sw(t);r.pose(look=(.8,-.7) if t%2<1.2 else (0,0),lid=lid(t,.1,.1,1.9,3.6),brow=((.05,.22),(.05,-.22)),smile=-.8,head=(.05,.02*math.sin(t*3),.10*u))
    return f,(0,4.6)
def sign3(txt_,loc,size,col=(1,.95,.84),par=None,ext=.012):
    c=D.curves.new('tx','FONT');c.body=txt_;c.font=D.fonts.load('/home/claude/odd/full/fr700.ttf');c.size=size;c.align_x='CENTER';c.align_y='CENTER';c.extrude=ext;c.bevel_depth=.004 if size>.12 else 0;o=D.objects.new('tx',c);C.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(math.pi/2,0,0);c.materials.append(mat('t'+str(col),col,.5));o.parent=par;return o
def HD():
    meadow(9);
    for x in(-1.25,1.25): cyl((x,.55,1.2),.045,2.4,WD(),ol=.008);cyl((x,-.55,1.05),.045,2.1,WD(),ol=.008)
    for k in range(10): box((-1.35+.3*k,0,2.32),(.3,1.5,.04),mat('awA',(.10,.50,.48),.6) if k%2 else mat('awB',(.98,.94,.86),.6),ol=.008,rot=(-.18,0,0),bev=0)
    box((0,-.45,.78),(2.5,.62,.07),WD(),ol=.01);counter(-.70,.74,2.5);r=Raccoon((-.05,.22,.30),0);straw(r);b=box((0,-.73,2.02),(1.35,.05,.32),mat('sgn',(.36,.20,.10),.6),ol=.01,bev=.02);sign3('HONEY',(0,-.765,2.02),.26)
    rr=random.Random(3);
    for k in range(7): jar((-1.0+.33*k,-.50+.10*(k%2),.815),[BL(),GRh()][k%2],1.05)
    fl=[sph((x,-.62,.83),(.03,.02,.012),BK(),ol=0,seg=8) for x in(-.4,.5)];tw_=empty((1.9,-.2,0));cv((.0,-4.6,1.55),(0,0,1.30),62,(0,-.3,1.3),4);finish()
    def f(t):
        r.hand(0,(-.22,-.38,.50),rot=(.6,.9,0));r.hand(1,(.40,-.32,.32),rot=(-1.2,0,0));k=SM(R(t,.6,1.1))-SM(R(t,1.6,2.0));r.pose(look=(.9*math.sin(t*2.2),0),lid=lid(t,.32,.32,1.4),brow=((.04,.36),(.04,-.36)),smile=-1.1,head=(.10,.05*math.sin(t*1.2),.14*k-.05))
    return f,(0,2.8)
def HE():
    meadow(11);r=Raccoon((-.12,.10,0),0);fedora(r,(.36,.26,.18));st=mat('blade');fl=empty((.42,-.75,0));cyl((0,0,.38),.016,.76,st,fl,ol=.004,seg=10)
    for k in range(9): a=k*.698;sph((.10*math.cos(a),-.02,.80+.10*math.sin(a)),(.062,.016,.040),mat('fl1',(.96,.42,.52),.6),fl,ol=.004,rot=(0,-a,0),seg=16)
    sph((0,-.035,.80),(.055,.03,.055),mat('fly',(1,.78,.1),.6),fl,ol=.004,seg=16);b=bee((.42,-.86,.98),1.25);g=empty((0,0,0));tor((0,0,0),.17,.020,mat('gold',(1,.76,.14),.22,spec=.9),g,rot=(math.pi/2,0,0),ol=.006);cyl((.0,0,-.27),.022,.22,WD(),g,ol=.006);gl=cyl((0,0,0),.155,.01,mat('glass0',(.82,.94,1),.02,spec=1),g,rot=(math.pi/2,0,0),ol=0);gl.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.18
    cv((.12,-3.5,1.22),(.10,0,1.0),58,(0,-.4,1.1),3.2);finish();w=rel('honey','d','d','what',0,2.2)
    def f(t):
        u=SM(R(t,w-.1,w+1.3));b[0].location=(.42+.2*math.sin(t*2)*(1-u)-1.3*u,-.86-.4*u,.98+.05*math.sin(t*9)+.75*u);b[0].rotation_euler=(0,0,math.pi*min(1,u*3)+.3);flap([b],t);r.hand(1,(.36,-.42,.62),rot=(-.3,.3,0));C.view_layer.update();q=r.arm[1]['h'].matrix_world.translation;g.location=(q.x+.02,q.y-.07,q.z+.30);r.hand(0,(-.36,-.28,.30),rot=(0,1.2,0));r.pose(look=(.8-1.6*u,-.1+.7*u),lid=(.42,.05) if u<.2 else lid(t,.1,.1,3.2),brow=((-.02,-.18),(.09,-.05)),smile=.2,head=(.08*(1-u)-.04*u,0,.22-.45*u))
    return f,(0,3.6)
def plant(open_=True):
    world((.52,.66,.74),(1,.86,.66),1.0);sun((.85,.25,.8),3.6,(1,.88,.68));plane((0,8,0),(70,60),mat('yard',(.50,.50,.46),.9,noise=2),rot=(0,0,0))
    for x,s in((-3.6,1.9),(3.9,2.2)): lathe([(0,2.9*s*.6),(1.0*s*.5,2.7*s*.6),(1.55*s*.5+.3,1.7*s*.5),(1.6*s*.5+.3,0)],mat('dome',(.40,.62,.46),.5,noise=1),loc=(x,9,0),ol=.03);tor((x,9,1.7*s*.5),1.6*s*.5+.32,.05,ST(),ol=.01)
    box((0,9.5,1.6),(3.4,2.4,3.2),mat('shed',(.72,.76,.76),.6,noise=2),ol=.02,bev=.02);box((0,8.27,1.2),(1.8,.05,2.2),BK(),ol=.01,bev=0)
    for x in(-.9,.9): cyl((x,9.4,3.6),.18,2.0,ST(),ol=.015)
    for k in range(12): cyl((-5.5+k,5.6,.55),.03,1.1,ST(),ol=.004,seg=10)
    for z in(.3,.65,1.0): box((0,5.6,z),(11.4,.02,.03),ST(),ol=.003,bev=0)
def skip(loc,w=1.9,d=1.05,h=.72):
    m=mat('skip',(.12,.42,.62),.45,noise=3);e=empty(loc)
    for y in(-d/2,d/2): box((0,y,h/2+.08),(w,.05,h),m,e,ol=.012,bev=.01)
    for x in(-w/2,w/2): box((x,0,h/2+.08),(.05,d,h),m,e,ol=.012,bev=.01)
    for k in range(5): box((-w/2+.2+k*(w-.4)/4,-d/2-.035,h/2+.08),(.05,.04,h-.08),m,e,ol=.006,bev=.005)
    for y in(-d/2,d/2): box((0,y,h+.09),(w+.08,.09,.06),m,e,ol=.008,bev=.01)
    return e
def candies(ctr,w,d,z,n=420,seed=4,s=.052,pile=.16):
    r=random.Random(seed)
    base=[]
    for c in CAND: o=sph((0,0,-9),(s,s,s*.55),mat('cd%d'%int(c[0]*99+c[2]*9),c,.16,spec=.8),ol=.0035,seg=18);base.append(o)
    for k in range(n):
        x,y=r.uniform(-w/2,w/2),r.uniform(-d/2,d/2);q=1-min(1,(x/(w/2))**2*.6+(y/(d/2))**2*.5);o=base[r.randrange(6)].copy();C.scene.collection.objects.link(o);o.location=(ctr[0]+x,ctr[1]+y,z+pile*q+r.uniform(-.03,.03));o.rotation_euler=(r.uniform(-.8,.8),r.uniform(-.8,.8),0)
    sph((ctr[0],ctr[1],z-.12),(w/2,d/2,.12+pile*.8),mat('cd43',CAND[5],.4),ol=0)
def HF():
    plant();skip((.15,1.6,0));candies((.15,1.6),1.8,.95,.72,360);b=bee((0,0,0),1.5);sw=swarm(7,5,(.15,1.5,1.45),(.8,.4,.3),.75);cv((.0,-3.2,1.75),(.05,1.2,1.22),58,(0,.6,1.3),5);finish()
    def f(t):
        u=SM(R(t,.1,3.0));b[0].location=(-1.2+1.35*u+.12*math.sin(t*3),-1.7+3.0*u,1.95-.35*u+.08*math.sin(t*6));b[0].rotation_euler=(0,0,.95+.2*math.sin(t*3));flap([b],t);sw(t)
    return f,(0,4.6)
def HG():
    plant();skip((0,.25,0),2.0,1.2);candies((0,.25),1.9,1.1,.74,520,7,.060,.22);B=[];rr=random.Random(2)
    for k in range(9): B.append(bee((rr.uniform(-.62,.62),rr.uniform(-.25,.35),1.05-.12*abs(k-4)/4),1.0,rz=rr.uniform(0,6)))
    r=Raccoon((0,1.35,.42),0);straw(r);sw=swarm(6,6,(0,.1,1.55),(.8,.3,.35),.8);cv((.05,-2.6,1.95),(0,.5,1.22),52,(0,.3,1.2),3.2);finish();p0=[b[0].location.copy() for b in B]
    def f(t):
        for i,b in enumerate(B): b[0].location.z=p0[i].z+.02*abs(math.sin(t*5+i));b[0].rotation_euler=(.25*math.sin(t*8+i),0,i*1.3+.3*math.sin(t*2+i))
        flap(B,t);sw(t);r.hand(0,(-.42,-.30,.62),rot=(-.3,-.4,0));r.hand(1,(.42,-.30,.62),rot=(-.3,.4,0));shock(r,t,.2,(.3*math.sin(t*2),-1),.9)
    return f,(0,4.4)
def HH():
    plant();skip((0,.25,0),2.0,1.2);candies((0,.25),1.9,1.1,.70,240,7,.060,.10);li=box((0,.25,3),(2.14,1.34,.09),mat('skip2',(.96,.70,.10),.4,spec=.5),ol=.014,bev=.02);sign3('CLOSED',(0,-.45,.46),.30,(1,.95,.84));B=[bee((x,.05,1.1),1.15,rz=.5*k) for k,x in enumerate((-.62,0,.6))];r=Raccoon((.0,1.45,.42),0);straw(r);cv((.0,-3.6,1.65),(0,.4,1.15),56,(0,.2,1.1),4);finish();sl=rel('honey','g','g','covered',0,.8)
    def f(t):
        u=R(t,sl-.05,sl+.22)**2;k=math.exp(-7*max(0,t-sl-.22))*math.sin(max(0,t-sl-.22)*30)*(t>sl+.22);li.location.z=2.5-1.60*u+.05*abs(k);v=SM(R(t,sl-.2,sl+.25))
        for i,b in enumerate(B): x=(-.62,0,.6)[i];b[0].location=(x*(1+.25*v),.05-.85*v,1.08+(.42,1.02,.42)[i]*v+.05*math.sin(t*7+i));b[0].rotation_euler=(0,0,math.pi/2 if v>.5 else .5*i)
        flap(B,t);r.hand(0,(-.40,-.30,.36+.5*(1-u)),rot=(-1,0,0));r.hand(1,(.40,-.30,.36+.5*(1-u)),rot=(-1,0,0));r.pose(look=(0,-1),lid=lid(t,.15,.15,1.9),brow=((-.01,-.14),(-.01,.14)),smile=.9*u,head=(.14,0,0),squash=1-.06*abs(k))
    return f,(0,2.8)
def HI():
    kitchen(seed=5);table();j=jar((-.34,-.30,.80),BL(),1.35);r=Raccoon((0,.62,.12),0);straw(r);s=empty((0,0,0));cyl((0,0,0),.012,.34,ST(),s,ol=.004,seg=12);bl=sph((0,0,.19),(.045,.030,.06),BL(),s,ol=.004,seg=20);cv((.0,-2.9,1.55),(0,.15,1.24),64,(0,.2,1.4),3);finish();q0=rel('honey','i','i','tasted',0,2.0);q1=rel('honey','i','i','isnt',0,5.0)
    def f(t):
        u=SM(R(t,q0-.8,q0-.1));m=t>q0;r.hand(0,(-.40,-.34,.34),rot=(-.6,.2,0));r.hand(1,(.40-.22*u,-.40-.03*u,.42+.18*u),rot=(-.3,-.9*u,0));C.view_layer.update();p=r.arm[1]['h'].matrix_world.translation;s.location=(p.x-.05*u,p.y-.09,p.z+.10);s.rotation_euler=(.2,-.55*u,0);bl.hide_render=m
        if t>q1: r.pose(look=(0,0),lid=(.30,.30),brow=((.02,.30),(.10,-.25)),smile=-.8,head=(.03,0,-.14))
        elif m: r.pose(look=(0,.3),lid=(1,1) if t<q0+.7 else (.12,.12),brow=((.08,.08),(.08,-.08)),smile=1.3,head=(-.02,0,.08*math.sin(t*7)))
        else: r.pose(look=(.5,-.4),lid=(.05,.05),brow=((.05,.25),(.05,-.25)),smile=-.2,op=1.0*u,head=(.05,0,.06))
    return f,(0,q1+1.3)
def HZ():
    meadow(14);hive((-1.5,1.1,0),'y');hive((1.55,1.4,0),'b');r=Raccoon((0,0,0),0);straw(r);j=jar((0,0,0),BL(),1.5);sw=swarm(5,9,(0,.2,1.5),(.9,.3,.4),.7);cv((.0,-3.4,1.25),(0,0,1.02),56,(0,-.4,1.1),3);finish();P=2.4
    def f(t):
        q=t%P;c=.5-.5*math.cos(2*math.pi*q/P);j.location=(0,-.62-.10*c,.62+.05*c);r.hand(0,(-.19,-.55-.1*c,.44+.05*c),rot=(-.6,.7,0));r.hand(1,(.19,-.55-.1*c,.44+.05*c),rot=(-.6,-.7,0));sw(2*math.sin(2*math.pi*q/P)*.2);r.pose(look=(0,0),lid=(1,1) if 1.5<q<1.62 else (.10,.10),brow=((.05+.03*c,.08),(.05+.03*c,-.08)),smile=1.1,head=(.03,0,.09*math.sin(2*math.pi*q/P)))
    return f,(0,P)
# ---------- BELL
def bellrig(loc,s=1,broken=False,dome=True):
    e=empty(loc);e.scale=(s,)*3;wd=mat('mah',(.36,.15,.08),.3,noise=3,spec=.6);br=mat('brass',(.93,.68,.24),.18,spec=.95);su=mat('sulf',(.93,.84,.42),.6,noise=5);bk=mat('ebon',(.09,.07,.06),.35)
    cyl((0,0,.04),.42,.08,wd,e,ol=.008,bev=.02);cyl((0,0,.09),.37,.03,wd,e,ol=.006,bev=.01);cyl((0,.14,.62),.014,1.05,br,e,ol=.003,seg=14);cyl((0,.07,1.12),.012,.16,br,e,rot=(math.pi/2,0,0),ol=.003,seg=12);box((0,.0,1.12),(.50,.05,.045),br,e,ol=.004,bev=.01)
    for sx in(-1,1):
        x=.17*sx;h=.56 if not(broken and sx>0) else .30;cyl((x,0,1.10-h/2),.052,h,su,e,ol=.005,seg=24,bev=.012);cyl((x,0,1.10),.058,.03,br,e,ol=.004,seg=24)
        if broken and sx>0:
            o=cyl((x+.10,-.10,.15),.052,.26,su,e,rot=(0,1.45,.5),ol=.005,seg=24)
            for k in range(9): cyl((x-.05+.035*k,-.16-.02*(k%3),.112+.004*k),.040,.006,mat('foil',(.76,.78,.80),.25,spec=.8) if k%2 else mat('ppr',(.30,.26,.22),.8),e,rot=(.2*(k%3),.3,0),ol=.002,seg=20)
        else: cyl((x,0,.52),.010,.06,br,e,ol=.002,seg=10)
        lathe([(.0,.12),(.045,.115),(.075,.07),(.088,.02),(.105,.0),(.092,-.004),(.075,.02),(.0,.09)],br,e,ol=.004,loc=(x,0,.37),seg=32)
    p=empty((0,0,1.10),e);cyl((0,0,-.36),.0035,.72,bk,p,ol=0,seg=8);b=sph((0,0,-.725),.024,ST(),p,ol=.003,seg=20)
    if dome:
        g=mat('domeg',(.90,.97,1),.02,spec=1);n=g.node_tree.nodes['Principled BSDF'];n.inputs['Alpha'].default_value=.10
        o=lathe([(.36,.10),(.36,.95),(.33,1.13),(.24,1.27),(.10,1.34),(0,1.35)],g,e,ol=0,seg=56);o.visible_shadow=False;tor((0,0,.105),.365,.016,br,e,ol=.003)
        hl=mat('refl',(1,1,1),.3,em=.5);hl.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.38
        q=tube([(-.30,-.21,.28),(-.305,-.21,.60),(-.30,-.20,.92),(-.24,-.17,1.14)],.006,hl,e);q.visible_shadow=False
    def sw(t,on=True): p.rotation_euler=(0,.105*math.sin(2*math.pi*1.0*t) if on else 0,0)
    return e,sw
def lab(seed=3,e=1):
    world((.24,.20,.18),(.34,.26,.20),.55);box((0,2.7,2.2),(10,.2,6),mat('lwall',(.20,.34,.32),.85,noise=2),ol=0,bev=0);wd=mat('mah2',(.40,.22,.12),.45,noise=3);plane((0,0,0),(18,14),mat('lfl',(.42,.28,.18),.4,noise=2),rot=(0,0,0));box((0,2.58,.55),(10,.06,1.1),wd,ol=.01,bev=0);r=random.Random(seed)
    for x in(-1.55,1.55):
        for z in(1.25,1.80,2.35):
            box((x,2.42,z),(1.25,.32,.05),wd,ol=.008,bev=.005);u=x-.54
            while u<x+.52:
                if r.random()<.62: w=r.uniform(.05,.09);h=r.uniform(.26,.40);c=r.randrange(5);box((u+w/2,2.36,z+.025+h/2),(w*.92,.22,h),mat(f'bk{c}',[(.52,.14,.10),(.12,.30,.34),(.66,.46,.16),(.22,.34,.18),(.30,.18,.30)][c],.6),ol=.004,bev=.004);box((u+w/2,2.245,z+.025+h*.72),(w*.6,.006,.03),mat('gold',(1,.76,.14),.22,spec=.9),ol=0,bev=0);u+=w+.006
                else: lathe([(.0,.0),(.07,.0),(.075,.05),(.03,.13),(.022,.21),(.03,.215)],mat(f'fk{r.randrange(3)}x',[(.40,.80,.72),(.90,.55,.20),(.62,.46,.86)][r.randrange(3)],.08,spec=.9),loc=(u+.09,2.36,z+.026),ol=.004,seg=20);u+=.2
    lathe([(0,.0),(.0,.0)],wd,loc=(0,2,9),seg=4) if 0 else None
    box((0,2.56,2.15),(.86,.05,1.5),mat('fr',(.95,.90,.80),.6),ol=.01,bev=.01);box((0,2.53,2.15),(.72,.05,1.36),mat('winn',(.30,.46,.72),.3,em=.9),ol=0,bev=0)
    for z in(1.85,2.4): box((0,2.50,z),(.74,.03,.035),mat('fr'),ol=0,bev=0)
    box((0,2.50,2.15),(.035,.03,1.38),mat('fr'),ol=0,bev=0);area((-2.4,-2.6,3.2),(0,0,1.0),150*e,1.6,(1,.86,.66));area((2.5,1.6,2.8),(0,.2,1.2),80*e,1.0,(1,.66,.36));area((2.6,-2.4,1.6),(0,0,1.0),40*e,2,(.60,.80,1))
def bench(z=.72,y=-.30,w=2.4,d=.85): box((0,y,z-.035),(w,d,.07),mat('mah2',(.40,.22,.12),.45,noise=3),ol=.012);counter(y-d/2+.04,z-.07,w)
def driver(par=None):
    e=empty((0,0,0),par);cyl((0,0,0),.036,.18,mat('sdh',(.88,.16,.10),.3,spec=.6),e,ol=.006,bev=.015,seg=20);cyl((0,0,.20),.012,.24,ST(),e,ol=.003,seg=12);box((0,0,.33),(.034,.010,.05),ST(),e,ol=.002,bev=.002);return e
def BA():
    lab();bench();g,sw=bellrig((.0,-.42,.72),.62);r=Raccoon((0,.42,.30),0);s=driver();cv((.0,-3.1,1.55),(0,.0,1.28),66,(0,-.2,1.4),3.4);finish();h=rel('bell','h','h','down',0,.8)
    def f(t):
        sw(t);z=t<h-.35;r.hand(1,(.42,-.44,.62),rot=(-.2,.25,0));C.view_layer.update();p=r.arm[1]['h'].matrix_world.translation;s.location=(p.x-.03,p.y-.08,p.z+.05);s.rotation_euler=(.35,-.75+.05*math.sin(t*30)*(not z),0);r.hand(0,(-.40,-.34,.44),rot=(-.9,.2,0))
        if z: r.pose(look=(0,-1),lid=(.2,.2),brow=((-.02,-.18),(-.02,.18)),smile=1.1,head=(.16,0,.05))
        else: r.pose(look=(0,.05),lid=(0,0),brow=((.10,.2),(.10,-.2)),smile=-.6,head=(.03,0,.012*math.sin(t*40)*math.exp(-2*(t-h+.35))))
    return f,(0,2.0)
def BB():
    lab();bench();g,sw=bellrig((0,-.40,.72),1.0);sign=empty((.0,-.83,.755));box((0,0,.05),(.44,.02,.12),mat('cream2',(1,.95,.86),.6),sign,ol=.004,bev=.004);sign3('Set up in 1840',(0,-.013,.05),.050,(.18,.10,.08),sign,.001);r=Raccoon((.0,.95,.42),0);cv((.10,-2.15,1.45),(0,-.38,1.27),58,(0,-.42,1.25),2.0);finish()
    def f(t): sw(t);idle(r);r.pose(look=(.5*math.sin(2*math.pi*t),-.5),lid=(.05,.05),smile=.4,head=(.05,0,0))
    return f,(0,5.0)
def BC():
    lab(8);bench();g,sw=bellrig((-.42,-.40,.72),.62);r=Raccoon((.18,.30,.24),0);p=empty((0,0,0));k=BK();box((0,0,0),(.12,.08,.10),k,p,ol=.006,bev=.02)
    for sx in(-1,1): cyl((.03*sx,0,.08),.010,.08,ST(),p,ol=.002,seg=10)
    c=tube([(.52,-.62,.40),(.62,-.50,.62),(.55,-.45,.80),(.48,-.40,.95)],.016,k);cv((.0,-3.4,1.55),(.0,.0,1.22),64,(.1,-.1,1.3),3.4);finish()
    def f(t):
        sw(t);u=back(R(t,.1,.45));r.hand(1,(.46,-.36,.36+.34*u),rot=(-.3,.4,0));r.hand(0,(-.50,-.22,.52),rot=(0,-1.2,0));C.view_layer.update();q=r.arm[1]['h'].matrix_world.translation;p.location=(q.x,q.y-.05,q.z+.12);p.rotation_euler=(.1,.2*math.sin(t*4),0);n=len(c.data.splines[0].points)
        for i,(a,b) in enumerate(zip(((.62,-.80,.72),(.86,-.6,.80),(q.x+.14,q.y-.03,q.z-.12),(q.x,q.y-.05,q.z+.07)),range(4))): c.data.splines[0].points[b].co=(*a,1)
        r.pose(look=(.6,.3) if t%2<1.1 else (-.7,-.4),lid=lid(t,.1,.1,1.4,2.8),brow=((.09,.05),(.02,-.22)),smile=-.3,head=(0,0,.16*math.sin(t*2)))
    return f,(0,3.8)
def BD():
    lab(5);bench();g,sw=bellrig((0,-.58,.72),.85);r=Raccoon((0,.10,.34),0);cv((.0,-2.5,1.42),(0,-.2,1.33),60,(0,-.35,1.4),3);finish()
    def f(t):
        sw(t);x=.22*math.sin(t*1.5);r.root.location.x=x;r.hand(0,(-.38-x*.3,-.42,.42),rot=(-.5,.3,0));r.hand(1,(.38-x*.3,-.42,.42),rot=(-.5,-.3,0));r.pose(look=(-x*2,-.4),lid=lid(t,0,0,1.7),brow=((.07,-.10),(.07,.10)),smile=.0,head=(.10,.2*x,.4*x))
    return f,(0,2.6)
def BE():
    lab(3,.85);w=mat('mah2');box((0,.6,.40),(1.5,.8,.80),w,ol=.012,bev=.02);
    for sx in(-1,1): box((.36*sx,.18,.40),(.60,.03,.62),mat('mah3',(.48,.27,.14),.4,noise=3),ol=.006,bev=.01)
    g,sw=bellrig((0,.55,.80),.95);r=Raccoon((-.95,-.35,0),.6);l=box((0,.17,.72),(.56,.02,.10),mat('brass',(.93,.68,.24),.18,spec=.95),ol=.004,bev=.01);sign3('OXFORD',(0,.155,.72),.085,(.18,.10,.05),None,.002);cv((.10,-3.3,1.50),(-.08,.3,1.14),56,(0,.3,1.2),4);finish()
    def f(t):
        sw(t);u=SM(R(t,.0,1.2));r.root.location=(-1.25+.56*u,-.30,.04*abs(math.sin(t*9))*(u<1));r.hand(1,(.50,-.24,.50),rot=(-.3,.7,0),point=True);r.hand(0,(-.40,-.12,.16),rot=(0,2.6,0));r.pose(look=(.7,.3),lid=lid(t,.08,.08,2.0,4.2),brow=((.06,.06),(.06,-.06)),smile=.8,op=.5 if 1.4<t<1.6 or 2<t<2.2 else 0,head=(-.04,0,.12))
    return f,(0,5.8)
def BF():
    lab(6,.45);bench();g,sw=bellrig((.0,-.46,.72),.60,broken=True,dome=False);r=Raccoon((0,.42,.30),0);s=driver();cv((.05,-3.0,1.55),(0,0,1.26),64,(0,-.2,1.3),3);finish()
    def f(t):
        sw(0,False);r.hand(0,(-.42,-.30,.40),rot=(-.6,.2,0));r.hand(1,(.42,-.34,.40),rot=(-.6,0,0));s.location=(.55,-.66,.76);s.rotation_euler=(1.4,.3,1.2);r.pose(look=(.1,-1),lid=lid(t,.08,.08,1.6),brow=((.08,.36),(.08,-.36)),smile=-1.2,op=.6 if t<1.0 else 0,head=(.18,.03*math.sin(t*3),0))
    return f,(0,2.2)
def BG_():
    lab(9);bench(y=-.62);g,sw=bellrig((.36,-.66,.72),.72);r=Raccoon((-.16,.30,.34),.12);wh=mat('beard',(.96,.95,.92),.8,noise=12)
    for k,(x,z,s) in enumerate(((0,.02,.15),(-.11,.07,.11),(.11,.07,.11),(0,-.12,.11),(0,-.23,.07))): sph((x,-.40,z),(s,s*.7,s),wh,r.head,ol=.008,seg=22)
    for sx in(-1,1): sph((.17*sx,-.40,.535),(.10,.035,.035),wh,r.head,ol=.006,seg=16)
    glasses(r);cv((.0,-3.0,1.62),(0,-.1,1.34),58,(0,-.4,1.4),3);finish()
    def f(t):
        sw(t);s_=math.sin(2*math.pi*t);r.hand(0,(-.30,-.36,.30),rot=(-.7,.5,0));r.hand(1,(.30,-.36,.30),rot=(-.7,-.5,0));r.pose(look=(-.8*s_,-.6),lid=(.38,.38),brow=((0,.1),(0,-.1)),smile=.1,head=(.10,0,.06*s_))
    return f,(0,4.4)
def BH():
    lab(11);bench();g,sw=bellrig((.30,-.38,.72),.80);r=Raccoon((-.26,.22,.28),.25);cv((.02,-2.7,1.50),(0,-.1,1.28),62,(0,-.2,1.4),3);finish()
    def f(t):
        sw(t);u=SM(R(t,.1,.6));r.hand(1,(.30,-.34,.92),rot=(0,-.4,0));r.hand(0,(-.36,-.30,.36),rot=(-.4,.2,0));r.pose(look=(0,.0),lid=(1,1) if .7<t<1.7 else (.05,.05),brow=((.02,-.1),(.02,.1)) if t<1.8 else ((.10,.1),(.10,-.1)),smile=-.1,head=(.02,.34*u,.0))
    return f,(0,2.8)
def BZ():
    lab(12);bench();g,sw=bellrig((.42,-.42,.72),.62);r=Raccoon((-.16,.36,.28),0);p=empty((0,0,0));box((0,0,0),(.19,.022,.36),BK(),p,ol=.006,bev=.02);box((0,-.013,0),(.165,.004,.32),mat('scrn',(.03,.05,.07),.1,spec=.9),p,ol=0,bev=0);box((0,-.017,.0),(.09,.004,.05),mat('btx',(.95,.95,.95),.4,em=.8),p,ol=0,bev=0);box((-.034,-.020,0),(.014,.004,.036),mat('btr',(1,.10,.06),.3,em=4),p,ol=0,bev=0);cv((.0,-3.2,1.55),(0,0,1.24),62,(0,-.1,1.4),3);finish();P=2.0
    def f(t):
        q=t%P;sw(t);c=.5-.5*math.cos(2*math.pi*q/P);r.hand(0,(-.34,-.44,.58+.03*c),rot=(-.3,-.2,0));C.view_layer.update();m=r.arm[0]['h'].matrix_world.translation;p.location=(m.x,m.y-.09,m.z+.12);p.rotation_euler=(.08,.10,.12);r.hand(1,(.40,-.36,.50),rot=(-.3,.9,0));r.pose(look=(-.5,-.3) if q<1 else (.7,-.5),lid=(.16,.16),brow=((.05,.24),(.05,-.24)),smile=-.3+.9*(q>=1),head=(.04,0,-.08+.16*SM(R(q,.9,1.1))-.16*SM(R(q,1.9,2.0))))
    return f,(0,P)
S27=dict(HA=HA,HB=HB,HC=HC,HD=HD,HE=HE,HF=HF,HG=HG,HH=HH,HI=HI,HZ=HZ,BA=BA,BB=BB,BC=BC,BD=BD,BE=BE,BF=BF,BG=BG_,BH=BH,BZ=BZ)
def vs27(n,wide=False):
    s=reset();s=C.scene;s.render.resolution_x,s.render.resolution_y=(1280,720) if wide else (720,1280);s.render.image_settings.file_format='PNG';fn=S27[n];f,act=fn()
    return s,f,act
if __name__=='__main__':
    m=sys.argv[1]
    try:
        import d27l;S27.update(d27l.S)
    except ImportError: pass
    O='/home/claude/odd/d27/rn/'
    if m=='still':
        for x in sys.argv[2:]:
            n,t=x.split(':');w=n[0]=='L'
            try: s,f,act=vs27(n,w);sh.W_,sh.H_=(1280,720) if w else (720,1280);f(float(t));s.render.resolution_percentage=50;t0=time.time();rend(s,f'/home/claude/odd/d27/st_{n}.png',None,8);print('OK',n,round(time.time()-t0,1),flush=True)
            except Exception as e:
                import traceback;print('BAD',n,traceback.format_exc()[-600:],flush=True)
    if m=='go':
        from PIL import Image,ImageChops,ImageFilter
        for n in sys.argv[2:]:
            if os.path.exists(O+n+'.json'): continue
            w=n[0]=='L';W_,H_=(1280,720) if w else (720,1280);sh.W_,sh.H_=W_,H_
            s,f,act=vs27(n,w);fps=12 if n in('HH','L12') else 6 if w else 10;i1=int(round(act[1]*fps));t0=time.time();s.cycles.denoising_quality='HIGH';f(0);rend(s,O+n+'_plate.png',None,14)
            def tiny():
                s.render.use_border=False;s.cycles.use_denoising=False;s.cycles.samples=1;s.render.resolution_percentage=25;p=O+f'tiny{os.getpid()}.png';s.render.filepath=p;bpy.ops.render.render(write_still=True);s.cycles.use_denoising=True;s.render.resolution_percentage=100;return Image.open(p).convert('RGB').copy()
            base=tiny();bx={};ar=0
            for i in range(1,i1+1):
                f(i/fps);bb=ImageChops.difference(tiny(),base).convert('L').filter(ImageFilter.MedianFilter(3)).point(lambda v:255 if v>14 else 0).getbbox()
                if bb is None: bx[i]=None;continue
                x0=max(0,(bb[0]-5)*4);y0=max(0,(bb[1]-5)*4);x1=min(W_,(bb[2]+5)*4);y1=min(H_,(bb[3]+5)*4);bx[i]=[x0,y0,x1,y1];ar+=(x1-x0)*(y1-y0)/W_/H_
                s.cycles.denoising_quality='BALANCED';rend(s,O+f'{n}_{i:03d}.png',(x0/W_,y0/H_,x1/W_,y1/H_),3 if w else 5)
            json.dump(dict(fps=fps,i0=0,i1=i1,N=i1+1,box=bx),open(O+n+'.json','w'));print('SHOT',n,i1,round(ar/max(1,i1),2),round(time.time()-t0,1),flush=True)
        print('ALLDONE',flush=True)
