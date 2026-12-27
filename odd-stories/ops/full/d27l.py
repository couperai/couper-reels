from d27 import *
import d27
_b=back
def back(x,c=1.9): return _b(x)
def g(l,w=None,n=0,a=None,d=1.0): return rel('long',a or l,l,w,n,d)
GO=lambda:mat('gold',(1,.76,.14),.22,spec=.9);PAR=lambda:mat('parch',(.93,.83,.62),.8,noise=6)
def satchel(r,open_=False):
    m=mat('lth',(.46,.25,.12),.55,noise=8);tube([(-.24,-.12,.60),(-.10,-.32,.44),(.12,-.37,.26),(.32,-.30,.12)],.020,m,r.body);b=empty((.36,-.20,.08),r.body);b.rotation_euler=(0,.1,.5);box((0,0,0),(.24,.12,.20),m,b,ol=.007,bev=.025);box((0,-.062,.035),(.25,.02,.13),mat('lth2',(.36,.18,.08),.5),b,ol=.005,bev=.01);sph((0,-.078,-.02),.018,GO(),b,ol=0,seg=12);return b
def furhat(r,col=(.36,.22,.13),band=None,s=1):
    e=empty((0,-.01,.56),r.head);e.scale=(s,)*3;m=mat('fh%d'%int(col[0]*99),col,.95,noise=18);sph((0,0,.20),(.30,.27,.20),mat('fhc%d'%int(col[0]*99),tuple(x*.75 for x in col),.7),e,ol=.01)
    for k in range(16): a=k*.3927;sph((.335*math.cos(a),.30*math.sin(a),.06),(.095,.09,.085),m,e,ol=.007,seg=18)
    if band: tor((0,0,.17),.305,.026,band,e,ol=.005,scale=(1,.9,1));sph((0,-.29,.20),(.045,.03,.055),mat('gem',(.9,.12,.12),.12,spec=.9),e,ol=.004,seg=16);sph((0,0,.41),.045,band,e,ol=.005,seg=16)
    r.earL.scale=(.01,)*3;r.earR.scale=(.01,)*3;return e
def beard(r,col=(.30,.17,.09),long=1.0,ice=False):
    m=mat('ice',(.72,.90,1),.08,spec=1,em=.12) if ice else mat('bd%d'%int(col[0]*99+col[2]*50),col,.85,noise=14);L=[]
    for x,z,s in(((0,.02,.14),(-.12,.07,.11),(.12,.07,.11),(0,-.11,.115),(-.07,-.04,.10),(.07,-.04,.10),(0,-.21,.075)) if ice else ((-.25,.09,.085),(.25,.09,.085),(-.18,.015,.10),(.18,.015,.10),(-.09,-.02,.105),(.09,-.02,.105),(0,-.03,.11),(-.12,-.10*long,.09),(.12,-.10*long,.09),(0,-.13*long,.11),(-.055,-.20*long,.075),(.055,-.20*long,.075),(0,-.27*long,.06))): L.append(sph((x,-.40 if ice else -.375+.9*x*x,z),(s,s*.72,s*(1 if ice else 1.15)),m,r.head,ol=.008,seg=20))
    if ice:
        for x,h in((-.14,.16),(-.07,.24),(0,.32),(.07,.25),(.14,.15)): L.append(cyl((x,-.44,-.06-h/2),.036,h,m,r.head,rot=(math.pi,0,0),r2=.002,ol=.004,seg=10))
    return L
def king(loc,rz=0,s=1.30):
    r=Raccoon(loc,rz,s,coat='purple');furhat(r,(.92,.88,.80),GO());beard(r);w=mat('fh92');
    for k in range(18): a=k*.349;sph((.27*math.cos(a),.03+.25*math.sin(a),.60),(.075,.07,.07),mat('trim',(.96,.93,.86),.95,noise=18),r.body,ol=.006,seg=16)
    sph((0,-.335,.36),(.055,.02,.055),GO(),r.body,ol=.005,seg=18);return r
def hero(loc,rz=0,cold=False,s=1):
    r=Raccoon(loc,rz,s);r.bag=satchel(r)
    if cold: furhat(r);scarf(r)
    return r
def scroll(par=None,loc=(0,0,0),w=.34,h=.42,seal=True):
    e=empty(loc,par);box((0,0,0),(w,.008,h),PAR(),e,ol=.005,bev=0)
    for z in(-h/2,h/2): cyl((0,-.008,z),.022,w+.04,PAR(),e,rot=(0,math.pi/2,0),ol=.005,seg=16)
    for k in range(6): box((-.01*(k%2),-.006,h/2-.07-.05*k),(w*.72-.05*(k%3),.003,.010),mat('ink',(.16,.10,.07),.8),e,ol=0,bev=0)
    if seal: sph((w*.28,-.012,-h/2+.06),(.035,.012,.035),mat('seal',(.80,.10,.08),.3,spec=.6),e,ol=.003,seg=18)
    return e
def roll(par=None,loc=(0,0,0),s=1):
    e=empty(loc,par);e.scale=(s,)*3;cyl((0,0,0),.034,.30,PAR(),e,rot=(0,math.pi/2,0),ol=.006,seg=20);cyl((0,0,0),.037,.03,mat('seal',(.80,.10,.08),.3,spec=.6),e,rot=(0,math.pi/2,0),ol=.003,seg=20);return e
def coins(ctr,R_,H,n=170,seed=3,s=.045,m=None):
    r=random.Random(seed);b=cyl((0,0,-9),s,.012,m or GO(),ol=.0035,seg=22,bev=.003);sph((ctr[0],ctr[1],ctr[2]),(R_*.92,R_*.8,H*.9),m or GO(),ol=0)
    for k in range(n): a=r.uniform(0,6.28);d=R_*math.sqrt(r.random());z=H*(1-(d/R_)**2)**.5 if d<R_ else 0;o=b.copy();C.scene.collection.objects.link(o);o.location=(ctr[0]+d*math.cos(a),ctr[1]+.85*d*math.sin(a),ctr[2]+z+.01);o.rotation_euler=(r.uniform(-.6,.6),r.uniform(-.6,.6),0)
def tent(seed=1,fire=True,throne=True):
    world((.20,.13,.10),(.36,.22,.14),.55);r=random.Random(seed);fe=mat('felt',(.62,.30,.18),.95,noise=3);fe2=mat('felt2',(.80,.58,.32),.95,noise=3);plane((0,0,0),(18,14),mat('tfl',(.46,.30,.18),.9,noise=3),rot=(0,0,0))
    n=22
    for k in range(n):
        a=math.pi*(k+.5)/n;x,y=5.0*math.cos(a),-.6+4.2*math.sin(a);box((x,y,1.5),(.76,.05,3.0),fe if k%2 else fe2,ol=.01,rot=(0,0,a+math.pi/2),bev=0)
        if k%3==0: cyl((x*.97,y*.97,1.6),.05,3.3,WD(),ol=.008)
    for z,c in((1.05,(.10,.36,.38)),(2.35,(.10,.36,.38))):
        for k in range(44): a=math.pi*(k+.5)/44;x,y=4.93*math.cos(a),-.6+4.13*math.sin(a);box((x,y,z),(.24,.03,.24),mat('dia%d'%(k%2),[(.10,.40,.42),(.94,.76,.36)][k%2],.8),ol=0,rot=(0,.785,a+math.pi/2),bev=0)
    for k,(w,c) in enumerate(((5.4,(.60,.12,.12)),(4.8,(.92,.72,.34)),(4.4,(.14,.30,.40)),(3.4,(.66,.16,.14)))): box((0,.2,.004+.004*k),(w,w*.62,.008),mat(f'rug{k}',c,.95,noise=7),ol=0,bev=0)
    for k in range(9): box((-1.4+.35*k,.2,.024),(.18,.18,.004),mat('dia1',(.94,.76,.36),.8),ol=0,rot=(0,0,.785),bev=0)
    for x,y in((-2.5,1.9),(2.5,1.9)):
        cyl((x,y,.75),.04,1.5,mat('brass',(.93,.68,.24),.18,spec=.95),ol=.006);lathe([(.0,.0),(.16,.04),(.20,.12),(.18,.13),(.0,.07)],mat('brass'),loc=(x,y,1.5),ol=.006);sph((x,y,1.70),(.07,.07,.13),mat('flame',(1,.62,.16),em=6),ol=0,seg=16);area((x,y-.1,1.9),(x*.3,0,.9),60,.5,(1,.62,.28))
    area((-2.6,-3.6,3.2),(0,0,1.0),170,1.8,(1,.82,.60));area((2.8,-3,2.2),(0,0,1.0),45,2,(.55,.72,1))
    if throne:
        w=mat('mah',(.36,.15,.08),.3,noise=3,spec=.6);box((-1.0,1.45,.22),(1.7,1.1,.44),w,ol=.012,bev=.03);box((-1.0,1.45,.47),(1.6,1.0,.10),mat('cush',(.72,.12,.16),.85,noise=8),ol=.01,bev=.04);box((-1.0,1.98,1.05),(1.7,.10,1.3),w,ol=.012,bev=.03);
        for sx in(-1,1): sph((-1.0+.82*sx,1.96,1.75),.10,GO(),ol=.008,seg=20);box((-1.0+.80*sx,1.45,.70),(.12,1.0,.12),w,ol=.008,bev=.03)
def nighttent(warm_=False):
    world((.03,.07,.16),(.10,.18,.30),.6);sun((.8,.15,-.7),.6,(.6,.75,1));plane((0,8,0),(60,50),mat('grn',(.20,.36,.22),.9,noise=5) if warm_ else mat('snw',(.86,.91,.97),.85,noise=1.2),rot=(0,0,0));r=random.Random(4)
    for x,y,s,l in((.9,2.4,1.25,1),(-3.6,6.0,1.0,1),(4.6,6.6,1.0,0),(-6.6,9.5,1.0,1),(1.0,11,1.0,0)):
        m=mat('felt'+str(int(l)),(.80,.52,.30) if l else (.52,.42,.38),.9,noise=3,em=.10*l);cyl((x,y,.62*s),1.35*s,1.24*s,m,ol=.02,seg=44);cyl((x,y,1.60*s),1.45*s,.80*s,mat('roofy',(.62,.24,.16),.9,noise=3),ol=.02,r2=.18*s,seg=44);tor((x,y,1.22*s),1.38*s,.05,mat('dia1',(.94,.76,.36),.8),ol=.008);box((x-.1,y-1.34*s,.52*s),(.70*s,.08,1.04*s),mat('door',(1,.66,.26),.4,em=1.6*l+.05),ol=.014,bev=.02);
        if l: area((x,y-1.6*s,.8),(x,y-3.4,.2),55,.8,(1,.62,.26))
    for k in range(30): x,y=r.uniform(-12,12),r.uniform(13,22);h=r.uniform(1.6,3.4);cyl((x,y,h/2),.55*h*.4,h,mat('fir',(.08,.20,.22),.9),r2=.01,ol=.02,seg=12)
    for k in range(60): sph((r.uniform(-26,26),40,r.uniform(5,20)),.05+.05*r.random(),mat('star',(1,1,.92),em=3),ol=0,seg=8)
def camel(loc,rz=0,s=1,pack=True):
    e=empty(loc);e.rotation_euler=(0,0,rz);e.scale=(s,)*3;m=mat('cam',(.78,.56,.32),.9,noise=9);dk=mat('camd',(.52,.34,.18),.95,noise=12);k=mat('nose',(.05,.045,.05),.18)
    sph((0,0,1.02),(.62,.30,.32),m,e,ol=.012);sph((-.20,0,1.30),(.20,.18,.24),dk,e,ol=.010);sph((.26,0,1.30),(.20,.18,.24),dk,e,ol=.010)
    tube([(.52,0,1.02),(.80,0,.98),(.92,0,1.25),(.95,0,1.58)],.105,m,e);h=empty((.98,0,1.62),e);sph((.06,0,.02),(.20,.125,.13),m,h,ol=.010);sph((.23,0,-.04),(.10,.10,.085),mat('cream',(1,.92,.80),.75),h,ol=.008);sph((-.04,0,.12),(.10,.09,.09),dk,h,ol=.006)
    for sy in(-1,1): sph((.10,.105*sy,.07),(.035,.025,.042),mat('eyew',(1,.98,.93),.15),h,ol=.003,seg=16);sph((.122,.122*sy,.07),(.018,.014,.024),k,h,ol=0,seg=10);sph((-.06,.12*sy,.12),(.03,.045,.05),m,h,ol=.004,seg=12);sph((.31,.035*sy,-.02),(.012,.01,.012),k,h,ol=0,seg=8)
    L=[]
    for sx in(-.36,.36):
        for sy in(-1,1): l=empty((sx,.15*sy,.92),e);cyl((0,0,-.40),.062,.80,m,l,r2=.085,ol=.008);sph((.03,0,-.84),(.11,.08,.06),dk,l,ol=.006,seg=18);L.append(l)
    tube([(-.60,0,1.10),(-.72,0,.95),(-.72,0,.70)],.025,m,e)
    if pack:
        box((.03,0,1.30),(.34,.60,.05),mat('blk1',(.72,.14,.14),.9,noise=8),e,ol=.008,bev=.02)
        for sy in(-1,1): box((.03,.34*sy,1.02),(.40,.16,.42),mat('pk',(.40,.52,.46),.9,noise=8),e,ol=.010,bev=.06);tube([(.03,.42*sy,.80),(.03,.44*sy,1.05),(.03,.30*sy,1.30)],.012,mat('lth',(.46,.25,.12),.55),e)
    return e,L,h
def walk(L,t,f=1.2,a=.32):
    for i,l in enumerate(L): l.rotation_euler=(0,a*math.sin(2*math.pi*f*t+(0,math.pi,math.pi,0)[i]),0)
def desert(night=False):
    world((.40,.66,.86),(1,.86,.60),1.0);sun((.95,.25,.75),4.0,(1,.88,.68));sd=mat('sand',(.92,.72,.42),.95,noise=1.6);plane((0,8,0),(80,60),sd,rot=(0,0,0));look._bump(sd,7,.5,.05)
    for x,y,s in((-9,16,(9,5,2.2)),(5,20,(12,5,3.0)),(15,15,(8,4,2.0)),(-2,12,(7,3,.8))): sph((x,y,-.4),s,mat('sand2',(.94,.70,.40),.95,noise=1),ol=.02,seg=40)
def baghdad():
    world((.36,.62,.86),(1,.86,.62),1.0);sun((.85,.2,.7),4.0,(1,.90,.72));t=mat('tile',(.86,.72,.50),.6,noise=3);plane((0,6,0),(50,40),t,rot=(0,0,0));mb=mat('mud',(.88,.68,.44),.9,noise=2);bl=mat('tq',(.08,.56,.62),.22,spec=.8);r=random.Random(5)
    for i in range(-14,15): box((i*.8,3,.004),(.03,20,.006),mat('grt',(.66,.50,.32),.9),ol=0,bev=0)
    x=-11
    while x<11:
        w=r.uniform(1.6,2.8);h=r.uniform(2.0,4.0);box((x+w/2,8.5+r.uniform(0,2),h/2),(w,2,h),mb,ol=.02,bev=.02)
        for q in range(2):
            wx=x+w*(q+.5)/2;box((wx,7.4,h*.62),(.34,.4,.6),mat('winb',(.24,.15,.10),.8),ol=.008,bev=0);sph((wx,7.4,h*.62+.3),(.17,.2,.17),mat('winb'),ol=0,seg=16)
        x+=w+.1
    for x,y,s in((-3.6,11.5,1.5),(4.6,12.5,1.8),(.6,14,2.2)): cyl((x,y,2.2*s*.7),s*.92,3.0*s*.7,mb,ol=.02);lathe([(s,0),(s*1.06,.3*s),(s*.92,.75*s),(s*.5,1.15*s),(s*.12,1.38*s),(0,1.6*s)],bl,loc=(x,y,3.6*s*.7),ol=.02);sph((x,y,3.6*s*.7+1.68*s),.10*s,GO(),ol=.01,seg=16)
    for x in(-5.4,5.6):
        tube([(x,6,0),(x+.1,6,1.4),(x+.02,6,2.7)],.12,mat('trunk',(.42,.27,.18),.9))
        for k in range(9): a=k*.698;tube([(x,6,2.7),(x+.6*math.cos(a),6+.6*math.sin(a),3.05),(x+1.15*math.cos(a),6+1.15*math.sin(a),2.5)],.055,mat('leaf',(.16,.55,.30),.8))
def winter(town=True):
    world((.62,.74,.86),(.92,.95,1),1.0);sun((.75,.2,.6),2.2,(.88,.94,1));plane((0,8,0),(60,50),mat('snw',(.90,.94,.98),.85,noise=1.2),rot=(0,0,0));mb=mat('mudw',(.64,.52,.42),.9,noise=2);sn=mat('snw');r=random.Random(3)
    if town:
        for side in(-1,1):
            y=1.0
            for k in range(5): h=r.uniform(1.7,2.7);w=2.0;box((side*(2.9+.25*k),y+1,h/2),(1.8,w,h),mb,ol=.018,bev=.02);box((side*(2.9+.25*k),y+1,h+.06),(1.95,w+.1,.18),sn,ol=.012,bev=.06);box((side*(1.98+.25*k),y+1,.62),(.06,.62,1.2),WD(),ol=.01,bev=.01);box((side*(1.98+.25*k),y+.35,1.3),(.06,.34,.40),mat('wl',(1,.78,.36),.3,em=1.1),ol=.008,bev=0);y+=w+.12
        box((0,12.6,1.6),(12,.8,3.2),mb,ol=.02,bev=.02)
    for k in range(26): x,y=r.uniform(-6,6),r.uniform(-1.5,9);sph((x,y,-.03),(r.uniform(.3,.8),r.uniform(.3,.7),r.uniform(.06,.16)),sn,ol=0,seg=20)
def river():
    world((.46,.68,.84),(1,.90,.74),1.0);sun((.85,.2,.7),3.8,(1,.91,.74));gr=mat('grass',(.40,.60,.26),.9,noise=5);plane((0,-1,0),(50,7.6),gr,rot=(0,0,0));w=mat('wat',(.10,.36,.44),.06,spec=.9);look._bump(w,3.0,.5,.05);plane((0,12,-.06),(70,20),w,rot=(0,0,0));plane((0,34,.1),(80,24),mat('gr2',(.34,.52,.28),.9,noise=2),rot=(0,0,0));r=random.Random(3)
    for k in range(34): x=r.uniform(-22,22);y=r.uniform(23,27);h=r.uniform(2,4.4);cyl((x,y,h/2),.24*h,h,mat('fir2',(.14,.36,.24),.9,noise=2),r2=.01,ol=.02,seg=12)
    for k in range(16): x=r.uniform(-5,5);sph((x,2.7+r.uniform(-.2,.3),.02),(r.uniform(.1,.3),r.uniform(.1,.2),r.uniform(.06,.14)),mat('rock',(.56,.55,.52),.9,noise=3),ol=.008,seg=18)
def boat(loc,s=1,sail=True):
    e=empty(loc);e.scale=(s,)*3;w=mat('hull',(.50,.28,.14),.5,noise=4);v=[];f=[];N=25
    for i in range(N):
        u=-1+2*i/(N-1);x=2.3*u;b=.52*(1-abs(u)**2.4);z=.62+.95*abs(u)**3.2
        for y,q in((-b,z),(-b*.72,z*.42+.05),(0,.0+.5*abs(u)**4),(b*.72,z*.42+.05),(b,z)): v.append((x,y,q))
    for i in range(N-1):
        for j in range(4): a=i*5+j;f.append((a,a+5,a+6,a+1))
    fin(mesh('hull',v,f),w,e,.014);
    for sx in(-1,1): tube([(2.25*sx,0,1.5),(2.42*sx,0,1.95),(2.30*sx,0,2.30),(2.08*sx,0,2.22)],.06,w,e);sph((2.02*sx,0,2.22),(.13,.08,.09),w,e,ol=.01,seg=18)
    for k in range(7):
        x=-1.35+.45*k;c=k%3;b=.52*(1-abs(x/2.3)**2.4);cyl((x,-b-.05,.66),.20,.04,mat(f'shd{c}',[(.80,.16,.12),(.94,.76,.30),(.12,.38,.46)][c],.6),e,rot=(math.pi/2,0,0),ol=.008,seg=26);sph((x,-b-.08,.66),.05,ST(),e,ol=.003,seg=14)
    if sail:
        cyl((0,0,1.9),.05,3.0,w,e,ol=.008)
        for k in range(6): box((-.95+.38*k,-.08,2.30),(.38,.03,1.7),mat('awA',(.82,.16,.12),.8) if k%2 else mat('awB',(.96,.92,.85),.8),e,ol=.006,bev=0)
        cyl((0,-.08,3.17),.035,2.5,w,e,rot=(0,math.pi/2,0),ol=.006)
    return e
def viking(loc,rz,coat,hair,s=1.12,gear=True):
    r=Raccoon(loc,rz,s,coat=coat);e=empty((0,-.0,.56),r.head);m=mat('iron',(.50,.54,.57),.28,spec=.8);lathe([(.40,-.02),(.40,.05),(.34,.20),(.20,.34),(.05,.42),(0,.43)],m,e,ol=.012);tor((0,0,.02),.395,.028,mat('brass',(.93,.68,.24),.18,spec=.95),e,ol=.005,scale=(1,.95,1));box((0,-.40,-.05),(.06,.03,.17),m,e,ol=.006,bev=.01);r.earL.scale=(.01,)*3;r.earR.scale=(.01,)*3
    beard(r,hair,1.15);ti=mat('tat',(.05,.30,.22),.7)
    for sx in(-1,1): tube([(.24*sx,-.375,.27),(.30*sx,-.345,.22),(.27*sx,-.375,.17),(.21*sx,-.40,.20)],.010,ti,r.head);tube([(.33*sx,-.27,.30),(.375*sx,-.22,.24),(.35*sx,-.27,.17)],.009,ti,r.head)
    if gear: box((-.30,-.12,.10),(.05,.05,.52),mat('scab',(.30,.16,.09),.5),r.body,ol=.006,rot=(.3,0,.2),bev=.01);box((-.30,-.22,.36),(.16,.04,.04),mat('brass'),r.body,ol=.004,rot=(.3,0,.2),bev=.006)
    return r
def axe(par=None):
    e=empty((0,0,0),par);cyl((0,0,.10),.020,.80,WD(),e,ol=.005,seg=14);o=mesh('ax',[(-.02,-.02,.36),(-.02,-.02,.50),(.22,-.008,.56),(.25,-.004,.42),(.20,-.008,.28),(-.02,.02,.36),(-.02,.02,.50),(.22,.008,.56),(.25,.004,.42),(.20,.008,.28)],[(0,4,3,2,1),(5,6,7,8,9),(0,1,6,5),(1,2,7,6),(2,3,8,7),(3,4,9,8),(4,0,5,9)]);fin(o,mat('iron',(.50,.54,.57),.28,spec=.8),e,.005,False);return e
def fire(loc):
    e=empty(loc);F_=[]
    for k in range(5): a=k*1.257;cyl((.14*math.cos(a),.14*math.sin(a),.06),.035,.42,WD(),e,rot=(1.3*math.sin(a),-1.3*math.cos(a),0),ol=.005,seg=12)
    for x,h,c in((0,.34,0),(-.08,.24,1),(.09,.26,1),(.02,.20,2)): F_.append((sph((x,-.02*c,h*.7),(.07,.06,h*.7),mat(f'fl_{c}',[(1,.34,.06),(1,.60,.12),(1,.88,.40)][c],em=[4,5,7][c]),e,ol=0,seg=18),h))
    l=D.lights.new('f','POINT');l.energy=95;l.color=(1,.52,.20);l.shadow_soft_size=.2;o=D.objects.new('f',l);C.scene.collection.objects.link(o);o.location=(loc[0],loc[1],loc[2]+.55)
    def fl(t):
        for i,(q,h) in enumerate(F_): q.scale=(1+.12*math.sin(t*13+i*2),1,1+.22*math.sin(t*17+i*1.7))
        l.energy=95+18*math.sin(t*15)+10*math.sin(t*23)
    return fl
def hold(r,i,p,o,off=(0,-.06,.05),rot=None,hrot=(-.3,0,0),**k):
    r.hand(i,p,rot=hrot,**k);C.view_layer.update();q=r.arm[i]['h'].matrix_world.translation;o.location=(q.x+off[0],q.y+off[1],q.z+off[2])
    if rot: o.rotation_euler=rot
def cw(l,t,z,dof=None,f=3): cam(l,t,z*.70,dof=dof,f=f)
# ---------------- MAP
def mp(lon,lat): return ((lon-55)*.095,(lat-44)*.135)
def mapset(route,marks,camf,dur,tok=None):
    world((.22,.15,.10),(.34,.22,.14),.6);plane((0,0,-.05),(20,16),mat('desk',(.34,.18,.10),.4,noise=2),rot=(0,0,0));p=PAR();box((0,0,0),(5.0,3.7,.03),p,ol=.012,bev=.02);se=mat('sea',(.36,.62,.64),.5,noise=4)
    def poly(P,m,z=.018): v=[(*mp(a,b),z) for a,b in P];o=mesh('pl',v,[tuple(range(len(v)))]);fin(o,m,None,0,False)
    poly([(47,46.6),(50,47),(53,46.8),(53,45),(51,44.6),(50.5,43.8),(52.6,42.4),(53,41),(53.8,39.5),(53.8,37.2),(51,36.8),(49,37.6),(49.6,40.2),(47.6,42.8),(47,44.6)],se)
    poly([(58.5,46.2),(61,46.6),(61.6,45),(60,43.8),(58.4,44)],se);poly([(30,46),(33,46),(35,45),(38,46.8),(39.2,47),(37.6,45),(39.5,43.6),(41.6,42),(41,41),(36,41.6),(31.6,41.3),(29,41.5),(28.4,43.6)],se)
    for R_ in([(47.8,46),(46,48),(46,50.4),(48.4,52.6),(49,54.6),(47,56)],[(59.6,43.8),(60,42),(62.6,40.4),(64.4,38.6),(66.6,37.4)]): tube([(*mp(a,b),.016) for a,b in R_],.013,se)
    r=random.Random(8);mt=mat('mnt',(.72,.58,.40),.9,noise=5)
    for a0,b0,n in((44,42.6,9),(50,35.5,8),(59,53,12)):
        for k in range(n): x,y=mp(a0+(k*.75 if a0!=59 else r.uniform(-.6,.8)),b0+(r.uniform(-.4,.4) if a0!=59 else k*.55));h=r.uniform(.07,.15);cyl((x,y,.015+h/2),h*.75,h,mt,r2=.004,ol=.004,seg=7)
    for k in range(34): x,y=mp(r.uniform(42,58),r.uniform(52,57));cyl((x,y,.055),.032,.09,mat('fir2',(.14,.36,.24),.9,noise=2),r2=.002,ol=.003,seg=9)
    M={}
    for n,(a,b),kind in marks:
        x,y=mp(a,b);e=empty((x,y,.015));M[n]=e
        if kind=='city':
            for dx,h in((-.075,.10),(0,.15),(.075,.09)): box((dx,0,h/2),(.07,.07,h),mat('mud',(.88,.68,.44),.9,noise=2),e,ol=.004,bev=.004)
            sph((0,0,.16),.045,mat('tq',(.08,.56,.62),.22,spec=.8),e,ol=.004,seg=18)
        if kind=='tent': cyl((0,0,.05),.085,.10,mat('felt',(.62,.30,.18),.95),e,ol=.004,seg=22);cyl((0,0,.13),.095,.075,mat('roofy',(.62,.24,.16),.9),e,r2=.01,ol=.004,seg=22);cyl((0,0,.24),.006,.18,WD(),e,ol=0,seg=8);box((.055,0,.30),(.10,.006,.06),mat('seal',(.80,.10,.08),.3),e,ol=.003,bev=0)
        if kind=='gold':
            b0=cyl((0,0,-9),.032,.010,GO(),e,ol=.002,seg=18)
            for k in range(26): o=b0.copy();C.scene.collection.objects.link(o);q=r.uniform(0,6.28);d=.075*r.random()**.5;o.location=(d*math.cos(q),d*math.sin(q),.01+.10*(1-d/.08)*r.random()+.01);o.rotation_euler=(r.uniform(-.4,.4),r.uniform(-.4,.4),0)
    P=[]
    for (a,b),(c,d) in zip(route,route[1:]):
        n=max(2,int(math.hypot(c-a,d-b)*1.35))
        for k in range(n): u=k/n;P.append((a+(c-a)*u+.35*math.sin(u*math.pi)*(d-b)/12,b+(d-b)*u))
    P.append(route[-1]);DT=[];rd=mat('dash',(.78,.12,.10),.5)
    for i,(a,b) in enumerate(P[:-1]): x,y=mp(a,b);x2,y2=mp(*P[i+1]);DT.append(box(((x+x2)/2,(y+y2)/2,.022),(math.hypot(x2-x,y2-y)*.58,.022,.008),rd,ol=0,rot=(0,0,math.atan2(y2-y,x2-x)),bev=0))
    T_=None
    if tok: T_=empty((0,0,0));c,L,h=camel((0,0,0),0,.17);c.parent=T_
    area((-2.4,-2.6,3.4),(0,0,0),150,1.6,(1,.86,.62));area((2.6,2.0,2.6),(0,0,0),60,1.4,(.7,.84,1));s=C.scene
    def f(t):
        u,l,tg,z=camf(t);cam(l,tg,z*.80);n=u*len(DT)
        for i,o in enumerate(DT): o.hide_render=i>=n
        if T_:
            i=min(int(n),len(P)-2);q=min(1,n-i);x,y=mp(*P[i]);x2,y2=mp(*P[i+1]);T_.location=(x+(x2-x)*q,y+(y2-y)*q,.02+.012*abs(math.sin(t*10)));T_.rotation_euler=(0,0,0 if x2>=x else math.pi);walk(L,t,2.2)
    look.upgrade();return f,(0,dur)
BA_,ME_,BU,JU,BO=(44.4,33.4),(62.2,37.7),(64.4,39.8),(59.2,42.3),(49.0,55.0)
# ---------------- shots
def L01():   # king throws letter
    tent();k=king((-1.0,1.05,.42),.35);r=hero((1.25,-.30,0),-1.15);s=roll();cw((.35,-4.5,1.80),(.05,.5,1.24),42,(0,.4,1.2),4);look.upgrade()
    def f(t):
        u=R(t,.55,.95);w=SM(R(t,.0,.45));k.hand(0,(-.42,-.28,.34),rot=(-.6,.3,0));k.hand(1,(.40+.10*w-.05*u,-.10*(1-w)-.55*E3(R(t,.45,.65)),.45+.50*w-.25*u),rot=(-.6*w,0,0));C.view_layer.update();h=k.arm[1]['h'].matrix_world.translation
        a=V((h.x,h.y-.08,h.z+.08));b=V((.98,-.62,1.02));s.location=a if u<=0 else a.lerp(b,u)+V((0,0,.45*4*u*(1-u)*.5)) if u<1 else V((.98,-.62,max(.05,1.02-2.6*(t-.95)**2*4)));s.rotation_euler=(0,.4+u*9,u*4 if u<1 else 4)
        k.pose(look=(.8,-.3),lid=lid(t,.18,.18,2.6),brow=((-.05,-.36),(-.05,.36)),smile=-1.1,op=1.1 if 1.0<t<3.2 and int(t*7)%2 else .3,head=(.05,0,.10));hit=math.exp(-6*max(0,t-.95))*(t>.95)
        r.hand(0,(-.36,-.30,.40+.3*(t>.8)),rot=(-.5,.3,0));r.hand(1,(.36,-.30,.40+.3*(t>.8)),rot=(-.5,-.3,0));r.pose(look=(-.5,.5),lid=(0,0) if t>.8 else (.15,.15),brow=((.10,.2),(.10,-.2)),smile=-.7,head=(-.08-.22*hit,0,0),squash=1-.05*hit)
    return f,(0,g('h2','you',a='h1',d=3.8)+.2)
def L02():
    tent(2,throne=False);r=hero((0,0,0),0);k=king((-1.05,-1.05,0),2.55,1.5);cw((.18,-2.45,1.42),(.02,0,1.13),50,(0,-.4,1.1),2.2);look.upgrade()
    def f(t):
        q=g('h3',a='h2',d=1);gu=math.sin(math.pi*R(t,.45,.85));k.hand(1,(.40,-.3,.55),rot=(-.3,0,0),point=True);idle(k,0);k.pose(head=(.02,0,.03*math.sin(t*9)*(t>q)));idle(r);r.pose(look=(-.55,.45) if t>.3 else (0,-.1),lid=lid(t,0,0,1.5),brow=((.10,.30),(.10,-.30)),smile=-.7-.5*gu,head=(-.05+.08*gu,0,.012*math.sin(t*38)),ear=-.3,squash=1-.03*gu)
    return f,(0,g('h4',a='h2',d=3)+.1)
def L03():
    tent(3,throne=False);r=hero((0,0,0),0);r.bag.location=(0,-.5,9);b=empty((0,-.62,.95));m=mat('lth',(.46,.25,.12),.55,noise=8);box((0,0,0),(.40,.18,.32),m,b,ol=.009,bev=.035);box((0,-.02,-.17),(.34,.13,.02),mat('lthi',(.10,.05,.03),.9),b,ol=0,bev=0);mo=empty((0,-.7,.6));mw=mat('moth',(.80,.74,.62),.8);sph((0,0,0),(.016,.05,.016),mat('camd',(.52,.34,.18),.95),mo,ol=.002,seg=12);W=[]
    for sx in(-1,1): q=empty((0,0,0),mo);sph((.055*sx,0,0),(.055,.045,.004),mw,q,ol=.002,seg=14);W.append((q,sx))
    q0=g('h4','is' ,a='h4',d=3.6);cw((.05,-3.1,1.36),(0,0,1.0),52,(0,-.5,1.0),3);look.upgrade()
    def f(t):
        fl=SM(R(t,.6,1.0));sh=math.sin(t*16)*(1.1<t<2.3);b.rotation_euler=(.12,math.pi*fl*0+.12*sh,0);b.location=(0,-.60,1.0+.05*sh);C.view_layer.update()
        for i,sx in((0,-1),(1,1)): q=r.body.matrix_world.inverted()@V((sx*.24,-.54,b.location.z-.06));r.hand(i,q,rot=(-.8,.3*-sx,0))
        u=max(0,t-2.2);mo.location=(.10*math.sin(u*5)+.30*u*.5,-.74-.06*u,.80-.10*min(1,u*3)+.38*max(0,u-.25));mo.scale=(1 if u>0 else .001,)*3;mo.rotation_euler=(.9,0,.4*math.sin(u*4))
        for w,sx in W: w.rotation_euler=(0,sx*(.8*math.sin(t*40)),0)
        up=t>q0;r.pose(look=(0,-1) if t<2.5 else (min(1,.3*u),min(1,-.6+.7*u)),lid=lid(t,.0,.0,3.3),brow=((.08,.3),(.08,-.3)),smile=-.9,head=(.18 if t<2.4 else .18-.10*min(1,u*.6),0,.0))
    return f,(0,g('a1',a='h4',d=5.5)+.1)
def study(seed=2,e=1):
    world((.10,.08,.09),(.20,.13,.09),.6);r=random.Random(seed);plane((0,2.2,1.5),(12,7),mat('sw',(.40,.26,.17),.95,noise=2));plane((0,0,0),(14,10),mat('tfl',(.46,.30,.18),.9,noise=3),rot=(0,0,0));box((0,-.35,.76),(2.4,1.0,.07),WD(),ol=.012);counter(-.80,.72,2.4)
    for z in(1.5,2.1):
        box((-1.35,2.05,z),(1.3,.28,.05),WD(),ol=.008)
        for k in range(9): cyl((-1.9+.13*k,1.98,z+.06+.0*(k%2)),.05,.26,PAR(),rot=(math.pi/2,0,0),ol=.005,seg=16)
    box((1.25,2.14,1.75),(.95,.06,1.15),WD(),ol=.01);box((1.25,2.11,1.75),(.80,.05,1.0),mat('nw',(.07,.14,.32),.3,em=.7),ol=0,bev=0);sph((1.45,2.08,2.0),(.10,.02,.10),mat('moon',(1,.97,.84),em=2),ol=0,seg=18)
    cx,cy=.78,-.42;cyl((cx,cy,.83),.11,.03,mat('brass',(.93,.68,.24),.18,spec=.95),ol=.005);cyl((cx,cy,.94),.045,.22,mat('wax2',(.97,.92,.80),.5),ol=.005);fl=sph((cx,cy,1.12),(.030,.030,.065),mat('flame',(1,.62,.16),em=7),ol=0,seg=16);l=D.lights.new('c','POINT');l.energy=34*e;l.color=(1,.60,.28);l.shadow_soft_size=.08;o=D.objects.new('c',l);C.scene.collection.objects.link(o);o.location=(cx-.05,cy-.1,1.28);area((-2.4,-2.8,2.8),(0,0,1.1),85*e,1.6,(1,.78,.54));area((1.6,1.4,2.6),(0,.2,1.2),40*e,1,(.5,.68,1));cyl((-.86,-.45,.85),.05,.10,mat('inkp',(.12,.12,.20),.2),ol=.005)
    def fk(t): fl.scale=(1,1,1+.15*math.sin(t*15));l.energy=e*(34+4*math.sin(t*13)+2*math.sin(t*29))
    return fk
def quill():
    e=empty((0,0,0));tube([(0,0,0),(.02,0,.18),(.07,0,.38)],.006,mat('cream',(1,.92,.80),.75),e);o=mesh('q',[(.01,0,.10),(.065,0,.18),(.125,0,.36),(.09,0,.44),(.035,0,.30),(-.01,0,.18)],[(0,1,2,3,4,5)]);fin(o,mat('fea',(.96,.94,.90),.8),e,.003,False);return e
def page(loc,par=None,torn=False,w=.62,h=.46,seed=1):
    e=empty(loc,par);r=random.Random(seed);P=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]
    if torn: P=[(-w/2,-h/2+.02)]+[(-w/2+w*k/14,-h/2+r.uniform(-.0,.09)) for k in range(1,14)]+[(w/2,-h/2+.05),(w/2,h/2),(-w/2,h/2)]
    v=[(x,y,z) for z in(0,.008) for x,y in P];n=len(P);o=mesh('pg',v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]);fin(o,PAR(),e,.004,False)
    L=[]
    for k in range(7):
        ww=w*.80*r.uniform(.8,1)
        if torn and k>=6: continue
        L.append(box((w*.40-ww/2,h/2-.055-.055*k,.011),(ww,.012,.002),mat('ink',(.16,.10,.07),.8),e,ol=0,bev=0))
    return e,L
def L04():
    fk=study();r=hero((0,.28,.22),0);p,L=page((0,-.42,.80));q=quill();cw((-.35,-3.0,1.70),(.02,0,1.12),50,(0,-.2,1.2),3);look.upgrade()
    def f(t):
        fk(t);n=int(t*1.5)%7;x=.20-.40*((t*1.5)%1);y=-.42+.175-.055*n;C.view_layer.update();h=r.body.matrix_world.inverted()@V((x+.05,y-.02,.93));r.hand(1,h,rot=(-1.2,0,0));C.view_layer.update();w=r.arm[1]['h'].matrix_world.translation;q.location=(w.x-.04,w.y-.07,w.z-.09);q.rotation_euler=(-.25,.35+.15*math.sin(t*22),0);r.hand(0,(-.34,-.44,.42),rot=(-1.1,.3,0))
        for i,o in enumerate(L): o.hide_render=i>n
        r.pose(look=(.15-.3*((t*1.5)%1),-1) if t<4.2 else (0,0),lid=lid(t,.22,.22,1.7,4.1),brow=((.02,.08),(.02,-.08)),smile=.5,head=(.17 if t<4.2 else .04,0,.05*math.sin(t*1.5)))
    return f,(0,g('a2',a='a1',d=6)+.1)
def L05():
    d=g('a2','fort',a='a2',d=9);D_=g('a2','he',a='a2',d=7)
    def cf(t): u=SM(R(t,.8,D_*.8));x=-.95+.45*u;y=-1.45+2.75*u;return 0,(x+.25,y-1.35,1.45),(x+.20,y+.14,.05),39
    return mapset([BA_,BO],[('b',BA_,'city'),('v',BO,'tent')],cf,D_+.1)
def L06():   # king with a toy fort
    tent(4,throne=False);box((0,-.42,.52),(1.7,.8,.07),WD(),ol=.012);
    for x in(-.7,.7): box((x,-.42,.25),(.10,.5,.5),WD(),ol=.008)
    k=king((0,.35,.0),0,1.15);lg=mat('woodt',(.60,.36,.19),.38);F_=[];rr=random.Random(1)
    for i in range(13):
        for (x,y) in ((-.36+.06*i,-.66),): F_.append((cyl((x,y,.66),.028,.20,lg,r2=.026,ol=.004,seg=12),i))
        F_[-1][0].name='log'
    for sx in(-1,1):
        for j in range(5): F_.append((cyl((.36*sx,-.60+.075*j,.66),.028,.20,lg,ol=.004,seg=12),13+j))
        b=box((.36*sx,-.66,.72),(.15,.15,.32),lg,ol=.006,bev=.01);F_.append((b,18));c=cyl((.36*sx,-.66,.96),.13,.16,mat('roofy',(.62,.24,.16),.9),r2=.005,ol=.005,seg=4);F_.append((c,20))
    z0=[o.location.z for o,_ in F_];cw((.18,-3.1,1.60),(0,0,1.14),47,(0,-.4,1.0),3);look.upgrade()
    def f(t):
        for (o,i),z in zip(F_,z0): u=back(R(t,.15+.05*i,.40+.05*i));o.location.z=z+.9*(1-u);o.hide_render=u<=.02
        k.hand(0,(-.42,-.42,.62),rot=(-.6,.3,0));k.hand(1,(.42,-.42,.62),rot=(-.6,-.3,0));k.pose(look=(0,-.9) if t<2 else (0,0),lid=lid(t,.12,.12,1.8),brow=((.04,.05),(.04,-.05)),smile=1.0,head=(.12,0,.05*math.sin(t*2.4)))
    return f,(0,g('a3',a='a2',d=11)-g('a2','he',a='a2',d=7)+.2)
def L07():
    baghdad();w=mat('mah',(.36,.15,.08),.3,noise=3,spec=.6);e=empty((-.25,-.2,0));box((0,0,.30),(1.25,.75,.56),w,e,ol=.014,bev=.02);
    for x in(-.5,0,.5): box((x,-.385,.30),(.07,.03,.57),GO(),e,ol=.006,bev=.006)
    li=empty((0,.375,.58),e);cyl((0,-.375,0),.375,1.25,w,li,rot=(0,math.pi/2,0),ol=.014,seg=32);cut=box((0,-.375,-.2),(1.3,.8,.4),mat('chi',(.20,.09,.05),.9),li,ol=0,bev=0);coins((-.25,-.2,.52),.52,.24,230,5,.055);s=scroll(None,(0,0,0),.40,.5);st=empty((1.0,-.55,1.6));cyl((0,0,.10),.05,.22,WD(),st,ol=.006);cyl((0,0,-.03),.085,.06,mat('seal',(.80,.10,.08),.3),st,ol=.006);r=hero((1.55,.30,0),-.55);cw((.25,-4.3,1.65),(.35,0,.86),44,(0,-.3,.7),4);look.upgrade()
    def f(t):
        o=back(R(t,.1,.6),1.2);li.rotation_euler=(-1.75*o,0,0);cut.hide_render=True;hold(r,0,(-.36,-.42,.44),s,(-.06,-.10,.16),(.1,0,-.35));k=R(t,1.6,2.0);st.location=(1.12,-.72,1.75);st.scale=(.001,)*3;idle(r,1);r.pose(look=(-.8,-.5),lid=(0,0) if t<1.8 else lid(t,.1,.1,3),brow=((.10,.05),(.10,-.05)),smile=1,op=.8 if .5<t<1.6 else 0,head=(.05,0,-.12+.04*math.sin(t*3)))
    return f,(0,g('a4',a='a3',d=4.6)+.1)
def L08():
    d=g('a4','and',a='a4',d=4.6)
    def cf(t): u=SM(R(t,.5,d*.8));x=-.95+1.75*u;y=-1.45+.75*u;return .62*u,(x,y-1.45,1.35),(x+.05,y+.05,.05),42
    return mapset([BA_,ME_,BU,JU],[('b',BA_,'city'),('u',BU,'city'),('g',JU,'gold')],cf,d+.1)
def L09():
    baghdad();r=hero((-.1,-.5,0),0);s=scroll(None,(0,0,0),.46,.52);cw((.12,-3.2,1.28),(-.02,0,1.05),48,(0,-.7,1.1),3);look.upgrade()
    def f(t):
        u=back(R(t,.15,.55));hold(r,1,(.30,-.46,.30+.16*u),s,(-.26,-.10,.02),(.18,0,.03*math.sin(t*3)));r.hand(0,(-.30,-.46,.30+.16*u),rot=(-.4,.2,0));r.pose(look=(0,-.8) if t<1.8 else (0,0),lid=lid(t,.10,.10,1.7,4),brow=((.06,.10),(.06,-.10)) if t<3.4 else ((.10,.28),(.10,-.28)),smile=.8 if t<3.4 else -.3,op=.8 if t<1.6 and int(t*7)%2 else 0,head=(.08 if t<1.8 else 0,0,.05*math.sin(t*2)))
    return f,(0,g('b1',a='a4',d=9.5)-g('a4','and',a='a4',d=4.6)+.2)
def L10():
    desert();Q=[];
    for i,x in enumerate((1.7,.1,-1.5)): Q.append((camel((x,.5+.12*i,0),0,.92),x))
    r=hero((1.72,.5,1.12),1.35,s=.62);r2=Raccoon((-6.6,6.2,.25),1.45,.95,coat='tan');cw((.4,-5.2,1.35),(.15,.6,1.05),40,(0,.4,1.1),5);look.upgrade()
    def f(t):
        for i,((e,L,h),x) in enumerate(Q): e.location.x=x-.55+.26*t;e.location.z=.02*abs(math.sin(t*7.5+i));walk(L,t+.3*i,1.15);h.rotation_euler=(0,.08*math.sin(t*4+i),0)
        r.root.location=(1.72-.55+.26*t,.5,1.14+.02*abs(math.sin(t*7.5)));r.legs[0].rotation_euler=(-1.2,0,0);r.legs[1].rotation_euler=(-1.2,0,0);idle(r);r.pose(look=(0,0),lid=lid(t,.1,.1,2),smile=1,head=(0,.05*math.sin(t*3.7),-.45))
        r2.root.location=(-4.4+.30*t,3.6,.05+.06*abs(math.sin(t*9)));r2.legs[0].rotation_euler=(.6*math.sin(t*9),0,0);r2.legs[1].rotation_euler=(-.6*math.sin(t*9),0,0);r2.hand(1,(.45,-.1,.95+.06*math.sin(t*14)),rot=(0,0,0));idle(r2,0);r2.pose(op=.8,lid=(0,0),brow=((.08,.2),(.08,-.2)),head=(0,0,-.3))
    return f,(0,g('b2',a='b1',d=5.6)+.1)
def L11():
    fk=study(5);k=Raccoon((0,.26,.22),0,coat='green');beard(k,(.12,.09,.08),.7);furhat(k,(.20,.14,.12));
    for x,n in((-.62,7),(-.46,10),(-.54,5)): 
        for j in range(n): cyl((x,-.38-.10*(n%2),.80+.016*j),.065,.014,GO(),ol=.003,seg=22)
    coins((.44,-.46,.79),.24,.12,60,6,.05);p,L=page((0,-.56,.80),None,False,.46,.34);q=quill();cw((.40,-3.0,1.62),(0,0,1.14),50,(0,-.3,1.2),3);look.upgrade();w1=g('b2','watch',a='b2',d=4.5)
    def f(t):
        fk(t);wr=t<w1;x=.14-.28*((t*1.7)%1);C.view_layer.update();h=k.body.matrix_world.inverted()@V((x+.05,-.50,.95));hold(k,1,h if wr else (.36,-.36,.62),q,(-.04,-.07,-.09),(-.25,.35+.15*math.sin(t*22)*wr,0),hrot=(-1.2,0,0));k.hand(0,(-.40,-.40,.50),rot=(-1.0,.3,0))
        for i,o in enumerate(L): o.hide_render=i>int(t*1.7)
        k.pose(look=(0,-1) if wr else (.35*math.sin(t*2.5),0),lid=lid(t,.36,.36,2),brow=((-.03,-.26),(-.03,.26)),smile=1.35,head=(.15 if wr else .04,.02*math.sin(t*3),.07*math.sin(t*2)))
    return f,(0,g('b3',a='b2',d=7.2)-.5)
def L12():
    street_=0;world((.05,.09,.20),(.16,.20,.34),.6);sun((.8,.2,-.6),.55,(.6,.74,1));plane((0,6,0),(40,30),mat('rdn',(.50,.42,.34),.95,noise=2),rot=(0,0,0));mb=mat('mudn',(.46,.36,.30),.9,noise=2)
    for x in(-2.6,2.6): box((x,2.4,1.6),(3.0,.8,3.2),mb,ol=.02,bev=.02)
    box((0,2.4,3.0),(8,.8,.9),mb,ol=.02,bev=.02);box((0,2.9,1.2),(2.4,.1,2.6),mat('nw',(.07,.14,.32),.3),ol=0,bev=0)
    c=Raccoon((0,-.1,0),0,coat='tan');G=[]
    for sx in(-1,1): q=Raccoon((.92*sx,.05,0),-.5*sx,1.18,coat='red');h=empty((0,0,.56),q.head);lathe([(.41,-.02),(.40,.08),(.30,.24),(.08,.36),(0,.42)],mat('iron',(.50,.54,.57),.28,spec=.8),h,ol=.012);q.earL.scale=(.01,)*3;q.earR.scale=(.01,)*3;s=empty((0,0,0));cyl((0,0,0),.024,2.2,WD(),s,ol=.006);cyl((0,0,1.2),.055,.24,mat('iron'),s,r2=.002,ol=.005,seg=8);G.append((q,s,sx))
    area((-.2,-2.6,2.4),(0,0,.9),95,.8,(1,.70,.36));lz=empty((-1.75,1.9,1.9));cyl((0,0,0),.09,.22,mat('flame',(1,.62,.16),em=5),lz,ol=.008);cw((0,-3.9,1.40),(0,0,1.02),46,(0,-.2,1.1),4);look.upgrade()
    def f(t):
        u=E3(R(t,.28,.52));j=math.exp(-6*max(0,t-.5))*(t>.5)
        for q,s,sx in G: q.hand(0 if sx>0 else 1,(-.34*sx,-.44,.50),rot=(-.4,0,0));q.hand(1 if sx>0 else 0,(.34*sx,-.34,.34),rot=(-.4,0,0));q.pose(look=(-.5*sx,-.1),lid=(.30,.30),brow=((-.04,-.3),(-.04,.3)),smile=-.8,head=(.03,0,0));s.location=(.40*sx,-.62-.05*(sx>0),1.10);s.rotation_euler=(0,-(.05+.62*u)*sx+.03*j*math.sin(t*50),0)
        c.hand(0,(-.38,-.24,.42+.52*u),rot=(0,0,0));c.hand(1,(.38,-.24,.42+.52*u),rot=(0,0,0));c.pose(look=(.6*math.sin(t*6),0),lid=(0,0),brow=((.11,.28),(.11,-.28)),smile=-1,op=1.1 if u>.5 else 0,head=(-.05*u,0,0),squash=1-.07*j)
    return f,(0,2.6)
def L13():
    world((.42,.62,.82),(1,.86,.64),.9);plane((0,1.9,1.6),(14,8),mat('wlB',(.82,.66,.46),.95,noise=2));plane((0,0,0),(14,10),mat('tile',(.86,.72,.50),.6,noise=3),rot=(0,0,0));sun((.75,.35,.4),2.6,(1,.88,.68));area((-2.2,-3,2.6),(0,0,1),90,1.6,(1,.86,.66));box((-.62,.45,.24),(.95,.75,.48),WD(),ol=.012,bev=.02);r=hero((-.62,.30,.36),.18);r.legs[0].rotation_euler=(-1.15,0,0);r.legs[1].rotation_euler=(-1.15,0,0);T_=[];ch=mat('chalk',(.36,.20,.12),.9);rr=random.Random(2)
    for i in range(28):
        g5,k=divmod(i,5);x=.30+.52*(g5%3)+(.082*k if k<4 else .125);z=2.05-.52*(g5//3);o=box((x,1.86,z),(.030,.02,.34 if k<4 else .44),ch,ol=0,rot=(0,rr.uniform(-.07,.07) if k<4 else 1.05,0),bev=.004);T_.append(o)
    tn,tw2,te,nb=[g('b4',w,a='b4',d=x) for w,x in(('ten',1.6),('twenty.',2.6),('twenty-eight',3.4),('nobody',4.6))];cw((.35,-3.9,1.55),(.22,.3,1.18),44,(-.5,.0,1.2),5);look.upgrade()
    def f(t):
        n=10*R(t,tn-.3,tn+.3)+10*R(t,tw2-.1,tw2+.35)+8*R(t,te-.1,te+.5)
        for i,o in enumerate(T_): o.hide_render=i>=n
        r.hand(0,(-.18,-.38,.62),rot=(-.5,.4,0));r.hand(1,(.34,-.36,.16+.03*abs(math.sin(t*7))),rot=(-1.1,0,0));s=t>te;r.pose(look=(.8,.3) if t<nb else (0,-.4),lid=lid(t,.28,.28,1.1,3) if not s else (.45,.45),brow=((.02,.25),(.02,-.25)),smile=-.7,head=(.06,.10,.0+.05*math.sin(t*1.4)),ear=-.2*s)
    return f,(0,g('b5',a='b4',d=5.6)+.1)
def L14():
    winter();r=hero((-.35,-.55,0),0);c,L,h=camel((1.35,.35,0),-2.0,.95);cw((.15,-4.6,1.45),(.25,0,1.02),44,(-.2,-.5,1.1),4.5);look.upgrade();w=g('b5','keep',a='b5',d=2.8)
    def f(t):
        u=SM(R(t,w-.1,w+1.9));q=t<w;r.root.rotation_euler=(0,0,(0 if q else 0)+0);r.root.location=(-.35-.0*u,-.55-1.5*u,.05*abs(math.sin((t-w)*8))*(t>w));r.legs[0].rotation_euler=(.6*math.sin((t-w)*8)*(t>w),0,0);r.legs[1].rotation_euler=(-.6*math.sin((t-w)*8)*(t>w),0,0);h.rotation_euler=(0,.10*math.sin(t*2),0);r.hand(1,(.36,-.30,.28),rot=(-.6,-.3,0));r.hand(0,(-.36,-.30,.36),rot=(-.6,.3,0));r.pose(look=(.7*math.sin(t*2.2),.4) if q else (0,0),lid=lid(t,.1,.1,1.4),brow=((.05,.28),(.05,-.28)) if q else ((-.02,-.2),(-.02,.2)),smile=-.5 if q else .2,head=(-.04 if q else .06,0,.10*math.sin(t*2.2)*q))
    return f,(0,g('c1',a='b5',d=4.8)+.1)
def L15():
    winter();r=Raccoon((0,-.35,0),0);scarf(r);B=beard(r,ice=True);br=g('c1','block',a='c1',d=5.2);cw((.0,-3.0,1.30),(0,0,1.06),48,(0,-.7,1.1),3);look.upgrade()
    def f(t):
        u=back(R(t,br-.3,br+.05));
        for o in B: o.scale=(max(u,.001),)*3
        q=t<br-.5;r.root.location=(-.7*(1-SM(R(t,0,br-.6))),-.35,.05*abs(math.sin(t*8))*q);s=.02*math.sin(t*46);r.legs[0].rotation_euler=(.5*math.sin(t*8)*q,0,0);r.legs[1].rotation_euler=(-.5*math.sin(t*8)*q,0,0);r.hand(0,(-.30,-.34,.40),rot=(-.5,.9,0));r.hand(1,(.30,-.34,.40),rot=(-.5,-.9,0));r.pose(look=(.2,.1) if q else (0,-1),lid=lid(t,.25,.25,1) if q else (0,0),brow=((.02,.2),(.02,-.2)) if q else ((.11,.1),(.11,-.1)),smile=-.6,head=(.05,s,s*.6))
    return f,(0,g('c2',a='c1',d=7)+.1)
def L16():
    winter(False);rr=random.Random(4)
    for k in range(16): x,y=rr.uniform(-9,9),rr.uniform(7,15);h=rr.uniform(1.6,3.2);cyl((x,y,h/2),.22*h,h,mat('firs',(.40,.54,.54),.9,noise=3),r2=.01,ol=.02,seg=12)
    c,L,h=camel((0,.1,0),0,1.1,False);r=Raccoon((.02,.06,1.36),.95,.74);cols=[(.72,.16,.14),(.16,.42,.46),(.93,.72,.28),(.40,.26,.44),(.86,.82,.72)]
    for i,cc in enumerate(cols): tor((0,.0,.06+.115*i),.42-.045*i,.115,mat(f'ly{i}',cc,.95,noise=10),r.body,scale=(1.12,1.0,1),ol=.010)
    furhat(r,s=1.1);tor((0,.0,.70),.34,.13,mat('scf',(.86,.22,.16),.8),r.body,scale=(1.1,1,1),ol=.01);cw((1.0,-4.6,1.55),(.12,0,1.42),44,(0,-.2,1.6),4.5);look.upgrade();mv=g('c2','he',1,a='c2',d=3.4)
    for a in r.arm:
        for q in(a['u'],a['l'],a['e']): q.hide_render=True
    def f(t):
        b=math.sin(t*4.2);c.location.z=.02*abs(b);walk(L,t,.9,.20);h.rotation_euler=(0,.07*b,.0);tp=.16*math.sin(t*2.1)+(.10*math.sin(t*20)*(t>mv));r.root.location.z=1.36+.03*abs(b);r.root.rotation_euler=(0,tp*.6,.95)
        r.hand(0,(-.56,-.05,.50),rot=(0,-1.3,0));r.hand(1,(.56,-.05,.50),rot=(0,1.3,0));r.pose(look=(.9*math.sin(t*3),0) if t>mv else (0,.2),lid=lid(t,.0,.0,1.5),brow=((.08,.2),(.08,-.2)),smile=-.6,head=(0,0,.0))
    return f,(0,g('c3',a='c2',d=5.2)+.1)
def campset(fp=(0,-1.0,0)):
    nighttent();fl=fire(fp);r=hero((-1.05,-.30,0),.62,True);a=Raccoon((.62,.02,0),-.22,1.05,coat='navy');furhat(a,(.52,.40,.30));beard(a,(.52,.30,.14),.8);b=Raccoon((1.62,-.42,0),-.75,1.0,coat='green');furhat(b,(.24,.18,.16));area((-1.5,-3.2,2.4),(0,-.4,.9),70,1.4,(1,.72,.44));area((3,-2,2.6),(0,0,1),40,1.4,(.5,.68,1));return fl,r,a,b
def L17():
    fl,r,a,b=campset();s=roll();cw((-.1,-4.5,1.45),(.10,-.1,.98),44,(-.5,-.4,1.1),4.5);look.upgrade()
    def f(t):
        fl(t);w=.05*math.sin(t*8);hold(r,1,(.34,-.44,.58+w),s,(0,-.07,.06),(.2,.2,0));r.hand(0,(-.36,-.30,.36),rot=(-.6,.3,0));r.pose(look=(.6,.1),lid=lid(t,.03,.03,2.2,5),brow=((.09,.30),(.09,-.30)),smile=-.6,op=.8 if int(t*6)%2 else .25,head=(.02,0,.05*math.sin(t*3)))
        for q,p in((a,0),(b,1.3)): idle(q);q.pose(look=(-.6,-.1),lid=lid(t+p,.22,.22,2.6),brow=((.02,0),(.02,0)),smile=.3,head=(.03,0,.04*math.sin(t*1.5+p)))
    return f,(0,g('c4',a='c3',d=7.4)+.05)
def L18():
    fl,r,a,b=campset();cw((.55,-3.3,1.42),(.72,-.05,1.05),46,(.7,-.3,1.1),3.5);look.upgrade();w=g('c4','he',a='c4',d=2)
    def f(t):
        fl(t);idle(r);r.pose(look=(.6,0),lid=(.2,.2),smile=-.8,brow=((.05,.3),(.05,-.3)))
        for q,p in((a,0),(b,1.0)): sh=abs(math.sin(t*9+p))*(t>.5);q.hand(0,(-.36,-.38,.34),rot=(-.8,.5,0));q.hand(1,(.40,-.36,.48+.14*math.sin(t*5+p)),rot=(-.2,.3,.4*math.sin(t*5+p)));q.pose(look=(-.5,0),lid=(1,1) if sh>.4 and t>.7 else (.42,.42),brow=((.06,.05),(.06,-.05)),smile=1.4,op=.9 if sh>.3 else 0,head=(-.08*sh,0,.06*math.sin(t*3+p)),squash=1-.03*sh)
    return f,(0,g('d1',a='c4',d=3.1)+.1)
def meadowcamp(crowd=True):
    meadow(5,True);rr=random.Random(4)
    for x,y,s in((-3.4,6,1.1),(3.6,6.6,1.1),(-7,10,1),(7.4,10,1)): m=mat('feltd',(.82,.68,.48),.9,noise=3);cyl((x,y,.62*s),1.35*s,1.24*s,m,ol=.02,seg=44);cyl((x,y,1.60*s),1.45*s,.8*s,mat('roofy',(.62,.24,.16),.9,noise=3),r2=.18*s,ol=.02,seg=44);box((x,y-1.34*s,.5*s),(.7*s,.08,1.0*s),mat('drd',(.24,.14,.10),.8),ol=.012,bev=.02)
    Q=[]
    if crowd:
        for i,(x,y,c) in enumerate(((-2.5,1.9,'green'),(-1.5,2.4,'red'),(-.5,2.6,'tan'),(.6,2.6,'navy'),(1.6,2.4,'teal'),(2.6,1.9,'green'))): q=Raccoon((x,y,0),-.12*x,.95,coat=c);furhat(q,[(.36,.22,.13),(.52,.40,.30),(.24,.18,.16)][i%3]);idle(q);Q.append(q)
    return Q
def L19():
    Q=meadowcamp();k=king((-.95,.25,0),.30,1.22);r=hero((1.05,-.15,0),-.35);sv=mat('silv',(.88,.90,.94),.18,spec=.95);rr=random.Random(7);O=[]
    for i in range(46): o=cyl((0,0,-9),.045,.012,sv,ol=.003,seg=18);O.append((o,rr.uniform(.35,3.6),rr.uniform(-.75,.75),rr.uniform(-.55,.35),rr.uniform(.8,1.25),rr.uniform(3,9)))
    cw((.1,-4.7,1.55),(.05,.2,1.12),42,(0,0,1.1),5);look.upgrade()
    def f(t):
        sw=math.sin(t*5.2);k.hand(1,(.42,-.44-.10*sw,.70+.22*sw),rot=(-.4-.5*sw,0,0));k.hand(0,(-.40,-.34,.40),rot=(-.6,.3,0));k.pose(look=(.7,0),lid=lid(t,.1,.1,2),brow=((.06,.05),(.06,-.05)),smile=1.4,op=.8 if int(t*5)%2 else 0,head=(-.04,0,.08*sw))
        for o,t0,dx,dy,T1,w in O:
            u=(t-t0)/T1
            if 0<=u<=1: o.location=(-.45+(1.45+dx)*u,-.25+dy*u,1.25+1.5*u-2.7*u*u);o.rotation_euler=(w*t,w*.7*t,0)
            elif u>1: o.location=(1.0+dx,-.25+dy,.02);o.rotation_euler=(0,0,0)
            else: o.location=(0,0,-9)
        r.hand(0,(-.40,-.26,.74),rot=(-.2,-.3,0));r.hand(1,(.40,-.26,.74),rot=(-.2,.3,0));r.pose(look=(0,.8),lid=lid(t,.0,.0,1.5),brow=((.09,.05),(.09,-.05)),smile=1.1,op=.7,head=(-.10,.04*math.sin(t*3),0))
        for i,q in enumerate(Q): q.root.location.z=.06*abs(math.sin(t*5+i));q.hand(i%2,((-.42,.42)[i%2],-.1,.92),rot=(0,0,0));q.pose(smile=1.2,lid=(.1,.1),head=(0,0,.05*math.sin(t*4+i)))
    return f,(0,g('d1','and',a='d1',d=5.4)+.1)
def L20():
    Q=meadowcamp();k=king((-1.15,.45,0),.45,1.22);r=hero((.45,-.55,0),0);s=scroll(None,(0,0,0),.50,.60);cw((.75,-3.9,1.45),(-.05,.2,1.14),44,(.3,-.7,1.2),4);look.upgrade();e=g('d1','every',a='d1',d=9.6)-g('d1','and',a='d1',d=5.4)
    def f(t):
        hold(r,1,(.31,-.48,.44),s,(-.27,-.09,-.06),(.16,0,.02*math.sin(t*3)));r.hand(0,(-.31,-.48,.44),rot=(-.4,.2,0));x=(t*.8)%1;r.pose(look=(.5-x,-.7),lid=lid(t,.12,.12,1.6,3.8),brow=((.04,.05),(.04,-.05)),smile=.3,op=.95 if int(t*7)%2 else .3,head=(.05,0,.05-.10*x))
        idle(k);k.pose(look=(.6,-.1),lid=lid(t,.12,.12,2.4),brow=((.05,0),(.05,0)) if t<e else ((.08,-.2),(.02,.1)),smile=.9,head=(.02,0,.05*math.sin(t*1.7)))
        for i,q in enumerate(Q): q.pose(look=(0,-.1),smile=.4,lid=lid(t+i*.5,.12,.12,1.5,3.5),head=(.02,0,.03*math.sin(t*2+i)))
    return f,(0,g('d2',a='d1',d=10.6)-g('d1','and',a='d1',d=5.4)+.1)
def L21():
    nighttent(True);r=hero((-1.6,-1.2,0),math.pi-.4);area((-2.5,-3.4,2.2),(-.5,0,.8),55,1.4,(.62,.76,1));cw((-.9,-5.0,1.25),(.25,.9,1.20),36,(0,.5,1),5);look.upgrade()
    def f(t):
        u=t/3.4;r.root.location=(-1.35+1.75*u,-1.5+2.0*u,.05*abs(math.sin(t*6.5)));r.root.rotation_euler=(0,0,math.pi-.55);r.legs[0].rotation_euler=(.55*math.sin(t*6.5),0,0);r.legs[1].rotation_euler=(-.55*math.sin(t*6.5),0,0);r.hand(0,(-.38,-.18,.24),rot=(0,2,0));r.hand(1,(.38,-.18,.24),rot=(0,-2,0));r.pose(head=(.06,0,.05*math.sin(t*3)))
    return f,(0,g('d3',a='d2',d=3.1)+.1)
def L22():
    tent();k=king((-1.0,.95,.40),.42,1.40);r=hero((1.0,-.45,0),-1.0,s=.92);cw((1.75,-3.8,1.40),(-.12,.45,1.28),39,(0,.1,1.2),4.5);look.upgrade();w=g('d3','he',a='d3',d=1.8)
    def f(t):
        u=SM(R(t,0,.8));k.hand(1,(.42,-.50*u-.1,.50),rot=(-1.2,0,0),point=True);k.hand(0,(-.42,-.34,.34),rot=(-.6,.3,0));m=t<w;k.pose(look=(.6,-.4),lid=lid(t,.26,.26,3),brow=((-.05,-.36),(-.05,.36)),smile=-1.1,op=1.1 if m and int(t*7)%2 else 0,head=(.12*u,0,.12));r.hand(0,(-.32,-.40,.46+.06*math.sin(t*6)*(not m)),rot=(-.3,-.7,0));r.hand(1,(.32,-.40,.46-.06*math.sin(t*6)*(not m)),rot=(-.3,.7,0));r.pose(look=(-.4,.7),lid=lid(t,.05,.05,1.9,4),brow=((.08,.32),(.08,-.32)),smile=-.7,op=0 if m or not int(t*6)%2 else .8,head=(-.10,0,.06*math.sin(t*4)*(not m)),ear=-.3)
    return f,(0,g('d4',a='d3',d=5.9)+.1)
def L23():
    tent(6,throne=False);k=king((0,.1,.0),0,1.3);area((0,-1.6,.55),(0,0,1.5),30,.7,(1,.50,.20));cw((.10,-2.55,1.18),(0,0,1.47),46,(0,-.5,1.5),2.4);look.upgrade();w=g('d4','i',1,a='d4',d=3.4)
    def f(t):
        u=SM(R(t,w-.2,w+.4));k.root.location.y=.1-.42*u;k.hand(1,(.30*(1-.4*u),-.44-.12*u,.40+.16*u),rot=(.6*u-.6,0,0),point=u>.3);k.hand(0,(-.42,-.32,.40),rot=(-.6,.3,0));k.pose(look=(.7 if t<1.6 else -.6,-.1) if t<w-.3 else (0,-.1),lid=lid(t,.28,.28,1.7,4.6),brow=((-.05,-.36),(-.05,.36)),smile=-1.0,op=.9 if int(t*6)%2 else .25,head=(.08+.06*u,0,.05*math.sin(t*2)*(1-u)))
    return f,(0,g('d5',a='d4',d=5.8)+.1)
def L24():
    nighttent(True);r=hero((-.35,-1.2,0),0);area((-2.0,-3.6,2.0),(-.3,-1,1),70,1.2,(.62,.76,1));cw((-.25,-3.9,1.22),(-.1,-.7,1.06),46,(-.3,-1.6,1.1),2.8);look.upgrade();w=g('d5','terrified',a='d5',d=4.4)
    def f(t):
        u=SM(R(t,0,2.2));r.root.location=(-.0-.35*u,.4-1.6*u,.05*abs(math.sin(t*7))*(u<1));r.legs[0].rotation_euler=(.5*math.sin(t*7)*(u<1),0,0);r.legs[1].rotation_euler=(-.5*math.sin(t*7)*(u<1),0,0);s=.018*math.sin(t*50)*(t>2.2);z=t>w-.1;r.hand(0,(-.20,-.44,.62 if u>=1 else .30),rot=(-.6,.6,0));r.hand(1,(.20,-.44,.62 if u>=1 else .30),rot=(-.6,-.6,0));r.pose(look=(0,-.2) if not z else (0,0),lid=(0,0) if t>2.6 else (.3,.3),brow=((.10,.34),(.10,-.34)),smile=-1.1,head=(.06,s,s),ear=-.35)
    return f,(0,g('e1',a='d5',d=5.8)+.1)
def L25():
    tent(7);k=king((-1.0,1.02,.42),.30,1.30);r=hero((1.15,.1,0),-.9);r2=Raccoon((2.1,.9,0),-.8,1.0,coat='navy');furhat(r2,(.52,.40,.30));cw((-.4,-4.6,1.65),(.10,.55,1.24),42,(-.4,.4,1.2),5);look.upgrade()
    def f(t):
        wk=math.sin(t*1.55);dr=math.cos(t*1.55);k.root.location=(-.75+.62*wk,.10,.05*abs(math.sin(t*8)));k.root.rotation_euler=(0,0,(.75 if dr>0 else -.75)*min(1,abs(dr)*3));k.legs[0].rotation_euler=(.5*math.sin(t*8),0,0);k.legs[1].rotation_euler=(-.5*math.sin(t*8),0,0)
        k.hand(1,(.16,-.48,.60),rot=(-.3,-.8,0),point=t>2.6);k.hand(0,(-.42,-.34,.34),rot=(-.6,.3,0));sm=t>2.4;k.pose(look=(.7,-.2),lid=lid(t,.34,.34,1.6),brow=((.07,-.2),(-.03,.25)),smile=-.2 if not sm else .9,head=(.08,0,.05*math.sin(t*4)));idle(r);r.pose(look=(-.6+.4*wk,.4),lid=lid(t,.08,.08,2.2),brow=((.07,.28),(.07,-.28)),smile=-.5,head=(-.05,0,0));idle(r2);r2.pose(look=(-.6+.4*wk,.3),lid=(.1,.1),smile=-.4,brow=((.06,.2),(.06,-.2)))
    return f,(0,g('e1','say',a='e1',d=4)+.05)
def L26():   # board with little figures
    tent(8,throne=False);box((0,-.2,.62),(3.0,1.35,.08),mat('tbl',(.14,.36,.36),.5,noise=3),ol=.012,bev=.02);wd=mat('pine',(.88,.68,.42),.55,noise=8)
    def pawn(x,y,c,s=1): e=empty((x,y,.66));e.scale=(s,)*3;m=mat('pw'+c,dict(p=(.48,.34,.70),o=(1,.58,.06),n=(.16,.26,.44),r=(.86,.22,.16),w=(.88,.68,.42))[c],.4,spec=.5);lathe([(0,0),(.095,0),(.10,.03),(.06,.08),(.05,.16),(.0,.18)],m,e,ol=.005,seg=28);sph((0,0,.23),.072,m,e,ol=.005,seg=22);return e
    K=pawn(-.95,-.05,'p',1.25);cyl((0,0,.33),.06,.06,GO(),K,r2=.07,ol=.004,seg=7);M_=[pawn(-.60,-.25,'o'),pawn(-.60,.10,'n')];V_=[pawn(.92,-.42+.24*i,'w',.72) for i in range(4)];W_=[pawn(1.18,.30,'r'),pawn(1.22,-.62,'r')];bag=empty((0,0,0));old=set(D.objects);coins((0,0,0),.10,.07,20,3,.03)
    for o in [q for q in D.objects if q not in old and q.location.z>-5]: o.parent=bag
    h=Raccoon((0,1.0,.05),0,1.25,coat='purple');furhat(h,(.92,.88,.80),GO());beard(h);cw((.12,-3.0,1.95),(.05,0,1.08),44,(0,-.2,.8),4);look.upgrade();a='e1';t0=g('e1','say',a='e1',d=4);mo=g('e1','help',a='e1',d=6)-t0;be=g('e1','betray',a='e1',d=9.4)-t0
    def f(t):
        u=SM(R(t,.7,mo+.6));v=SM(R(t,be-.1,be+.6))
        for i,m in enumerate(M_): m.location=(-.60+.82*u-.25*v,(-.25,.10)[i]+(-.62 if i==0 else -.62)*v,.66+.05*abs(math.sin(t*10+i))*((0<u<1) or (0<v<1)))
        bag.location=(-.45+.82*u-.25*v,-.12-.62*v,.70)
        for i,w in enumerate(V_): w.rotation_euler=(0,.10*math.sin(t*14+i)*(v>0),0);w.location.z=.66
        for i,w in enumerate(W_): w.location.x=(1.18,1.22)[i]-.10*v
        h.hand(1,(.10+.1*u,-.50,.66),rot=(-.9,-.3,0),point=True);h.hand(0,(-.42,-.36,.50),rot=(-.6,.3,0));h.pose(look=(.3*u,-1) if t<be+1.3 else (0,0),lid=lid(t,.25,.25,2,5),brow=((.05,-.15),(0,.2)) if t<be else ((-.04,-.34),(-.04,.34)),smile=.2 if t<be else -.9,op=.8 if int(t*6)%2 and t<be+2.5 else .2,head=(.14,0,.06*math.sin(t*1.6)))
    return f,(0,g('e2',a='e1',d=13.3)-t0+.1)
def L27():
    tent(9,throne=False);r=hero((0,0,0),0);a=Raccoon((-.95,.95,0),.18,coat='navy');furhat(a,(.52,.40,.30));beard(a,(.52,.30,.14),.8);b=Raccoon((.98,.90,0),-.18,coat='green');furhat(b,(.24,.18,.16));cw((.0,-2.75,1.32),(0,0,1.12),46,(0,-.4,1.15),2.6);look.upgrade();w=g('e2','bad',a='e2',d=3.2)
    def f(t):
        s=t<w-.5;idle(r);r.pose(look=(.95*math.sin(t*3.6),0) if s else (0,.1),lid=lid(t,.0,.0,1.2) if s else ((1,1) if t<w-.15 else (.18,.18)),brow=((.09,.30),(.09,-.30)) if s else ((.02,.0),(.02,.0)),smile=-.5 if s else -.1,op=.7 if w<t<w+.25 or w+.35<t<w+.6 else 0,head=(-.02,0,.05*math.sin(t*3.6)*s))
        for q,p in((a,0),(b,.4)): q.hand(0,(-.30,-.36,.44),rot=(-.6,.6,0));q.hand(1,(.30,-.36,.44),rot=(-.6,-.6,0));x=t>w+.3;q.pose(look=((.6,-.6)[p>0],0),lid=(0,0) if x else (.15,.15),brow=((.11,.25),(.11,-.25)),smile=-.9,op=1 if x else 0,head=(.02,.015*math.sin(t*40)*(not x),0))
    return f,(0,g('e3',a='e2',d=4.4)+.05)
def L28():
    tent(10);k=king((-1.0,1.05,.42),.25,1.30);a=Raccoon((.62,-.25,0),-.10,1.02,coat='navy');furhat(a,(.52,.40,.30));beard(a,(.52,.30,.14),.8);b=Raccoon((1.55,-.05,0),-.30,1.0,coat='green');furhat(b,(.24,.18,.16));cw((.55,-3.9,1.5),(.45,.2,1.22),42,(.9,-.3,1.1),4);look.upgrade()
    def f(t):
        u=E3(R(t,.35,.65));k.hand(0,(-.42,-.34,.34),rot=(-.6,.3,0));k.hand(1,(.42,-.34,.34),rot=(-.6,-.3,0));k.pose(look=(.6,-.2),lid=(.05,.05),brow=((.10,-.05),(.10,.05)),smile=0,head=(0,0,.12));a.hand(1,(.12,-.46,.36+.55*u),rot=(1.2*u-.4,-.5,0));idle(a,0);a.pose(look=(0,-.6),lid=(1,1) if u>.6 else (.1,.1),brow=((.02,.34),(.02,-.34)),smile=-1,head=(.16*u,.05*math.sin(t*6)*u,0));b.hand(0,(-.42,-.2,.30+.62*u),rot=(0,-.2,0));b.hand(1,(.42,-.2,.30+.62*u),rot=(0,.2,0));b.pose(look=(-.6,0),lid=(0,0),brow=((.11,.3),(.11,-.3)),smile=-1.1,op=1*u,head=(-.05,0,.10*math.sin(t*5)))
    return f,(0,g('e4',a='e3',d=3)+.05)
def L29():
    tent(11,throne=False);k=king((-.48,.25,0),.16,1.28);r=hero((.62,-.18,0),-.16);md=empty((0,0,0));cyl((0,0,0),.10,.02,GO(),md,rot=(math.pi/2,0,0),ol=.006,seg=30);sph((0,-.012,0),(.05,.012,.05),mat('gem',(.9,.12,.12),.12,spec=.9),md,ol=.004,seg=16);rb=[tube([(-.10,.02,.24),(-.05,0,.10),(0,0,.0)],.018,mat('seal',(.80,.10,.08),.3),md),tube([(.10,.02,.24),(.05,0,.10),(0,0,0)],.018,mat('seal'),md)];cw((.02,-3.5,1.45),(.04,0,1.18),46,(.3,-.3,1.2),3.4);look.upgrade();w=g('e4','truthful',a='e4',d=6)
    def f(t):
        l=abs(math.sin(t*8))*(t<2.2);u=back(R(t,w-.35,w+.1),1.2);k.hand(1,(.52,-.20,.52),rot=(-.2,1.2,0));k.hand(0,(-.42,-.30,.40+.10*l),rot=(-.6,.3,0));k.pose(look=(.6,-.5),lid=(1,1) if l>.45 and t<2 else (.2,.2),brow=((.08,.05),(.08,-.05)),smile=1.5,op=1.2 if l>.3 else 0,head=(-.10*l+.02,0,.14),squash=1-.03*l);C.view_layer.update();b=r.body.matrix_world@V((0,-.36,.42));md.location=(b.x,b.y-.01,b.z+.9*(1-u));md.scale=(max(u,.001),)*3;idle(r);r.pose(look=(-.6,.5) if t<w-.4 else (0,0),lid=lid(t,.02,.02,1.5) if t<w else (.15,.15),brow=((.09,.12),(.09,-.12)),smile=-.1+1.2*SM(R(t,1.8,2.8)),head=(-.03,0,.05*math.sin(t*2)))
    return f,(0,g('f1',a='e4',d=8.2)+.1)
def L30():
    river();b=boat((-3.0,5.2,-.18),1.05);b2=boat((3.4,10.5,-.15),.95);V3=[]
    for i,(x,c,hr) in enumerate(((-1.0,'green',(.86,.62,.26)),(.1,'red',(.72,.34,.14)),(1.1,'navy',(.90,.78,.48)))): q=viking((x,0,.36),0,c,hr,.72,False);q.root.parent=b;V3.append(q);idle(q)
    r=hero((1.55,-.9,0),.0);p,L=page((0,0,0),None,False,.36,.30);cw((.4,-4.6,1.55),(.25,1.0,1.18),38,(1.0,-.5,1.1),5);look.upgrade();w=g('f1','and',a='f1',d=4.6)
    def f(t):
        u=SM(R(t,0,8.5));b.location=(-4.6+3.6*u,5.6-1.4*u,-.18+.035*math.sin(t*2.2));b.rotation_euler=(.02*math.sin(t*1.8),.015*math.sin(t*2.1),0);b2.location.z=-.15+.03*math.sin(t*2);b2.location.x=4.6-.10*t
        for i,q in enumerate(V3): q.pose(look=(.5,0),lid=(.2,.2),smile=.4,head=(0,0,.10*math.sin(t+i)))
        s=t>w+.6;hold(r,0,(-.22,-.44,.42),p,(.10,-.12,.04),(1.15,0,.1));r.hand(1,(.20,-.50,.46+.02*math.sin(t*18)*(not s)),rot=(-1,-.2,0));r.root.rotation_euler=(0,0,-.35*0);r.pose(look=(.0,-1) if not s else (-1,.5),lid=lid(t,.25,.25,2.2) if not s else (0,0),brow=((.02,.2),(.02,-.2)) if not s else ((.11,.1),(.11,-.1)),smile=-.4 if not s else 0,op=.8 if s else 0,head=(.14,0,0) if not s else (-.02,0,-.42*SM(R(t,w+.6,w+.9))))
    return f,(0,g('f2',a='f1',d=9.8)+.1)
def trio(gear=True):
    river();b=boat((.3,5.0,-.18),1.1);Q=[viking((-1.15,-.1,0),.12,'green',(.86,.62,.26),1.10,gear),viking((0,.15,0),0,'red',(.72,.34,.14),1.24,gear),viking((1.18,-.1,0),-.12,'navy',(.90,.78,.48),1.12,gear)];return b,Q
def L31():
    b,Q=trio();A=[axe() for _ in Q];cw((.0,-4.6,1.05),(0,0,1.28),44,(0,-.2,1.3),5);look.upgrade();V_=g('f2','vikings',a='f2',d=6.4)
    def f(t):
        for i,(q,a) in enumerate(zip(Q,A)): s=back(R(t,.25*i,.25*i+.3));up=E3(R(t,V_-.15,V_+.1));hold(q,1,(.42,-.34,.44+.30*up),a,(.02,-.07,.10),(.1,.12+.2*up,0));q.hand(0,(-.40,-.26,.30),rot=(-.5,.6,0));q.pose(look=(0,-.05),lid=lid(t+i*.4,.30,.30,2.2,4.6),brow=((-.04,-.30),(-.04,.30)),smile=-.3 if not up else .7,op=1.1*up if t<V_+.9 else 0,head=(.02-.05*up,0,.05*math.sin(t*1.6+i)),squash=.86+.14*s)
        b.location.z=-.18+.03*math.sin(t*2)
    return f,(0,g('f3',a='f2',d=7.8)+.1)
def L32():
    river();r=hero((0,.25,0),0);lf=mat('leaf',(.20,.52,.24),.8,noise=4);rr=random.Random(4)
    for k in range(26): sph((rr.uniform(-1.6,1.6),-.42+rr.uniform(-.16,.12),rr.uniform(.05,.62)),rr.uniform(.16,.27),lf if k%2 else mat('leaf2',(.28,.60,.28),.8,noise=4),ol=.010,seg=20)
    p,L=page((0,0,0),None,False,.40,.32);q=quill();cw((.12,-3.1,1.32),(0,0,1.12),48,(0,0,1.2),3);look.upgrade();w=g('f3','then',a='f3',d=4.6)
    def f(t):
        s=t<w;hold(r,0,(-.16,-.46,.44),p,(.12,-.10,.05),(1.0,0,.08));hold(r,1,(.24,-.50,.52+.015*math.sin(t*20)*s),q,(-.05,-.05,-.02),(-.3,.4+.15*math.sin(t*20)*s,0));r.pose(look=(-.7,.2) if (t%2.4<1.4 or not s) else (.1,-1),lid=lid(t,.02,.02,2.3) if s else (.06,.06),brow=((.11,.02),(.11,-.02)) if s else ((.10,-.25),(.02,.22)),smile=1.0 if s else -.1,op=.5 if t<1.0 else 0,head=(.02,0,-.12+.03*math.sin(t*2)))
    return f,(0,g('f4',a='f3',d=8)+.1)
def L33():
    b,Q=trio(False);bw=empty((0,0,0));lathe([(0,.0),(.12,.0),(.21,.06),(.25,.15),(.235,.155),(.19,.07),(0,.035)],mat('woodt',(.60,.36,.19),.38),bw,ol=.008);wt=cyl((0,0,.125),.215,.01,mat('scum',(.52,.60,.40),.12,spec=.8),bw,ol=0,seg=32);cw((-.1,-4.1,1.35),(.02,0,1.20),44,(0,-.3,1.2),4.5);look.upgrade();a='f4';wa,co,bl,pa,nx=[g('f4',w,a='f4',d=x) for w,x in(('washes',2),('combs',3.8),('blows',5),('passes',7),('next',9))];cb=empty((0,0,0));box((0,0,0),(.18,.02,.07),mat('bone',(.95,.90,.78),.5),cb,ol=.004,bev=.004)
    for k in range(8): box((-.075+.021*k,0,-.055),(.010,.015,.06),mat('bone'),cb,ol=0,bev=0)
    P0=[None]*3
    def at(i): q=Q[i];C.view_layer.update();return q.body.matrix_world@V((0,-.62,.36))
    def f(t):
        u=SM(R(t,pa-.1,pa+1.0));A,B=at(0),at(1);bw.location=A.lerp(B,u)+V((0,-.06*math.sin(math.pi*u),.0))
        for i,q in enumerate(Q):
            own=(i==0 and u<.5) or (i==1 and u>=.5);C.view_layer.update();iv=q.body.matrix_world.inverted()
            if own:
                for h,sx in((0,-1),(1,1)): q.hand(h,iv@(bw.location+V((sx*.22,.05,.10))),rot=(-.8,.4*-sx,0))
            else: q.hand(0,(-.38,-.24,.28),rot=(-.4,.6,0));q.hand(1,(.38,-.24,.28),rot=(-.4,-.6,0))
        q=Q[0];w=SM(R(t,wa-.4,wa))-SM(R(t,wa+.7,wa+1.0));bn=SM(R(t,bl-.35,bl))-SM(R(t,bl+.7,bl+1.0));cm=co-.1<t<bl-.4
        if wa-.3<t<wa+.9: q.hand(1,(.14,-.50,.80+.06*math.sin(t*14)),rot=(.2,-.5,0))
        if cm: q.hand(1,(.30,-.34,1.20+.10*math.sin(t*9)),rot=(0,-.4,0));C.view_layer.update();m=q.arm[1]['h'].matrix_world.translation;cb.location=(m.x-.10,m.y-.06,m.z-.02);cb.rotation_euler=(0,.4,0)
        else: cb.location=(0,0,-9)
        q.pose(look=(0,-1),lid=(1,1) if (wa-.2<t<wa+.8 or bl-.1<t<bl+.7) else (.2,.2),brow=((.0,-.1),(.0,.1)),smile=.6,op=0,head=(.10+.20*w+.34*bn+.03*math.sin(t*40)*(bn>.5),0,0));q2=Q[1];q2.pose(look=(-.7,-.4) if u<.5 else (0,-1),lid=lid(t,.18,.18,3,6),brow=((.02,0),(.02,0)),smile=.5 if u<.9 else 1.2,head=(.04+.10*u,0,-.12*(1-u)));Q[2].pose(look=(-.8,-.2),lid=lid(t,.18,.18,2),smile=.7,head=(.03,0,-.10+.03*math.sin(t*2)));b.location.z=-.18+.03*math.sin(t*2)
    return f,(0,g('f5',a='f4',d=9.8)+.1)
def L34():
    river();r=hero((0,.25,0),0);lf=mat('leaf',(.20,.52,.24),.8,noise=4);rr=random.Random(4)
    for k in range(20): sph((rr.uniform(-1.6,1.6),-.42+rr.uniform(-.16,.12),rr.uniform(.0,.35)),rr.uniform(.16,.27),lf,ol=.010,seg=20)
    p,L=page((0,0,0),None,False,.40,.32);q=quill();cw((0,-2.2,1.28),(0,0,1.18),46,(0,-.2,1.2),2.4);look.upgrade()
    def f(t):
        hold(r,0,(-.16,-.46,.44),p,(.12,-.10,.05),(1.0,0,.08));hold(r,1,(.24,-.50,.52+.03*math.sin(t*34)),q,(-.05,-.05,-.02),(-.3,.4+.25*math.sin(t*34),0));r.pose(look=(-.8,.2),lid=(.0,.42),brow=((.11,.32),(.02,-.34)),smile=-1.3,head=(-.04,.05,.10))
    return f,(0,g('g1',a='f5',d=1.8)+.1)
def L35():
    fk=study(8,.9);p,L=page((-.05,-.42,.80),None,True,.95,.62,3);p2,_=page((-.62,-.18,.797),None,False,.62,.46);p2.rotation_euler=(0,0,.35);coins((.40,-.72,.79),.07,.03,9,4,.03);cw((.05,-1.75,1.75),(0,-.44,.84),42,(0,-.45,.8),4);look.upgrade()
    def f(t):
        fk(t);u=SM(R(t,0,5));cam((.05-.10*u,-1.85+.28*u,1.85-.22*u),(-.03,-.46-.08*u,.82),42)
    return f,(0,g('g2',a='g1',d=4.4)+.1)
def L36():   # the pages, a drawing of the ship, sunrise light
    fk=study(9,1.1);p,L=page((0,-.42,.80),None,False,.95,.62,6)
    for o in L: o.hide_render=True
    ik=mat('ink',(.16,.10,.07),.8);H=[(-.32,.02),(-.26,-.07),(-.10,-.12),(.10,-.12),(.26,-.07),(.32,.02),(.36,.13)];S_=[]
    def ln(P,r=.007): S_.append(tube([(x,y-.02,.016) for x,y in P],r,ik,p))
    ln([(-.38,.13)]+H);ln([(-.32,.02),(0,-.01),(.32,.02)]);ln([(0,-.01),(0,.24)]);ln([(-.17,.22),(0,.24),(.17,.22)]);ln([(-.17,.22),(-.19,.12),(-.16,.05)]);ln([(.17,.22),(.19,.12),(.16,.05)]);ln([(-.16,.05),(0,.035),(.16,.05)])
    for x in(-.18,-.06,.06,.18): S_.append(tor((x,-.075,.016),.034,.005,ik,p,ol=0))
    for q in range(2): ln([(-.44+.1*k,-.20-.035*q+.012*(k%2)) for k in range(10)],.005)
    r=Raccoon((0,.62,.22),0);satchel(r);qu=quill();cw((.0,-2.5,1.85),(0,-.05,1.02),46,(0,-.3,.95),3.4);look.upgrade()
    def f(t):
        fk(t);n=R(t,.1,2.6)*len(S_)
        for i,o in enumerate(S_): o.hide_render=i>=n
        s=t<2.7;x=.30*math.sin(t*3.1);h=r.body.matrix_world.inverted()@V((x+.1,-.36,.95));hold(r,1,h if s else (.36,-.36,.50),qu,(-.04,-.07,-.09),(-.25,.35+.1*math.sin(t*20)*s,0),hrot=(-1.2,0,0));r.hand(0,(-.36,-.44,.40),rot=(-1.1,.3,0));r.pose(look=(x,-1) if s else (0,0),lid=lid(t,.15,.15,2.8),brow=((.05,.05),(.05,-.05)),smile=.7 if s else 1.2,head=(.18 if s else .03,0,.05*math.sin(t*2)))
    return f,(0,g('g3',a='g2',d=5.2)+.1)
def L37():   # hill at sunset with the book
    world((.44,.36,.62),(1,.62,.34),1.0);sun((1.25,.1,2.6),2.6,(1,.62,.34));gr=mat('grd',(.44,.42,.24),.9,noise=5);sph((0,1.0,-6.2),(13,9,6.4),gr,ol=.0,seg=60);w=mat('wat',(.62,.42,.40),.08,spec=.9);plane((0,24,-1.2),(90,30),w,rot=(0,0,0));sph((3.4,46,2.2),2.1,mat('sunb',(1,.86,.52),em=3),ol=0,seg=40)
    for k,(x,s) in enumerate(((-12,9),(11,10),(-22,12),(23,12))): sph((x,40,-2.2),(s,4,4.2),mat('hls',(.36,.28,.40),.95),ol=.03,seg=40)
    r=hero((-.55,-.2,.15),.18,True);p,L=page((0,0,0),None,False,.42,.34);area((-1.8,-3.2,2.0),(-.4,0,1),105,1.4,(1,.80,.62));cw((.15,-3.9,1.25),(.05,0,1.22),42,(-.5,-.3,1.2),3.6);look.upgrade();w1=g('g3','he',1,a='g3',d=1.3);w2=g('g3','and',a='g3',d=2.6)
    def f(t):
        u=SM(R(t,w2-.1,w2+.6));hold(r,1,(.22+.14*u,-.46,.36+.28*u),p,(-.06,-.08,.08),(1.35,0,.08));r.hand(0,(-.36,-.30,.34),rot=(-.6,.3,0));r.pose(look=(0,-1) if t<1.2 else ((0,0) if u<.5 else (.4,.1)),lid=lid(t,.12,.12,1.2,3.8),brow=((.05,.22*(1-u)),(.05,-.22*(1-u))),smile=-.5+1.6*u,head=(.10*(1-u),0,.05*math.sin(t*1.6)))
    return f,(0,g('g4',a='g3',d=5)+.1)
def L38():
    fl,r,a,b=campset((1.05,-1.05,0));r.root.location=(0,-.28,0);r.root.rotation_euler=(0,0,0);a.root.location=(1.25,.35,0);b.root.location=(-1.35,.45,0);b.root.rotation_euler=(0,0,.35);cw((.0,-4.0,1.30),(0,-.1,1.05),46,(0,-.6,1.1),3.4);look.upgrade();P=2.4
    def f(t):
        q=t%P;th=2*math.pi*q/P;c=.5-.5*math.cos(th);fl(2*math.sin(th)*.3);r.hand(1,(.44,-.32,.52+.18*c),rot=(-.2,.2,.25*math.sin(th)));r.hand(0,(-.38,-.30,.40),rot=(-.6,.3,0));r.pose(look=(0,0),lid=(1,1) if 1.5<q<1.62 else (.10,.10),brow=((.05+.03*c,.06),(.05+.03*c,-.06)),smile=1.1,op=.7 if int(q*5)%2 else .15,head=(.02,.04*math.sin(th),.06*math.sin(th)))
        for z,p in((a,0),(b,1)): idle(z);z.pose(look=((-.6,.6)[p],0),lid=(.2,.2),smile=.9,head=(0,0,(-.10,.10)[p]+.03*math.sin(th+p)))
    return f,(0,P)
S={k:v for k,v in list(globals().items()) if k[0]=='L' and k[1:].isdigit()}
