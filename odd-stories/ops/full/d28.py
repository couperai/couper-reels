import sys,d27
from d27 import *
import d27l
from d27l import GO,PAR,scroll,roll,coins,furhat
AL28=json.load(open('/home/claude/odd/d28/al.json'))
def tm(k,l,w=None,n=0,a=None):   # time of word inside the shot that starts at line a
    L=AL28[k]['L'];q=L[l][0][1] if w is None else [x for x in L[l] if x[0].lower().strip('"').startswith(w)][n][1]
    return q-L[a or l][0][1]+.05
def ex(o,b,t,k0=1.0): pass
CL=lambda:mat('cact',(.30,.62,.34),.5,noise=5);FZ=lambda:mat('fuzz',(.97,.96,.92),.95,noise=20);RDc=lambda:mat('carm',(.86,.03,.10),.18,spec=.8);CA=lambda:mat('cand',(.95,.05,.12),.06,spec=1,em=.10)
def bug(loc,s=1,par=None,rz=0,legs=True,red=False):   # cartoon cochineal: grey, powdery, big eyes; faces -y
    e=empty(loc,par);e.scale=(s,)*3;e.rotation_euler=(0,0,rz);m=mat('bugr',(.80,.10,.16),.35) if red else mat('bugb',(.60,.52,.60),.8,noise=16);d=mat('bugd',(.44,.36,.46),.8);k=mat('nose',(.05,.045,.05),.18)
    sph((0,.02,.10),(.105,.15,.095),m,e,ol=.006,seg=30)
    for j in range(5): tor((0,-.05+.045*j,.10),.094-.010*abs(j-1.5),.007,d,e,ol=0,rot=(math.pi/2,0,0),scale=(1,1,1))
    E=[]
    for sx in(-1,1):
        sph((.045*sx,-.125,.150),(.042,.034,.048),mat('eyew',(1,.98,.93),.15,spec=.6),e,ol=.004,seg=22);p=sph((.045*sx,-.157,.150),(.018,.010,.022),k,e,ol=0,seg=14);E.append(p);sph((.040*sx-.004,-.166,.158),(.006,.004,.007),mat('hl',(1,1,1),.3,em=1.2),e,ol=0,seg=8);tube([(.03*sx,-.10,.19),(.055*sx,-.13,.235),(.085*sx,-.15,.245)],.006,k,e)
        if legs:
            for y in(-.06,.02,.10): tube([(.08*sx,y,.07),(.135*sx,y-.01,.075),(.150*sx,y-.02,.01)],.011,k,e)
    mo=tube([(-.030,-.152,.098),(0,-.160,.086),(.030,-.152,.098)],.006,k,e);e_=dict(e=e,p=E,m=mo);return e_
def arms(b): # little waving arm
    k=mat('nose');a=empty((.10,-.05,.10),b['e']);tube([(0,0,0),(.05,-.01,.05),(.06,-.02,.11)],.011,k,a);b['a']=a;return b
def pad(par,loc,rx=0,ry=0,rz=0,w=.24,h=.34,fz=3,seed=1,sp=True,m=None):
    e=empty(loc,par);e.rotation_euler=(rx,ry,rz);sph((0,0,h*.95),(w,.055,h),m or CL(),e,ol=.010,seg=36);r=random.Random(seed)
    if sp:
        for _ in range(9):
            a=r.uniform(0,6.28);q=math.sqrt(r.random())*.78;x=w*q*math.cos(a);z=h*.95+h*q*math.sin(a);y=-.055*math.sqrt(max(0,1-q*q))
            for k in range(3): cyl((x+.012*(k-1),y-.018,z+.01*(k%2)),.0035,.05,mat('spk',(1,.95,.72),.5),e,rot=(math.pi/2+.4*(k-1),0,0),r2=.0005,ol=0,seg=6)
    for _ in range(fz):
        a=r.uniform(0,6.28);q=math.sqrt(r.random())*.62;x=w*q*math.cos(a);z=h*.95+h*q*math.sin(a);y=-.055*math.sqrt(1-q*q)
        for k in range(5): s=r.uniform(.026,.046);sph((x+r.uniform(-.045,.045),y-.012,z+r.uniform(-.04,.04)),(s,s*.6,s),FZ(),e,ol=.0025,seg=12)
    return e
def nopal(loc,s=1,fz=3,seed=1,rz=0,m=None,flat=False):
    e=empty(loc);e.scale=(s,)*3;e.rotation_euler=(0,0,rz);P=[pad(e,(0,0,0),0,0,0,.26,.36,fz,seed,m=m)]
    for i,(x,z,ry,w,h) in enumerate(((-.16,.55,-.55,.20,.28),(.17,.56,.50,.21,.29),(.0,.66,.02,.20,.27),(-.40,.98,-.35,.15,.21),(.40,1.0,.45,.16,.22),(.05,1.14,.10,.15,.20))): P.append(pad(e,(x,.02*(i%2)-.01,z),0,ry,.10*(i%3-1),w,h,fz,seed*7+i,m=m))
    for x,z in((-.05,1.17),(.33,1.09),(.02,1.52)): sph((x,-.0,z),(.045,.045,.06),mat('tuna',(.80,.14,.34),.45),e,ol=.005,seg=16)
    return e,P
def desert(seed=2,mt=True,sunset=False):
    world((.42,.72,.90) if not sunset else (.36,.34,.56),(1,.88,.66) if not sunset else (1,.60,.36),1.0);sun((.75,.25,.7),3.8 if not sunset else 2.0,(1,.90,.70) if not sunset else (1,.62,.38));plane((0,8,0),(80,60),mat('sand',(.86,.66,.42),.95,noise=2.5),rot=(0,0,0));r=random.Random(seed)
    if mt:
        for x,y,w,h,c in((-11,30,8,6.5,0),(-2,34,9,8.4,1),(8,31,9,7.0,0),(17,34,8,6.0,1),(-19,33,8,6.4,1)): cyl((x,y,h/2-.4),w,h,mat('mtn%d'%c,[(.52,.50,.66),(.62,.54,.62)][c],.95,noise=.6),ol=.03,r2=.5,seg=9)
        for x,y,w,h in((-7,20,6,2.6),(5,22,7,3.0),(13,20,5,2.4)): sph((x,y,-.4),(w,3,h),mat('hill2',(.60,.62,.36),.95,noise=1.5),ol=.03,seg=36)
    for _ in range(16):
        x,y=r.uniform(-7,7),r.uniform(4,13)
        if abs(x)<1.0 and y<6: continue
        if r.random()<.45: nopal((x,y,0),r.uniform(.7,1.2),0,r.randrange(9),r.uniform(-.4,.4))
        else:
            for k in range(9): a=k*.7;cyl((x+.14*math.cos(a),y+.14*math.sin(a),.20),.05,.55,mat('agav',(.36,.58,.50),.6),rot=(-.55*math.sin(a),.55*math.cos(a),0),r2=.004,ol=.006,seg=8)
    for _ in range(26): x,y=r.uniform(-4,4),r.uniform(-1.5,5);s=r.uniform(.02,.07);sph((x,y,s*.4),(s*1.3,s,s*.7),mat('stn',(.66,.54,.42),.9),ol=.004,seg=12)
def tricorn(r,c=(.14,.16,.24),fe=(.90,.22,.16)):
    e=empty((0,-.02,.60),r.head);e.rotation_euler=(-.08,0,0);m=mat('tri%d'%int(c[2]*99),c,.8);lathe([(0,.0),(.30,.0),(.27,.12),(.17,.20),(0,.215)],m,e,ol=.012)
    for a in(math.pi/2,math.pi/2+2.094,math.pi/2-2.094):
        q=empty((0,0,0),e);q.rotation_euler=(0,0,a-math.pi/2);b=box((0,-.31,.07),(.60,.04,.15),m,q,ol=.009,rot=(.55,0,0),bev=.035);tube([(-.27,-.375,.135),(0,-.395,.14),(.27,-.375,.135)],.011,GO(),q)
    tube([(.18,-.34,.12),(.27,-.32,.24),(.24,-.28,.34)],.028,mat('fea%d'%int(fe[0]*99),fe,.8),e);r.earL.scale=(.01,)*3;r.earR.scale=(.01,)*3;return e
def stache(r,c=(.20,.12,.08)):
    m=mat('stc%d'%int(c[0]*99),c,.8,noise=12)
    for sx in(-1,1): sph((.075*sx,-.50,.165),(.085,.030,.034),m,r.head,ol=.005,rot=(0,.30*sx,.25*sx),seg=18);sph((.165*sx,-.465,.185),(.045,.022,.022),m,r.head,ol=.004,rot=(0,-.7*sx,.4*sx),seg=14)
def wig(r):
    m=mat('wig',(.95,.94,.92),.9,noise=16);sph((0,.06,.56),(.42,.33,.24),m,r.head,ol=.010)
    for sx in(-1,1):
        for z in(.42,.27): cyl((.44*sx,-.02,z),.085,.24,m,r.head,rot=(math.pi/2,0,0),ol=.008,bev=.02,seg=20);tor((.44*sx,-.145,z),.045,.014,mat('wig2',(.80,.79,.78),.9),r.head,rot=(math.pi/2,0,0),ol=0)
    for k in range(7): sph((-.27+.09*k,-.20-.05*math.cos((k-3)*.5),.70),(.062,.06,.06),m,r.head,ol=.006,seg=16)
    r.earL.scale=(.01,)*3;r.earR.scale=(.01,)*3
def bighat(r):
    e=empty((0,-.01,.60),r.head);e.rotation_euler=(-.10,0,0);m=mat('bhat',(.16,.13,.14),.85);lathe([(0,.0),(.42,.0),(.68,.03),(.70,.05),(.42,.05),(.28,.08),(.26,.24),(.20,.28),(0,.285)],m,e,ol=.012);cyl((0,0,.11),.285,.05,mat('ribb',(.80,.20,.14),.6),e,r2=.275,ol=0);r.earL.scale=(.01,)*3;r.earR.scale=(.01,)*3;return e
def rosary(r):
    for k in range(15): a=-1.25+k*2.5/14;sph((.23*math.sin(a),-.30-.05*math.cos(a),.50-.20*math.cos(a)**2),.018,WD(),r.body,ol=.002,seg=12)
    box((0,-.375,.22),(.022,.02,.12),GO(),r.body,ol=.003,bev=.004);box((0,-.375,.245),(.07,.02,.022),GO(),r.body,ol=.003,bev=.004)
def guard(loc,rz=0,s=1.15): r=Raccoon(loc,rz,s,coat='navy');tricorn(r);stache(r);box((0,-.318,.33),(.09,.02,.42),mat('sash',(.86,.20,.14),.6),r.body,ol=.004,rot=(.10,.55,0),bev=.005);return r
def farmer(loc,rz=0,s=1.0): r=Raccoon(loc,rz,s,coat='white');straw(r);return r
def sailor(loc,rz=0,s=1.0,c='teal'): r=Raccoon(loc,rz,s,coat=c);e=empty((0,.0,.50),r.head);m=mat('ban'+c,dict(teal=(.84,.18,.16),tan=(.16,.40,.62),red=(.95,.78,.30))[c],.8);sph((0,.02,.14),(.39,.33,.20),m,e,ol=.010);sph((.36,.12,.12),(.07,.07,.09),m,e,ol=.006,seg=16);return r
def magn(par=None,s=1):
    g=empty((0,0,0),par);g.scale=(s,)*3;tor((0,0,0),.17,.020,GO(),g,rot=(math.pi/2,0,0),ol=.006);cyl((0,0,-.29),.024,.24,WD(),g,ol=.006);gl=cyl((0,0,0),.155,.01,mat('glass0',(.82,.94,1),.02,spec=1),g,rot=(math.pi/2,0,0),ol=0);gl.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.18;return g
def crate(loc,s=1,par=None,pads=3,bugs=2,seed=1,wilt=False):
    """wooden box with hinged lid; returns root, lid(empty), bugs"""
    e=empty(loc,par);e.scale=(s,)*3;w=mat('crt',(.70,.48,.28),.7,noise=5);w2=mat('crt2',(.56,.36,.20),.7,noise=5);W,D_,H=.92,.56,.46
    for sy in(-1,1):
        for k in range(3): box((0,sy*D_/2,.08+.15*k),(W,.035,.142),w if k%2 else w2,e,ol=.007,bev=.006)
    for sx in(-1,1):
        for k in range(3): box((sx*W/2,0,.08+.15*k),(.035,D_,.142),w2 if k%2 else w,e,ol=.007,bev=.006)
        box((sx*(W/2-.06),-D_/2-.022,.23),(.07,.02,.44),w2,e,ol=.006,bev=.004)
    box((0,0,.02),(W,D_,.03),w2,e,ol=0,bev=0);l=empty((0,D_/2,.47),e)
    for k in range(3): box((0,-.095-.19*k,.018),(W+.05,.182,.036),w if k%2 else w2,l,ol=.007,bev=.006)
    box((0,-D_/2-.045,-.01),(.10,.03,.10),mat('steel',(.62,.66,.68),.3,spec=.7),l,ol=.005,bev=.006)
    B=[];m=mat('cwilt',(.60,.58,.28),.8,noise=6) if wilt else None
    for k in range(pads): pad(e,(-.28+.56*k/max(1,pads-1),.05*(k%2),.02),-.15,.12*(k-1)*(2.5 if wilt else 1),.1*k,.15,.24,2,seed+k,m=m)
    for k in range(bugs): B.append(bug((-.25+.5*k/max(1,bugs-1) if bugs>1 else 0,-.10,.30),.75,e))
    return e,l,B
def checkpoint(): desert(3);[cyl((x,1.7,1.5),.06,3.0,WD(),ol=.01) for x in(-1.75,1.75)];[box((-1.75+.39*k,1.7,3.0-.0),(.39,1.4,.05),mat('awA2',(.72,.16,.14),.7) if k%2 else mat('awB',(.98,.94,.86),.6),ol=.008,rot=(-.22,0,0),bev=0) for k in range(10)];area((-2.4,-3.4,2.8),(0,0,1),90,1.6,(1,.92,.80))
def tab(z=.62,y=-.2,w=1.9,d=.8):
    box((0,y,z-.035),(w,d,.07),WD(),ol=.012,bev=.01)
    for sx in(-1,1):
        for sy in(-1,1): box((sx*(w/2-.1),y+sy*(d/2-.1),(z-.07)/2),(.08,.08,z-.07),WD(),ol=.008,bev=.005)
def sea(e=1):
    world((.40,.72,.92),(1,.92,.78),1.0);sun((.8,.25,.6),3.6);m=mat('sea',(.05,.42,.56),.18,spec=.9,noise=1.2);plane((0,30,-2.2),(160,90),m,rot=(0,0,0))
    for x,y,s in((-8,40,2.2),(5,46,2.8),(16,42,2.0),(-20,45,2.6)):
        for k in range(4): sph((x+1.5*s*(k-1.5)*.7,y,8+.5*s*(k%2)),(s,.8*s,s*.62),mat('cld',(1,.98,.94),.9,em=.2),ol=0,seg=20)
def deck():
    sea();p=mat('plk',(.72,.50,.30),.65,noise=4);p2=mat('plk2',(.62,.41,.24),.65,noise=4)
    for k in range(17): box((-2.72+.34*k,1.0,-.03),(.33,6.4,.06),p if k%2 else p2,ol=.006,bev=.004)
    for z in(.55,.95): box((0,3.2,z),(6.6,.09,.08),p2,ol=.01,bev=.02)
    for k in range(12): cyl((-3+.545*k,3.2,.5),.045,.95,p,ol=.006,seg=14)
    cyl((-1.75,2.4,3.0),.15,6.4,p2,ol=.015);cv_=mat('sail',(.97,.93,.82),.9,noise=3)
    N=14;vs=[];fs=[]
    for i in range(N+1):
        for j in range(N+1): u,v=i/N-.5,j/N;vs.append((-1.2+3.6*u,2.35-.55*math.cos(u*math.pi)*math.sin(v*math.pi),2.15+2.6*v))
    for i in range(N):
        for j in range(N): a=i*(N+1)+j;fs.append((a,a+N+1,a+N+2,a+1))
    fin(mesh('sail',vs,fs),cv_,None,.012);cyl((-1.2,2.3,2.12),.05,3.8,p2,rot=(0,math.pi/2,0),ol=.008)
    for x in(-2.7,2.6): tube([(x,3.1,.9),(x*.75,2.8,2.6),(-1.75,2.4,5.2)],.018,mat('rope',(.80,.66,.42),.9))
    for x,y in((2.3,1.9),(2.0,2.4)): cyl((x,y,.32),.27,.62,WD(),ol=.012,bev=.03);tor((x,y,.18),.275,.02,ST(),ol=0);tor((x,y,.46),.275,.02,ST(),ol=0)
    area((-2.6,-3.4,3),(0,0,1),90,1.6,(1,.92,.80))
def label(par,loc,w=.9,h=.62,big_=False):
    e=empty(loc,par);box((0,0,0),(w,.02,h),mat('cream2',(1,.95,.86),.6),e,ol=.008,bev=.01);K=(.10,.08,.08);sign3('INGREDIENTS',(0,-.014,h/2-.09),.085*w,K,e,.001)
    for k in range(6):
        if k==3: continue
        for j in range(3): box((-w*.32+w*.32*j,-.012,h/2-.19-.068*k),(w*(.25-.04*((k+j)%2)),.004,.016),mat('ink2',(.42,.38,.36),.8),e,ol=0,bev=0)
    box((0,-.012,h/2-.19-.204),(w*.62,.004,.075),mat('hil',(1,.84,.16),.6),e,ol=0,bev=0);sign3('CARMINE',(0,-.018,h/2-.19-.204),.115*w,(.80,.05,.08),e,.001);return e
def yog(loc,s=1,par=None):
    e=empty(loc,par);e.scale=(s,)*3;lathe([(0,0),(.11,0),(.145,.24),(.155,.245),(.15,.262),(0,.262)],mat('ygc',(1,.97,.94),.35),e,ol=.006);cyl((0,0,.12),.131,.13,mat('ygb',(.96,.40,.52),.4),e,r2=.142,ol=0);sph((0,0,.262),(.135,.135,.05),mat('ygp',(.98,.56,.66),.35),e,ol=0);sph((0,-.138,.125),(.035,.012,.045),mat('strb',(.90,.10,.14),.4),e,ol=.003,seg=16);return e
def lipst(loc,s=1,par=None): e=empty(loc,par);e.scale=(s,)*3;cyl((0,0,.09),.055,.18,mat('lpk',(.10,.09,.12),.2,spec=.8),e,ol=.005,bev=.01);cyl((0,0,.21),.046,.08,GO(),e,ol=.004);cyl((0,0,.29),.038,.12,RDc(),e,ol=.004,bev=.015);return e
def gummy(loc,s=1,par=None,half=0):   # big red wrapped-style round candy; half: -1/+1 = one half
    e=empty(loc,par);e.scale=(s,)*3
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=48,v_segments=24,radius=1);bmesh.ops.scale(bm,vec=(.30,.24,.27),verts=bm.verts)
    if half: q=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=(-half,0,.18),clear_outer=True);bmesh.ops.holes_fill(bm,edges=[x for x in q['geom_cut'] if isinstance(x,bmesh.types.BMEdge)])
    o=lib_._o(bm,(0,0,0),(0,0,0));fin(o,CA(),e,.008)
    for sx in(-1,1):
        if half in(0,sx):
            for k in range(5): cyl((sx*.40,0,.035*(k-2)*1.6),.035,.22,mat('wrap',(1,.93,.90),.2,spec=.8),e,rot=(0,math.pi/2*sx+.28*(k-2),0),r2=.075,ol=.005,seg=12)
    r=random.Random(5)
    if half:
        for _ in range(3): pass
    return e
def lk(b,x,z):   # bug eyes
    for p,sx in zip(b['p'],(-1,1)): p.location.x=.045*sx+.016*x;p.location.z=.150+.018*z
def wob(b,t,i=0,a=1): b['e'].rotation_euler=(.10*a*math.sin(t*9+i),.14*a*math.sin(t*7+i*2),b.get('rz',0)+.10*a*math.sin(t*5+i))
def chips(n,seed,m,s=.03):
    r=random.Random(seed);L=[(sph((0,0,-9),(s*r.uniform(.5,1.2),s*r.uniform(.4,1),s*r.uniform(.4,1)),m,ol=.003,seg=10),(r.uniform(-1,1),r.uniform(-1,.1),r.uniform(.3,1.4))) for _ in range(n)]
    def f(t,o,v=1.6,g=3.2):
        for q,d in L: q.location=(o[0]+d[0]*v*t,o[1]+d[1]*v*t*.8,o[2]+d[2]*v*t-g*t*t) if t>0 else (0,0,-9)
    return f
# ================= REEL 1: CANDY (vertical)
def KA():   # hook: the candy bursts, a bug jumps out
    kitchen(wall=(.20,.56,.56),night=False,seed=7);r=Raccoon((0,.62,.20),0);A,B=gummy((0,-.42,1.02),1.30,None,-1),gummy((0,-.42,1.02),1.30,None,1);b=arms(bug((0,-.44,1.0),1.75));ch=chips(16,3,CA(),.035);table();area((0,-2.8,1.6),(0,0,1.2),40,1.4,(1,.92,.86));cv((0,-3.0,1.46),(0,0,1.30),60,(0,-.4,1.2),4);finish()
    def f(t):
        u=back(R(t,.10,.30));w=R(t,.10,.8);sh=.014*math.sin(t*110)*(t<.12)
        for o,sx in((A,-1),(B,1)): o.location=(sx*(.36*u+.10*w)+sh,-.42,1.02+.10*math.sin(math.pi*min(1,w*1.0))-.10*w);o.rotation_euler=(0,sx*(.75*u+.2*w),0)
        j=R(t,.12,.95);b['e'].location=(0.02,-.46,.93+.42*u*(1-j)+.60*math.sin(math.pi*j)*.9+.02*math.sin(t*12)*(t>.95));b['e'].scale=(1.75*(.3+.7*u),)*3;b['e'].rotation_euler=(0,.5*math.sin(t*10)*(1-.7*j),0);b['a'].rotation_euler=(0,.9*math.sin(t*16),0);lk(b,0,.1)
        ch(t-.11,(0,-.5,1.05));k=back(R(t,.14,.34));r.hand(0,(-.36-.10*k,-.40+.1*k,.42+.36*k),rot=(-.7+.5*k,-.2*k,0));r.hand(1,(.36+.10*k,-.40+.1*k,.42+.36*k),rot=(-.7+.5*k,.2*k,0));r.root.location.y=.62+.12*k;r.root.location.z=.20+.05*math.sin(math.pi*R(t,.14,.5));r.pose(look=(0,-.6+.7*k),lid=(0,0),brow=((.05+.10*k,.18),(.05+.10*k,-.18)),smile=-.4,op=(1.5+.2*math.sin(t*22))*k,head=(.08-.12*k,.10*math.sin(t*14)*(t>.2)*math.exp(-2*t),.05*math.sin(t*6)))
    return f,(0,1.5)
def KB():   # macro: bug on red candy waving red hands
    world((.95,.45,.50),(.98,.70,.66),1.0);sun((.7,.3,.6),3.2)
    r_=random.Random(3)
    for k in range(40): sph((r_.uniform(-1.6,1.6),r_.uniform(-.5,3.2),r_.uniform(-.15,.05)),(.30,.28,.24),CA(),ol=.008,seg=28)
    b=arms(bug((0,-.55,.16),2.5));B=[bug((r_.uniform(-1.0,1.0),.5+.5*k,.22),1.4) for k in range(4)];area((-1.5,-2.4,1.8),(0,0,.4),40,1,(1,.95,.92));cv((0,-2.5,.95),(0,-.4,.52),58,(0,-.8,.5),3);finish()
    def f(t):
        u=R(t,0,.7);b['e'].location=(-.45+.45*back(R(t,0,.35)),-.55-.15*u,.16+.10*abs(math.sin(t*11)));b['rz']=.25*math.sin(t*5);wob(b,t);b['a'].rotation_euler=(0,.9*math.sin(t*18),0);lk(b,.2*math.sin(t*4),.1)
        for i,q in enumerate(B): q['e'].location.z=.22+.10*abs(math.sin(t*9+i));wob(q,t,i)
    return f,(0,1.4)
def KC():   # spit take
    kitchen(wall=(.20,.56,.56),night=False,seed=7);table();r=Raccoon((0,.50,.16),0);b=arms(bug((.42,-.42,.80),1.3));gummy((-.60,-.30,.98),.62);dr=chips(18,8,RDc(),.028);cv((0,-2.6,1.55),(0,0,1.34),62,(0,-.1,1.4),4);finish()
    def f(t):
        r.hand(0,(-.42,-.32,.92),rot=(-.2,.5,0));r.hand(1,(.42,-.32,.92),rot=(-.2,-.5,0));dr(t-.02,(0,-.32,1.18),1.4,2.6);wob(b,t);b['a'].rotation_euler=(0,.8*math.sin(t*15),0);r.pose(look=(.7*math.sin(t*9),-.2),lid=(0,0),brow=((.12,.25),(.12,-.25)),smile=-1,op=1.7+.3*math.sin(t*30),head=(.02,.12*math.sin(t*24),.22*math.sin(t*13)),squash=1+.02*math.sin(t*26))
    return f,(0,1.1)
def KD():   # cactus garden
    desert(5);e,P=nopal((0,-.10,0),1.05,4,3);nopal((-1.2,1.2,0),1.0,4,5,.2);nopal((1.25,1.0,0),1.05,4,8,-.2);B=[];q0=tm('candy','a','under')
    for x,y,z in((-.11,-.20,.48),(.12,-.20,.80),(-.20,-.17,.86),(.06,-.17,1.30)): b=bug((x,y,z),.62);b['e'].rotation_euler=(1.25,0,0);B.append(b)
    r=Raccoon((.60,.45,0),-.30);straw(r);cv((.0,-2.9,1.22),(.05,0,.92),52,(0,-.2,.9),4);finish()
    def f(t):
        for i,b in enumerate(B): b['e'].rotation_euler=(1.35+.12*math.sin(t*8+i),0,.25*math.sin(t*4+i*2));b['e'].location.z+=0;lk(b,math.sin(t*3+i),0)
        r.hand(0,(-.46,-.30,.62),rot=(-.3,-.9,0),point=True);r.hand(1,(.38,-.22,.36),rot=(-.3,.4,0));r.pose(look=(-.9,-.3),lid=lid(t,.02,.02,1.7),brow=((.08,.10),(.08,-.10)),smile=.6,op=.5 if int(t*7)%2 and t<1 else 0,head=(.08,0,-.20+.05*math.sin(t*3)))
    return f,(0,3.6)
def KE():   # squish
    desert(6);pad(None,(0,0,.35),0,0,0,.62,.86,6,4);b=bug((0,-.16,1.15),1.5);b['e'].rotation_euler=(1.4,0,0);sp=[sph((0,-.10,1.2),(.02,.02,.02),RDc(),ol=.004,seg=22) for _ in range(14)];rr=random.Random(4);D0=[(rr.uniform(-.42,.42),rr.uniform(-.40,.42),rr.uniform(.03,.12)) for _ in sp];r=Raccoon((.10,-.95,.42),math.pi*0+0,.01);h=empty((0,0,0));k=mat('mask',(.17,.15,.17),.75);sph((0,-.34,0),(.16,.20,.15),k,h,ol=.012);sph((0,-.10,.0),(.075,.20,.075),k,h,ol=.010);tube([(0,-.45,-.05),(.15,-.95,-.35),(.25,-1.6,-.6)],.17,mat('coat',(1,.58,.06),.38,spec=.5),h);dr=chips(14,9,RDc(),.03);cv((-.42,-2.6,1.42),(.02,0,1.15),52,(0,-.2,1.15),3.5);finish();q=tm('candy','b','boom')
    def f(t):
        u=SM(R(t,.1,q-.12))*.75+.25*R(t,q-.10,q);h.location=(.0,-1.05+.72*u,1.15);h.rotation_euler=(0,0,0);v=t>=q
        if t>q+.45: h.location.y=-.33-1.2*SM(R(t,q+.45,q+1.0))
        b['e'].scale=(1.5,1.5,1.5*(1 if not v else .001));lk(b,0,.3) 
        g=back(R(t,q,q+.18))
        for o,(x,z,s) in zip(sp,D0): o.location=(x*g*.9,-.085,1.15+z*g);o.scale=((s/.02*(1+.3*g) if v else .001),.5 if v else .001,(s/.02 if v else .001))
        sp[0].location=(0,-.08,1.15);sp[0].scale=((11*g,.6,10*g) if v else (.001,)*3);dr(t-q,(0,-.2,1.15),1.2,2.4)
    return f,(0,2.7)
def KF():   # pile of dried bugs -> scale
    kitchen(wall=(.62,.40,.52),night=False,seed=9);table();rr=random.Random(3);m=mat('dryb',(.52,.40,.44),.85,noise=20);bs=sph((0,0,-9),(.030,.040,.026),m,ol=.003,seg=12);N=360;O=[]
    for k in range(N): a=rr.uniform(0,6.28);d=.52*math.sqrt(rr.random());z=.62*(1-d/.54);o=bs.copy();C.scene.collection.objects.link(o);o.location=(-.02+d*math.cos(a),-.30+.62*d*math.sin(a),.82+z*(.75+.25*rr.random()));o.rotation_euler=(rr.uniform(0,3),rr.uniform(0,3),rr.uniform(0,6));O.append((o,o.location.z,k/N))
    cyl((-.02,-.30,1.10),.50,.60,m,r2=.02,ol=0,seg=30);j=jar((.0,-.42,.80),RDc(),2.2);j.location=(0,0,-9);r=Raccoon((0,.72,.40),0);cv((0,-3.0,1.66),(0,0,1.30),60,(0,-.3,1.3),4);finish();q=tm('candy','c','you')
    def f(t):
        for o,z,k in O: v=R(t,.0+.5*k*.9,.25+.5*k*.9);o.location.z=z+1.2*(1-v)**2
        u=back(R(t,q-.1,q+.15));j.location=(.0,-.62,.80+.8*(1-u)) if t>q-.1 else (0,0,-9);r.hand(0,(-.42,-.28,.55+.25*R(t,0,.4)),rot=(-.3,-.3,0));r.hand(1,(.42,-.28,.55+.25*R(t,0,.4)),rot=(-.3,.3,0));r.pose(look=(0,-.7),lid=lid(t,0,0,2.1),brow=((.10,.10),(.10,-.10)),smile=-.2,op=.9 if t<1.4 else 0,head=(.08,.03*math.sin(t*4),.06*math.sin(t*3)))
    return f,(0,3.7)
def KG():   # candy, yogurt, lipstick
    kitchen(wall=(.20,.56,.56),night=False,seed=11);table();I=[gummy((-.52,-.42,.99),.62),yog((0,-.46,.80),1.25),lipst((.50,-.42,.80),1.15)];r=Raccoon((0,.62,.14),0);T0=[tm('candy','d',w) for w in('candy','yogurt','lipstick')];cv((0,-2.9,1.55),(0,0,1.22),60,(0,-.3,1.2),4);finish();Z=[o.location.z for o in I]
    def f(t):
        for o,z,t0,s in zip(I,Z,T0,(.62,1.25,1.15)): u=back(R(t,t0-.15,t0+.12));o.location.z=z+.9*(1-R(t,t0-.18,t0-.02))**2;o.scale=(s*(1+.12*math.sin(math.pi*R(t,t0,t0+.3))),)*3;o.rotation_euler=(0,0,.25*math.sin(t*2)) ;o.hide_render=False
        k=sum(t>x for x in T0)-1;r.hand(0,(-.40,-.26,.46),rot=(-.6,.2,0));r.hand(1,(.40,-.26,.46),rot=(-.6,-.2,0));r.pose(look=((-.9,0,.9)[max(k,0)],-.8),lid=lid(t,.0,.0,1.5),brow=((.05+.03*k,.15),(.05+.03*k,-.15)),smile=-.6-.3*k,op=.7*(t>T0[2]),head=(.12,0,(-.22,0,.22)[max(k,0)]))
    return f,(0,3.6)
def KH():   # detective
    kitchen(wall=(.30,.36,.56),night=False,seed=13);table();for_=[gummy((-.60,-.30,.93),.45),yog((.62,-.26,.80),1.0)];r=Raccoon((0,.55,.16),0);fedora(r,(.36,.26,.18));g=magn(None,1.35);cv((0,-2.9,1.55),(0,0,1.30),60,(0,-.3,1.35),3.6);finish();q=tm('candy','e','so')
    def f(t):
        u=SM(R(t,q-.1,q+.3));x=.5*math.sin(t*1.7)*(1-u);r.hand(1,(.34-.22*u+x*.4,-.42,.66+.20*u),rot=(-.3,.1,0));C.view_layer.update();p=r.arm[1]['h'].matrix_world.translation;g.location=(p.x-.02,p.y-.09,p.z+.40);r.hand(0,(-.38,-.28,.36),rot=(-.4,.8,0));r.pose(look=(x*1.6+.3*u,-.4*(1-u)),lid=(.40*(1-u),.02),brow=((-.02,-.2),(.10,-.1)),smile=.2,head=(.10*(1-u),0,x*.5))
        k=1+.55*u;r.eye[1]['e'].scale=(k,)*3
    return f,(0,3.7)
def KI(bug_=False):   # package flips to the label
    kitchen(wall=(.20,.56,.56),night=False,seed=7);r=Raccoon((0,.75,.24),0);p=empty((0,-.42,1.20));box((0,.05,0),(.94,.09,1.18),mat('pkr',(.92,.16,.22),.3,spec=.6),p,ol=.012,bev=.03);sign3('RED CANDY',(0,.112,.36),.15,(1,.95,.84),p,.004).rotation_euler=(math.pi/2,0,math.pi);gummy((0,.24,-.12),.55,p);label(p,(0,-.005,.02),.80,.86);b=arms(bug((0,0,-9),1.5));cv((0,-2.7,1.42),(0,0,1.24),58,(0,-.5,1.25),4);finish();q=tm('candy','f','look')
    def f(t):
        if bug_:
            u=back(R(t,tm('candy','g','its') -.1,tm('candy','g','its')+.25)) if any(x[0].lower().startswith('its') for x in AL28['candy']['L']['g']) else back(R(t,tm('candy','g',"it's")-.1,tm('candy','g',"it's")+.25));p.rotation_euler=(.02*math.sin(t*3),0,.05*math.sin(t*2));b['e'].location=(.0,-.50,1.62+.24*u-.10);b['e'].scale=(1.7*max(u,.001),)*3;b['a'].rotation_euler=(0,.8*math.sin(t*15),0);wob(b,t);lk(b,0,.1);r.pose(look=(.5*math.sin(t*2),-.2),lid=lid(t,.15,.15,1.3),brow=((.02,.3),(.10,-.2)),smile=-.8,head=(.02,0,.12))
        else:
            u=SM(R(t,.05,.62));p.rotation_euler=(.03*math.sin(t*3),0,math.pi*(1-u));p.location.z=1.20+.12*math.sin(math.pi*u);r.pose(look=(0,-.6),lid=lid(t,.1,.1,2.0),brow=((-.01,-.15),(.08,-.1)),smile=0,op=0,head=(.12,0,.06*math.sin(t*3)))
        for i,sx in((0,-1),(1,1)): r.hand(i,r.body.matrix_world.inverted()@V((sx*.50,-.46,1.10+.0*t)),rot=(-.4,-.3*sx,0))
    return f,(0,4.6 if bug_ else 4.2)
def KJ(): return KI(True)
def KZ():
    kitchen(wall=(.20,.56,.56),night=False,seed=7);table();r=Raccoon((-.12,.55,.16),0);b=arms(bug((.40,-.46,.80),1.5));gummy((-.62,-.36,.98),.62);cv((0,-2.9,1.55),(0,0,1.24),60,(0,-.2,1.3),4);finish();P=2.4
    def f(t):
        q=t%P;c=.5-.5*math.cos(2*math.pi*q/P);b['e'].location.z=.80+.08*abs(math.sin(2*math.pi*q/P*2));b['a'].rotation_euler=(0,.9*math.sin(2*math.pi*q/P*5),0);lk(b,-.4*c,.1);b['e'].rotation_euler=(0,.12*math.sin(2*math.pi*q/P*2),.2*c);r.hand(1,(.40,-.36,.40+.16*c),rot=(-.3,.7,0));r.hand(0,(-.38,-.28,.36),rot=(-.5,.3,0));r.pose(look=(.8*c,-.5*c),lid=(1,1) if 1.6<q<1.72 else (.08,.08),brow=((.05+.05*c,.1),(.05,-.2)),smile=.9-1.2*c,head=(.03,0,.14*c))
    return f,(0,P)
S28=dict(KA=KA,KB=KB,KC=KC,KD=KD,KE=KE,KF=KF,KG=KG,KH=KH,KI=KI,KJ=KJ,KZ=KZ)
FPS=dict(KA=15,KB=12,KC=15,TA=15,TB=12)
def allS():
    for m in('d28t','d28l'):
        try: S28.update(__import__(m).S)
        except ImportError as e: print(e)
def vs28(n,wide):
    s=reset();s.render.resolution_x,s.render.resolution_y=(1280,720) if wide else (720,1280);s.render.image_settings.file_format='PNG';fn=S28[n];f,act=fn();return s,f,act
if __name__=='__main__':
    sys.modules['d28']=sys.modules['__main__'];allS();O='/home/claude/odd/d28/rn/';m=sys.argv[1]
    if m=='still':
        for x in sys.argv[2:]:
            n,t=x.split(':');w=n[0]=='L'
            try: s,f,act=vs28(n,w);sh.W_,sh.H_=(1280,720) if w else (720,1280);f(float(t));s.render.resolution_percentage=50;t0=time.time();rend(s,f'/home/claude/odd/d28/st_{n}_{t}.png',None,6);print('OK',n,act[1],round(time.time()-t0,1),flush=True)
            except Exception as e:
                import traceback;print('BAD',n,traceback.format_exc()[-700:],flush=True)
    if m=='go':
        from PIL import Image,ImageChops,ImageFilter
        for n in sys.argv[2:]:
            if os.path.exists(O+n+'.json') or os.path.exists(O+n+'.lock'): continue
            open(O+n+'.lock','w').close();w=n[0]=='L';W_,H_=(1280,720) if w else (720,1280);sh.W_,sh.H_=W_,H_
            try:
                s,f,act=vs28(n,w);fps=FPS.get(n,6 if w else 10);i1=int(round(act[1]*fps));t0=time.time();s.cycles.denoising_quality='HIGH';f(0);rend(s,O+n+'_plate.png',None,14)
                def tiny():
                    s.render.use_border=False;s.cycles.use_denoising=False;s.cycles.samples=1;s.render.resolution_percentage=25;p=O+f'tiny{os.getpid()}.png';s.render.filepath=p;bpy.ops.render.render(write_still=True);s.cycles.use_denoising=True;s.render.resolution_percentage=100;return Image.open(p).convert('RGB').copy()
                base=tiny();bx={};ar=0
                for i in range(1,i1+1):
                    f(i/fps);bb=ImageChops.difference(tiny(),base).convert('L').filter(ImageFilter.MedianFilter(3)).point(lambda v:255 if v>14 else 0).getbbox()
                    if bb is None: bx[i]=None;continue
                    x0=max(0,(bb[0]-5)*4);y0=max(0,(bb[1]-5)*4);x1=min(W_,(bb[2]+5)*4);y1=min(H_,(bb[3]+5)*4);bx[i]=[x0,y0,x1,y1];ar+=(x1-x0)*(y1-y0)/W_/H_
                    s.cycles.denoising_quality='BALANCED';rend(s,O+f'{n}_{i:03d}.png',(x0/W_,y0/H_,x1/W_,y1/H_),3 if w else 5)
                json.dump(dict(fps=fps,i0=0,i1=i1,N=i1+1,box=bx),open(O+n+'.json','w'));print('SHOT',n,i1,round(ar/max(1,i1),2),round(time.time()-t0,1),flush=True)
            except Exception as e:
                import traceback;print('BAD',n,traceback.format_exc()[-700:],flush=True)
            os.remove(O+n+'.lock')
        print('ALLDONE',flush=True)
