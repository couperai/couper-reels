from d28 import *
from d28t import chunks
def g(l,w=None,n=0,a=None): return tm('long',l,w,n,a or l)
def wood(): return mat('mah2',(.40,.22,.12),.45,noise=3)
def study(col=(.24,.34,.50),seed=4): d27.lab(seed,1.0)
def palace():
    world((.40,.30,.34),(.55,.40,.34),.7);plane((0,0,0),(18,14),mat('pfl',(.80,.74,.66),.25,noise=1),rot=(0,0,0));box((0,2.8,2.6),(12,.2,5.6),mat('pwl',(.20,.34,.46),.8,noise=2),ol=0,bev=0)
    for x in(-3.6,-1.8,0,1.8,3.6): cyl((x,2.45,2.4),.20,4.8,mat('pcol',(.95,.92,.86),.35),ol=.012);tor((x,2.45,.25),.24,.07,GO(),ol=.006);tor((x,2.45,4.3),.24,.07,GO(),ol=.006)
    for x in(-2.7,-.9,.9,2.7): box((x,2.66,2.3),(1.15,.05,3.2),mat('win3',(.96,.86,.60),.4,em=.7),ol=.014,bev=.02)
    box((0,.4,.006),(6.2,2.6,.012),mat('prug',(.62,.10,.12),.95,noise=8),ol=0,bev=0);area((-2.8,-3.6,3.4),(0,0,1),190,1.6,(1,.90,.76));area((2.8,-3.0,2.6),(0,0,1),70,1.8,(.8,.88,1))
def robe(r,c=(.80,.05,.10)):
    m=mat('robe',c,.6,noise=8);tr=mat('ermine',(.97,.95,.92),.9,noise=18)
    for k in range(18): a=k*.349;sph((.28*math.cos(a),.03+.26*math.sin(a),.60),(.080,.075,.075),tr,r.body,ol=.006,seg=16)
    lathe([(.52,-.26),(.50,0),(.40,.30),(.27,.55),(.20,.60)],m,r.body,sy=.88)
    for k in range(9): sph((0,-.40+.012*k-.004*k*k*.4,-.20+.085*k),(.06,.03,.05),tr,r.body,ol=.003,seg=12)
def L01():   # box opening, guard, hero sweating
    checkpoint();tab(.62,-.30,1.7,.8);e,l,B=crate((0,-.34,.62),1.15,None,3,2,2);G=guard((-.62,.62,.0),.10,1.10);r=Raccoon((.98,.42,0),-.25);r.bag=None;bighat(r);rosary(r);sw=[sph((0,0,-9),(.018,.014,.026),mat('swt',(.70,.90,1),.05,spec=1,em=.3),ol=.002,seg=12) for _ in range(4)];cv((.02,-4.2,1.66),(.06,0,1.20),41,(0,-.4,1.1),4);finish()
    def f(t):
        u=SM(R(t,.6,1.6))*.17+SM(R(t,2.4,4.6))*.20+.012*math.sin(t*40)*(t>.6)
        if t>5.1: u=.37+.75*SM(R(t,6.2,7.0))
        l.rotation_euler=(-u*1.25,0,0)
        for i,b in enumerate(B): b['e'].location.z=.24+.20*min(1,u*2.4)+.01*math.sin(t*9+i*2);lk(b,.9*math.sin(t*3+i),.2)
        G.hand(0,(-.18,-.52,.62),rot=(-.8,0,0));C.view_layer.update();G.hand(1,G.body.matrix_world.inverted()@V((-.05,-.66-.05*u,1.22+.62*u)),rot=(-1.0,0,0));G.pose(look=(.35,-1),lid=(.30,.30),brow=((-.03,-.30),(-.03,.30)),smile=-.4,head=(.22,0,.10+.03*math.sin(t*2)))
        r.hand(0,(-.18,-.40,.56+.02*math.sin(t*25)),rot=(-.5,.5,0));r.hand(1,(.18,-.40,.56+.02*math.sin(t*23)),rot=(-.5,-.5,0));r.pose(look=(-1,-.5),lid=lid(t,0,0,2.0,3.4),brow=((.11,.36),(.11,-.36)),smile=-1.2,head=(.05,.02*math.sin(t*20),.16))
        C.view_layer.update();M=r.head.matrix_world
        for i,s in enumerate(sw): p=(t*.7+i*.27)%1;s.location=M@V(((-.42,.44,-.36,.40)[i],-.30,.62-.5*p))
    return f,(0,7.6)
def L02():   # hero close, guard leaning in
    checkpoint();r=Raccoon((.30,.0,0),-.15,1.1);bighat(r);rosary(r);G=guard((-.92,.05,.02),.75,1.2);sw=[sph((0,0,-9),(.022,.016,.032),mat('swt',(.70,.90,1),.05,spec=1,em=.3),ol=.002,seg=12) for _ in range(5)];cv((0,-3.0,1.52),(-.18,0,1.32),50,(0,-.4,1.4),3.4);finish()
    def f(t):
        G.root.location.x=-1.25+.36*SM(R(t,.1,1.4));idle(G);G.pose(look=(.9,.1),lid=(.36,.36),brow=((-.03,-.34),(.08,.1)),smile=-.6,head=(.04,0,.18));r.hand(0,(-.16,-.42,.52),rot=(-.5,.6,0));r.hand(1,(.16,-.42,.52),rot=(-.5,-.6,0));r.pose(look=(-.6*(math.sin(t*3)>.2),0),lid=lid(t,.0,.0,1.0,2.3),brow=((.12,.34),(.12,-.34)),smile=.5,op=0,head=(0,.012*math.sin(t*34),.05));C.view_layer.update();M=r.head.matrix_world
        for i,s in enumerate(sw): p=(t*.8+i*.21)%1;s.location=M@V(((-.42,.44,-.36,.40,.30)[i],-.32,.66-.55*p))
    return f,(0,3.3)
def kit(seed=7): kitchen(wall=(.20,.56,.56),night=False,seed=seed);table(w=4.2)
def L03():   # kitchen, bug on candy
    kit();r=Raccoon((-.50,.55,.16),0);c=gummy((.52,-.36,1.02),.80);b=arms(bug((.52,-.40,1.18),1.5));yog((1.15,-.20,.80),1.0);cv((.0,-3.3,1.60),(.05,0,1.22),40,(0,-.2,1.3),3.6);finish();q=g('h3','those')
    def f(t):
        u=back(R(t,q-.1,q+.25));b['e'].location=(.52,-.36+.0,.98+.24*u);b['e'].scale=(1.5*max(u,.001),)*3;wob(b,t,0,.7);b['a'].rotation_euler=(0,.9*math.sin(t*13),0);lk(b,-.4,.1);s=t>q+.7;r.hand(1,(.42,-.30,.50+.2*u),rot=(-.3,.7,0));r.hand(0,(-.38,-.26,.40),rot=(-.5,.3,0));r.pose(look=(1,-.2) if s or t<q else (.2,0),lid=lid(t,.05,.05,3.4),brow=((.12,.1),(.12,-.1)) if s else ((.02,.0),(.09,-.1)),smile=-.5,op=1.1*s*(t<q+2.2),head=(.03,.0,.22 if s else 0))
    return f,(0,4.4)
def L05():   # king, cardinal, soldier all in red
    palace();K=Raccoon((-1.55,.35,0),.12,1.08,coat='red');crown(K);robe(K);Ca=Raccoon((0,.55,0),0,1.0,coat='red');mb=mat('cardh',(.84,.04,.10),.6);lathe([(0,0),(.40,.0),(.60,.02),(.61,.045),(.34,.06),(.24,.12),(0,.17)],mb,empty((0,-.01,.63),Ca.head),ol=.012);Ca.earL.scale=(.01,)*3;Ca.earR.scale=(.01,)*3;box((0,-.36,.30),(.035,.02,.20),GO(),Ca.body,ol=.003,bev=.004);box((0,-.365,.34),(.12,.02,.035),GO(),Ca.body,ol=.003,bev=.004)
    So=Raccoon((1.55,.35,0),-.12,1.08,coat='red');tricorn(So,(.12,.12,.14),(.97,.95,.92))
    for sx in(-1,1): box((0,-.315,.33),(.06,.02,.58),mat('belt',(.97,.95,.92),.6),So.body,ol=.003,rot=(.10,.62*sx,0),bev=.005)
    cl=empty((0,-1.05,0));V_=[(-1.0+2*i/16,0,.52-.42*j/6+.03*math.sin(i*1.3)) for j in range(7) for i in range(17)];cv((0,-4.9,1.55),(0,0,1.10),42,(0,0,1.2),5);finish();q=[g('a2',w,n) for w,n in(('kings',0),('cardinals',0),('armies',0))]
    def f(t):
        for i,(r,t0) in enumerate(zip((K,Ca,So),q)):
            u=back(R(t,t0-.05,t0+.2))*(1-R(t,t0+1.2,t0+1.5));r.root.location.z=.16*math.sin(math.pi*R(t,t0-.05,t0+.35));r.hand(0,(-.42+.06*u,-.24-.1*u,.34+.40*u),rot=(-.4,0,0));r.hand(1,(.42-.06*u,-.24-.1*u,.34+.40*u),rot=(-.4,0,0));r.pose(look=(0,0),lid=lid(t,.22,.22,1.3+i*.7,4.1+i*.5),brow=((.02+.06*u,-.1),(.02+.06*u,.1)),smile=.4+.8*u,op=.9*(t0<t<t0+.55),head=(-.05*u,0,.08*math.sin(t*2+i)))
    return f,(0,8.2)
def L06():   # Spain hugs the chest
    desert(4);ch=empty((0,-.45,0));wd=mat('chw',(.42,.20,.10),.5,noise=4);box((0,0,.30),(1.25,.72,.60),wd,ch,ol=.012,bev=.02)
    for x in(-.45,0,.45): box((x,-.37,.30),(.08,.03,.62),GO(),ch,ol=.005,bev=.006)
    li=empty((0,.36,.60),ch);L_=cyl((0,-.36,.06),.36,1.27,wd,li,rot=(0,math.pi/2,0),ol=.012,seg=36);L_.scale=(.55,1,1);rr=random.Random(4);sph((0,0,.58),(.56,.30,.20),RDc(),ch,ol=.006)
    for k in range(60): a=rr.uniform(0,6.28);d=math.sqrt(rr.random());sph((.54*d*math.cos(a),.28*d*math.sin(a),.60+.17*(1-d*d)),.035,RDc(),ch,ol=.002,seg=10)
    G=guard((0,.62,.10),0,1.10);cv((0,-4.3,1.60),(0,0,1.10),42,(0,-.2,1.1),4.5);finish();q=g('a3','spain')
    def f(t):
        u=SM(R(t,q-.1,q+.25));li.rotation_euler=(-1.75*(1-u),0,0);h=.02*math.sin(t*28)*(q<t<q+.6);G.root.location.y=.62-.05*u;G.hand(0,G.body.matrix_world.inverted()@V((-.55,-.55,.95-.05*u)) if u>.5 else (-.44,-.18,.95),rot=(-.9,.3,0));G.hand(1,G.body.matrix_world.inverted()@V((.55,-.55,.95-.05*u)) if u>.5 else (.44,-.18,.95),rot=(-.9,-.3,0));G.pose(look=(.9*math.sin(t*2.2) if u>.5 else 0,-.6+.6*u),lid=(.25+.12*u,)*2,brow=((-.03*u,-.32*u),(-.03*u,.32*u)),smile=.9-1.9*u,head=(.10+.06*u,h,.12*math.sin(t*2.2)*u))
    return f,(0,6.95)
def L07():   # grains under magnifier
    d27.lab(6);d27.bench(y=-.42,w=3.2);rr=random.Random(3);m=mat('dryb',(.52,.40,.44),.85,noise=20);bs=sph((0,0,-9),(.030,.040,.026),m,ol=.003,seg=12)
    for k in range(150): a=rr.uniform(0,6.28);d=.36*math.sqrt(rr.random());o=bs.copy();C.scene.collection.objects.link(o);o.location=(.45+d*math.cos(a),-.56+.6*d*math.sin(a),.745+.17*(1-d/.37)*(.6+.4*rr.random()));o.rotation_euler=(rr.uniform(0,3),rr.uniform(0,3),rr.uniform(0,6))
    r=Raccoon((-.12,.36,.24),.18);wig(r);gl=magn(None,1.0);cv((.10,-3.2,1.62),(.10,0,1.20),42,(0,-.2,1.3),3.4);finish();q=g('a4','is');z=g('a4','for')
    def f(t):
        u=SM(R(t,.2,.8))*(1-SM(R(t,z,z+.5)));r.hand(1,(.40,-.42,.36+.25*u),rot=(-.6,.4,0));C.view_layer.update();p=r.arm[1]['h'].matrix_world.translation;gl.location=(p.x+.08,p.y-.09,p.z+.29);gl.rotation_euler=(.15,.25,0);r.hand(0,(-.36,-.30,.34+.32*(1-u)),rot=(-.4,.7,0));r.pose(look=(.7,-.9) if u>.4 else (.1,.5),lid=(.45,.04) if u>.4 else lid(t,.15,.15,6.8),brow=((-.03,-.2),(.11,-.05)),smile=-.3-.6*(1-u),head=(.16*u-.05*(1-u),0,.18*u+.06*math.sin(t*2)))
    return f,(0,8.45)
def L08():   # reveal: the grain opens its eyes
    desert(7);pad(None,(0,.0,-.75),0,0,0,1.5,1.35,9,6);b=arms(bug((0,-.36,.95),3.2));cl=[sph((0,0,0),(1,.7,1),mat('mask2',(.60,.52,.60),.8,noise=16),b['e'],ol=0,seg=22) for _ in(0,1)];rr=random.Random(4)
    for o,sx in zip(cl,(-1,1)): o.scale=(.050,.050,.058);o.location=(.045*sx,-.128,.150)
    cv((0,-3.2,1.35),(0,0,1.28),46,(0,-.6,1.3),4);finish();q=g('a5','it');q2=g('a5','a',1)
    def f(t):
        u=back(R(t,q-.02,q+.18));bl=(1.9<t<2.02)
        for o,sx in zip(cl,(-1,1)): o.location=(.045*sx,-.128,.150) if (u<.5 or bl) else (0,0,-9)
        b['a'].scale=(max(.001,SM(R(t,q2-.1,q2+.2))),)*3;b['a'].rotation_euler=(0,.9*math.sin(t*13),0);b['e'].rotation_euler=(.05,.10*math.sin(t*5)*(u>.5),.12*math.sin(t*3)*(u>.5));b['e'].location.z=.95+.05*abs(math.sin(t*6))*(u>.5);lk(b,.5*math.sin(t*2),.2)
    return f,(0,4.4)
def L09():   # the idea
    d27.lab(3);d27.bench(y=-.42,w=3.2);r=Raccoon((0,.36,.24),0);wig(r);s=scroll(None,(-.95,-.45,.98),.34,.42);b=sph((0,0,0),(.13,.13,.15),mat('bulb',(1,.84,.30),.2,em=3.5),ol=.008,seg=24);bb=cyl((0,0,-.18),.06,.09,ST(),b,ol=.004);cn=cyl((1.0,-.36,.83),.04,.22,mat('cndl',(1,.96,.86),.5),ol=.005);fl=sph((1.0,-.36,1.0),(.03,.03,.06),mat('flame',(1,.62,.16),em=6),ol=0,seg=14);cv((0,-3.2,1.62),(0,0,1.30),42,(0,-.2,1.4),3.4);finish();q=g('b1','what')
    def f(t):
        u=back(R(t,q-.2,q+.05));b.location=(.0,.15,1.60+.62*max(u,0)) if t>q-.2 else (0,0,-9);b.scale=(1+.06*math.sin(t*12),)*3;fl.scale=(1,1,1+.2*math.sin(t*17));k=t>q-.2;w=SM(R(t,g('b1','go')-.2,g('b1','go')+.2));r.hand(1,(.40-.0*w,-.26,.40+.52*k*(1-w)+.25*w),rot=(0,.8*w,0),point=k and w<.5);r.hand(0,(-.40,-.26,.36+.30*w),rot=(0,-.8*w,0));r.pose(look=(.2,.4) if not k else (0,0),lid=lid(t,.25,.25,1.2) if not k else (.05,.05),brow=((.0,.1),(.06,-.1)) if not k else ((.11,-.05),(.11,.05)),smile=-.2 if not k else 1.3,head=(-.06,0,.10*math.sin(t*1.5)+.10*w))
    return f,(0,5.9)
def L10():   # at sea
    deck();r=Raccoon((0,.10,0),.10);wig(r);sk=empty((0,0,0));sph((0,0,0),(.13,.11,.13),mat('lth',(.56,.29,.12),.5,noise=8),sk,ol=.008);tor((0,0,.12),.055,.02,GO(),sk,ol=.003);gl=magn(None,.9);cv((0,-4.0,1.55),(0,0,1.22),42,(0,-.2,1.3),5);finish();q1=g('b2','money');q2=g('b2','magnifying');q3=g('b2','what')
    def f(t):
        s=math.sin(t*1.5);cam_=C.scene.camera;a=back(R(t,q1-.3,q1));b=back(R(t,q2-.2,q2+.1));c=SM(R(t,q3,q3+.4));r.hand(0,(-.42,-.26,.40+.42*a-.30*c),rot=(-.2,-.3,0));r.hand(1,(.42,-.26,.40+.42*b-.10*c),rot=(-.2,.3+.6*c,0));C.view_layer.update();p=r.arm[0]['h'].matrix_world.translation;sk.location=(p.x,p.y-.05,p.z+.16-9*(a<.05 or c>.9));p=r.arm[1]['h'].matrix_world.translation;gl.location=(p.x+.0,p.y-.07,p.z+.30-9*(b<.05 or c>.9));r.root.rotation_euler=(0,.05*s,.10);r.pose(look=(-.8,.1) if t<q2-.2 else (.8,.2) if t<q3 else (0,0),lid=lid(t,.1,.1,1.0,5.4),brow=((.07,-.05),(.07,.05)) if t<q3 else ((.08,.3),(.08,-.3)),smile=1.2 if t<q3 else -.8,head=(0,.05*s,.0+.12*c))
    return f,(0,6.7)
def town(seed=5):
    desert(seed,mt=True)
    for x,y,w,h,c in((-3.4,6.5,2.6,2.3,(.96,.86,.70)),(3.5,6.2,2.8,2.7,(.90,.56,.36)),(-6.4,8,2.6,2.8,(.86,.70,.80)),(6.8,8,2.6,2.2,(.70,.82,.80)),(.2,9.5,2.8,3.0,(.96,.92,.84))):
        m=mat('adb%d'%int(x*10),c,.9,noise=2.5);box((x,y,h/2),(w,2.2,h),m,ol=.02,bev=.03);box((x,y,h+.06),(w+.2,2.4,.14),mat('tile',(.72,.32,.20),.8,noise=6),ol=.014,bev=.03);box((x,y-1.12,.75),(.7,.06,1.5),mat('dr2',(.30,.18,.12),.7),ol=.012,bev=.02)
        for sx in(-1,1): box((x+.85*sx,y-1.12,1.45),(.45,.05,.55),mat('dr3',(.12,.36,.42),.6),ol=.010,bev=.01)
def L11():   # flower guy
    town();r=Raccoon((0,-.35,0),0);wig(r);F=[];rr=random.Random(4)
    for k in range(9): e=empty((0,0,0));cyl((0,0,-.13),.010,.28,mat('blade',(.30,.56,.18),.8),e,ol=.002,seg=8);c=[(.96,.42,.52),(1,.78,.2),(.72,.50,.92)][k%3];[sph((.05*math.cos(a*1.257),0,.05*math.sin(a*1.257)),(.032,.02,.032),mat('pt%d'%(k%3),c,.6),e,ol=.003,seg=12) for a in range(5)];sph((0,-.015,0),(.026,.02,.026),mat('fly',(1,.95,.5),.6),e,ol=0,seg=10);F.append(e)
    for k in range(40): x,y=rr.uniform(-3,3),rr.uniform(-1.2,1.6);cyl((x,y,.07),.006,.14,mat('blade'),ol=0,seg=6);sph((x,y,.15),(.045,.045,.025),mat('pt%d'%(k%3)),ol=.003,seg=12)
    A=Raccoon((-1.65,1.35,0),.5,1.0,coat='teal');straw(A);B=Raccoon((1.65,1.35,0),-.5,1.0,coat='red');cv((0,-4.0,1.50),(0,0,1.10),42,(0,-.4,1.2),5);finish();q=g('b3','loudly');q2=g('b3','look')
    def f(t):
        u=SM(R(t,q-.2,q+.2));r.hand(0,(-.36,-.36,.50+.42*u),rot=(-.3,-.3*u,0));r.hand(1,(.36,-.36,.50+.42*u),rot=(-.3,.3*u,0));C.view_layer.update()
        for k,e in enumerate(F): p=r.arm[k%2]['h'].matrix_world.translation;a=(k//2-2)*.32;e.location=(p.x+.22*math.sin(a),p.y-.07-.01*k,p.z+.30*math.cos(a)+.02*math.sin(t*6+k));e.rotation_euler=(0,a,0)
        s=t>q2;r.pose(look=(.9*math.sin(t*2.4),.0) if s else (0,.3),lid=(1,1) if q-.1<t<q2-.1 else (.05,.05),brow=((.10,-.05),(.10,.05)),smile=1.3,op=1.2*(q-.1<t<q+.6)+.7*(s and int(t*7)%2),head=(-.12*u*(not s),0,.10*math.sin(t*2.4)))
        for x,sx in((A,1),(B,-1)): idle(x);x.pose(look=(.6*sx,-.1),lid=lid(t,.15,.15,2.0+sx*.4),brow=((.08,.1),(.03,-.1)),smile=.5,head=(.02,0,.05*sx*math.sin(t*3)))
    return f,(0,4.95)
def L12():   # locals wave, then the letter
    town(6);r=Raccoon((-.75,.0,0),.12);wig(r);G=guard((2.4,-.05,0),-.35,1.05);s=scroll(None,(0,0,0),.44,.52);A=Raccoon((-2.0,1.3,0),.4,1.0,coat='teal');straw(A);cv((0,-4.2,1.52),(0,0,1.14),42,(0,-.2,1.2),5);finish();q=g('b4','but');q2=g('b4','throw')
    def f(t):
        u=SM(R(t,q,q+1.0));w=.12*math.sin(t*11);G.root.location=(2.6-1.95*u,-.05,.04*abs(math.sin(t*9))*(0<u<1));G.hand(0,(-.24,-.46,.70),rot=(-.8,.5,0));G.hand(1,(.24,-.46,.70),rot=(-.8,-.5,0));C.view_layer.update();p=(G.arm[0]['h'].matrix_world.translation+G.arm[1]['h'].matrix_world.translation)/2;s.location=(p.x-.02,p.y-.12,p.z+.10);s.rotation_euler=(-.10,0,-.35);k=t>q2;G.pose(look=(-.5,-.6) if not k else (-.9,.1),lid=(.3,.3),brow=((-.03,-.3),(-.03,.3)),smile=-.6,op=.5+.5*abs(math.sin(t*12)) if t>q+1.1 else 0,head=(.08,0,-.12));r.hand(0,(-.42,-.20,.92),rot=(0,w*3 if t<q else 0,0)) if t<q+1.2 else r.hand(0,(-.36,-.30,.44),rot=(-.4,.4,0));r.hand(1,(.40,-.22,.36),rot=(0,-1,0));r.pose(look=(-.6,0) if t<q else (.9,.1),lid=lid(t,.05,.05,1.5,4.2),brow=((.08,.0),(.08,0)) if t<q+1 else ((.11,.34),(.11,-.34)),smile=1.2 if t<q+.8 else -1.0,op=.8*(k and t<q2+.8),head=(0,0,.18 if t<q else -.22));A.hand(0,(-.42,-.20,.92),rot=(0,w*3,0));idle(A,1);A.pose(look=(.8,0),lid=(.1,.1),smile=1.1 if t<q else -.2,head=(0,0,.12))
    return f,(0,7.05)
def L13():   # wrong direction
    desert(9);cyl((0,.5,1.0),.05,2.0,WD(),ol=.010)
    for txt_,z,sx,c in(('HOME',1.72,-1,(.12,.42,.40)),('BUGS',1.30,1,(.80,.14,.12))): b=empty((0,.42,z));box((.05*sx,0,0),(.95,.06,.32),mat('sg%d'%sx,c,.6),b,ol=.010,bev=.01);cyl((sx*.60,0,0),.16,.06,mat('sg%d'%sx),b,rot=(math.pi/2,0,0),ol=.010,seg=3 if 0 else 24);sign3(txt_,(.05*sx,-.04,0),.20,(1,.95,.84),b,.003)
    r=Raccoon((-1.9,-.45,0),.9);wig(r);cv((0,-4.0,1.45),(0,0,1.08),42,(0,-.2,1.2),5);finish()
    def f(t):
        u=SM(R(t,0,1.0));v=SM(R(t,1.9,3.2));r.root.location=(-1.9+1.15*u+2.2*v,-.45,.05*abs(math.sin(t*10))*((0<u<1) or (0<v<1)));r.root.rotation_euler=(0,0,.9-.75*u*(1-v)+.0*v)
        for i,l in enumerate(r.legs): l.rotation_euler=(.6*math.sin(t*10+math.pi*i)*((0<u<1) or (0<v<1)),0,0)
        idle(r);r.pose(look=(-.7,.7) if t<1.5 else (.9,.3),lid=(.12,.12),brow=((.09,-.1),(.02,.1)) if t<1.6 else ((-.02,-.2),(.08,-.1)),smile=.0 if t<1.6 else 1.3,head=(-.08,0,-.15 if t<1.5 else .20))
    return f,(0,3.3)
def L14():   # disguise
    desert(11);r=Raccoon((0,-.20,0),0);h=bighat(r);rosary(r);R0=[o for o in r.body.children if o.name.startswith('o') ][-17:];hz=h.location.z;st=cyl((.62,-.42,.75),.028,1.5,WD(),ol=.006);cv((0,-3.7,1.50),(0,0,1.16),42,(0,-.3,1.3),4.4);finish();q=g('c1','rosary');q2=g('c1','now');h0=r.head
    def f(t):
        u=R(t,.0,.22);h.location.z=hz+1.2*(1-u)**2+.05*math.sin(math.pi*R(t,.22,.40));k=t>q-.05;[setattr(o,'hide_render',not k) for o in R0];s=t>q2;r.hand(1,(.46,-.36,.52),rot=(0,0,0));r.hand(0,(-.30,-.38,.60) if s else (-.38,-.24,.36),rot=(-.6,.7,0));r.pose(look=(0,0) if not s else (.8*math.sin(t*2),0),lid=lid(t,.15,.15,1.6,3.3),brow=((.02,.0),(.09,-.1)),smile=.6+.6*s,head=(-.05,0,.12*math.sin(t*1.8)))
    return f,(0,4.4)
def L15():   # over the mountains
    world((.42,.66,.90),(1,.86,.62),1.0);sun((.8,.3,.7),3.8,(1,.90,.70));N=60;vs=[];fs=[]
    hf=lambda x,y:1.15*math.sin(x*.62+.8)+.35*math.sin(x*1.4)+.10*math.sin(y*2+x)-.05*y
    for i in range(N+1):
        for j in range(9): x=-7+14*i/N;y=-1.4+3.0*j/8;vs.append((x,y,hf(x,0) if j<5 else hf(x,0)-.35*(j-4)**1.4))
    for i in range(N):
        for j in range(8): a=i*9+j;fs.append((a,a+9,a+10,a+1))
    fin(mesh('hl',vs,fs),mat('sand',(.86,.66,.42),.95,noise=2.5),None,0);fv=[];ff=[]
    for i in range(N+1): x=-7+14*i/N;fv+=[(x,-1.4,hf(x,0)),(x,-1.4,-6)]
    for i in range(N): ff.append((2*i,2*i+1,2*i+3,2*i+2))
    fin(mesh('fr',fv,ff),mat('cliff',(.66,.46,.32),.95,noise=3),None,0,False)
    for x,y,w,h,c in((-9,16,6,9,0),(0,20,8,12,1),(9,17,7,9.5,0),(4,13,5,5.5,1),(-5,12,4.6,5,1)): cyl((x,y,h/2-5),w,h,mat('mtn%d'%c,[(.52,.50,.66),(.62,.54,.62)][c],.95,noise=.6),ol=.03,r2=.35,seg=9);cyl((x,y,h-5-h*.09),w*.13+.33,h*.18,mat('snw',(.92,.95,1),.8),ol=0,r2=.33,seg=9)
    r=Raccoon((0,0,0),1.35,.80);bighat(r);st=cyl((0,0,0),.024,1.2,WD(),ol=.005);cv((0,-6.4,1.5),(0,0,.95),42,(0,0,1),8);finish()
    def f(t):
        x=-2.5+1.45*t;z=hf(x,0);sl=(hf(x+.1,0)-hf(x-.1,0))/.2;r.root.location=(x,0,z+.03*abs(math.sin(t*9)));r.root.rotation_euler=(0,-.35*sl,1.35)
        for i,l in enumerate(r.legs): l.rotation_euler=(.55*math.sin(t*9+math.pi*i),0,0)
        r.hand(0,(-.34,-.30,.40+.08*math.sin(t*9)),rot=(-.3,0,0));r.hand(1,(.34,-.38,.50+.06*math.sin(t*9+3)),rot=(-.3,0,0));C.view_layer.update();p=r.arm[1]['h'].matrix_world.translation;st.location=(p.x+.05,p.y,p.z-.10);r.pose(look=(0,-.2),lid=(.35,.35),brow=((.03,.25),(.03,-.25)),smile=-.6,op=.4*(math.sin(t*9)>0),head=(.10,0,0))
    return f,(0,3.1)
def garden(seed=5,n=5):
    desert(seed);box((0,5.4,.8),(12,.4,1.6),mat('adw',(.92,.74,.52),.95,noise=2.5),ol=.02,bev=.06)
    for k,(x,y,s) in enumerate(((-2.6,1.6,1.15),(2.7,1.7,1.15),(-1.5,3.0,1.1),(1.4,3.1,1.1),(3.9,3.4,1.2),(-3.9,3.4,1.2))[:n]): nopal((x,y,0),s,4,seed+k,.15*(k%3-1))
def L16():   # there it is
    garden(5);nopal((.55,-.55,0),1.05,5,3,-.1);B=[bug((x,y,z),.60) for x,y,z in((.44,-.66,.52),(.72,-.65,.86),(.34,-.65,.90),(.60,-.64,1.42))];r=Raccoon((-.75,.10,0),.45);bighat(r);rosary(r);hl=sph((0,0,-9),.1,GO(),ol=0);cv((0,-3.7,1.42),(.0,0,1.05),42,(0,-.4,1.1),4.4);finish();q=g('c2','there')
    def f(t):
        for i,b in enumerate(B): b['e'].rotation_euler=(1.35+.10*math.sin(t*7+i),0,.2*math.sin(t*4+i));lk(b,-.6,.3)
        u=SM(R(t,.3,q));r.root.location.x=-2.2+1.42*u;r.root.location.z=.04*abs(math.sin(t*8))*(u<1);k=t>q;j=back(R(t,q,q+.25));r.hand(0,(-.38,-.28,.40+.42*j),rot=(-.3,-.3,0));r.hand(1,(.38,-.28,.40+.42*j),rot=(-.3,.3,0));r.pose(look=(.8,0),lid=lid(t,.2*(not k),.2*(not k),1.6),brow=((.03+.10*k,.1),(.03+.10*k,-.1)),smile=1.4 if k else .1,op=1.4*(q<t<q+1.1),head=(-.03,.03*math.sin(t*14)*k*(t<q+1.5),.15))
    return f,(0,6.1)
def L17():   # farmer asks
    garden(8);nopal((0,.62,0),1.10,5,9);Fm=farmer((-.92,-.10,0),.42,1.05);stache(Fm,(.90,.88,.84));r=Raccoon((.92,-.10,0),-.42,1.0);bighat(r);rosary(r);ft=empty((0,0,0));cv((0,-3.9,1.45),(0,0,1.10),42,(0,-.2,1.2),4.6);finish();q=g('c3','what');u1=g('c4',None,0,'c3');u2=g('c4','ointment',0,'c3');u3=g('c4','for',0,'c3')
    def f(t):
        a=t>q;Fm.hand(1,(.40,-.34,.52+.10*math.sin(t*5)*a),rot=(-.3,.9,0));Fm.hand(0,(-.40,-.12,.16),rot=(0,2.6,0));Fm.pose(look=(.8,.05),lid=lid(t,.25,.25,1.5,4.8),brow=((.0,.0),(.09,-.1)) if t<u2 else ((.10,.1),(.10,-.1)),smile=.0 if t<u3 else .5,op=.7*abs(math.sin(t*12))*(q-.0<t<u1-.3 or .3<t<q-.3),head=(.03,0,.16-.10*(t>u3)*math.sin(t*6)))
        w=u1<t<u2;k=t>u2;r.hand(0,(-.36,-.36,.56) if k else (-.34,-.34,.80) if w else (-.38,-.22,.34),rot=(-.4,.6,0));r.hand(1,(.40,-.26,.70) if k else (.38,-.22,.34),rot=(-.2,.9 if k else .3,0),point=False)
        if t>u3-.1: r.legs[0].rotation_euler=(-1.0*back(R(t,u3-.1,u3+.15)),0,0);r.root.rotation_euler=(0,.10,-.42)
        r.pose(look=(-.9,.1) if not w else (.5,.9),lid=lid(t,.05,.05,2.2),brow=((.12,.3),(.12,-.3)) if w or t<u1 else ((.05,.36),(.05,-.36)),smile=-1.0 if t<u2 else -.4,op=.5*(w and t<u1+.5)+.5*abs(math.sin(t*12))*(k and t<u3+.6),head=(0,0,-.16+.08*math.sin(t*9)*w))
    return f,(0,6.0)
def L18():   # eight pads
    garden(10);e,l,B=crate((.10,-.35,.0),1.30,None,3,0,4);l.rotation_euler=(-1.9,0,0);Fm=farmer((-1.05,.35,0),.25,1.0);stache(Fm,(.90,.88,.84));r=Raccoon((1.12,.35,0),-.25);bighat(r);rosary(r);P=[pad(None,(0,0,-9),0,0,0,.17,.26,3,20+k) for k in range(5)];B=[bug((0,0,-9),.95) for _ in range(5)];cv((0,-4.0,1.55),(0,0,1.0),42,(0,-.2,1.0),4.6);finish()
    def f(t):
        for k,(p,b) in enumerate(zip(P,B)):
            u=R(t,.25+.34*k,.75+.34*k);x0,z0=-.75,1.05;x1=-.30+.18*k;p.location=(x0+(x1-x0)*u,-.42,z0+(.30-z0)*u+.55*math.sin(math.pi*u)) if u>0 else (0,0,-9);p.rotation_euler=(0,(1-u)*5+.10*(k-2),0);p.scale=(1.0,)*3
            v=back(R(t,1.7+.16*k,1.95+.16*k));b['e'].location=(-.42+.27*k,-.62+.06*(k%2),.52+.22*v+.02*math.sin(t*8+k)) if v>0 else (0,0,-9);wob(b,t,k,.8);lk(b,.6*math.sin(t*3+k),.2)
        Fm.hand(1,(.42,-.30,.55+.25*abs(math.sin(t*4.6))*(t<2.2)),rot=(-.3,.6,0));idle(Fm,0);Fm.pose(look=(.5,-.5),lid=(.15,.15),brow=((.06,0),(.06,0)),smile=.9,head=(.06,0,.10));r.hand(0,(-.30,-.38,.66),rot=(-.4,.5,0));r.hand(1,(.30,-.38,.66),rot=(-.4,-.5,0));r.pose(look=(-.6,-.7),lid=lid(t,0,0,2.7),brow=((.12,0),(.12,0)),smile=1.4,op=1.0*(t>1.7 and t<2.6),head=(.08,.02*math.sin(t*16),-.08))
    return f,(0,3.7)
def L19():   # sneaking out with the box
    desert(12);r=Raccoon((0,0,0),1.0);bighat(r);rosary(r);e,l,B=crate((0,0,0),.88,None,2,2,3);cv((0,-4.3,1.45),(0,0,1.02),42,(0,-.2,1.1),5);finish()
    def f(t):
        x=-1.7+.50*t;st_=math.sin(t*7);r.root.location=(x,0,.05*abs(st_));r.root.rotation_euler=(0,.05*st_,.95)
        for i,g_ in enumerate(r.legs): g_.rotation_euler=(.55*math.sin(t*7+math.pi*i),0,0)
        r.hand(0,(-.30,-.46,.36),rot=(-1.1,0,0));r.hand(1,(.30,-.46,.36),rot=(-1.1,0,0));C.view_layer.update();p=(r.arm[0]['h'].matrix_world.translation+r.arm[1]['h'].matrix_world.translation)/2;e.location=(p.x+.18,p.y-.14,p.z-.06);e.rotation_euler=(.03*math.sin(t*23),.05*st_,.55);k=max(0,math.sin(t*3.1));l.rotation_euler=(-.42*k,0,0)
        for i,b in enumerate(B): b['e'].location.z=.26+.24*k;lk(b,math.sin(t*2+i),.2)
        r.pose(look=(.9*math.sin(t*2.6),.1),lid=lid(t,.05,.05,1.9,4.4),brow=((.09,.3),(.09,-.3)),smile=-.6,head=(.02,0,-.35+.35*math.sin(t*2.6)))
    return f,(0,6.2)
def L22():   # guard bored: just a cactus
    checkpoint();tab(.62,-.30,1.7,.8);e,l,B=crate((0,-.34,.62),1.15,None,3,0,2);l.rotation_euler=(-1.95,0,0);B=[bug((x,-.62,1.10),.85) for x in(-.28,.30)];G=guard((-.62,.62,.0),.10,1.10);r=Raccoon((.98,.42,0),-.25);bighat(r);rosary(r);cv((.02,-4.2,1.66),(.06,0,1.20),41,(0,-.4,1.1),4);finish();q=g('d4','he',1) if len([1 for x in AL28['long']['L']['d4'] if x[0].lower().startswith('he')])>1 else 3.4
    def f(t):
        a=R(t,q,q+.4);w=.14*math.sin(t*9)*(t>q);G.hand(1,(.36,-.30,.36+.55*a),rot=(-.2,.4+w*4,0));G.hand(0,(-.30,-.40,.40),rot=(-.6,.5,0));G.pose(look=(.4,-1) if t<1.6 else (.2,0) if t<q else (.9,0),lid=(.50,.50) if t>.7 else (.2,.2),brow=((-.0,.15),(-.0,-.15)) if t>.7 else ((-.03,-.3),(-.03,.3)),smile=-.3,op=.9*(1.9<t<2.6),head=(.16*(t<1.6),0,.10+.10*a))
        for i,b in enumerate(B): d=SM(R(t,.0,.3))-SM(R(t,2.9,3.2));b['e'].location=((-.28,.30)[i],-.62+.26*d,1.10-.44*d) if d<.97 else (0,0,-9);b['e'].rotation_euler=(0,.10*math.sin(t*8+i),0);lk(b,-.8 if i else .6,.8)
        r.hand(0,(-.24,-.38,.52),rot=(-.5,.5,0));r.hand(1,(.24,-.38,.52) if t<q else (.42,-.22,.90),rot=(-.5,-.5,0) if t<q else (0,w*3,0));r.pose(look=(-.9,0),lid=lid(t,0,0,1.2),brow=((.12,.34),(.12,-.34)) if t<1.0 else ((.10,.05),(.10,-.05)),smile=-1 if t<1.0 else 1.5,head=(0,.015*math.sin(t*30)*(t<1),.12))
    return f,(0,5.2)
def L23():   # he did it
    deck();r=Raccoon((0,.0,0),0);wig(r);e,l,B=crate((-1.15,-.05,0),1.0,None,2,2,3);l.rotation_euler=(-.5,0,0);S1=sailor((1.55,.75,0),-.45,1.0,'teal');cv((0,-4.0,1.55),(0,0,1.18),42,(0,-.2,1.2),5);finish();q=g('d5','he')
    def f(t):
        s=math.sin(t*1.5);k=t>q-.1;j=abs(math.sin((t-q)*5.5))*k;r.root.location.z=.16*j;r.hand(0,(-.44,-.18,.44+.56*k),rot=(0,-.3+.3*math.sin(t*12)*k,0));r.hand(1,(.44,-.18,.44+.56*k),rot=(0,.3+.3*math.sin(t*12)*k,0));r.pose(look=(0,.1),lid=(1,1) if k else lid(t,.05,.05,1.2),brow=((.10,-.05),(.10,.05)),smile=1.5,op=1.3*k,head=(-.10*k,.05*s,.10*math.sin(t*6)*k));idle(S1);S1.pose(look=(-.8,0),lid=(.35,.35),brow=((0,0),(.09,0)),smile=-.2,head=(0,.05*s,.10))
        for i,b in enumerate(B): b['e'].location.z=.40+.05*abs(math.sin(t*7+i));lk(b,.6,.2)
    return f,(0,4.5)
def L24():   # dying cactus, 3 months
    deck();e,l,B=crate((.55,-.30,0),1.35,None,3,2,3,wilt=True);l.rotation_euler=(-1.9,0,0);r=Raccoon((-.75,.0,0),.35);wig(r);fan=cyl((0,0,0),.20,.012,PAR(),ol=.006,rot=(math.pi/2,0,0));cv((0,-4.0,1.55),(0,0,1.08),42,(0,-.2,1.1),5);finish()
    def f(t):
        w=math.sin(t*15);r.hand(1,(.50,-.34,.56+.06*w),rot=(-.3,.6+.3*w,0));C.view_layer.update();p=r.arm[1]['h'].matrix_world.translation;fan.location=(p.x+.10,p.y-.05,p.z+.18);fan.rotation_euler=(math.pi/2,.4+.45*w,0);r.hand(0,(-.36,-.28,.60),rot=(-.4,.7,0));r.pose(look=(.8,-.7),lid=lid(t,.05,.05,1.6,3.8),brow=((.10,.38),(.10,-.38)),smile=-1.3,op=.6*(t<1.2 and int(t*8)%2),head=(.08,0,.24))
        for i,b in enumerate(B): b['e'].rotation_euler=(.10,.35*(1 if i else -1),0);lk(b,0,-.6+.3*math.sin(t*2))
    return f,(0,5.0)
def L25():   # sailor: isn't that illegal
    deck();e,l,B=crate((-.05,-.45,0),1.20,None,3,2,3);l.rotation_euler=(-1.9,0,0);r=Raccoon((-1.05,.10,0),.35);wig(r);S1=sailor((1.10,.10,0),-.35,1.05,'teal');cv((0,-4.0,1.55),(0,0,1.12),42,(0,-.2,1.2),5);finish();q=g('e2','one');q2=g('e2',"isn't")
    def f(t):
        u=SM(R(t,q-.2,q+.8));S1.root.location.x=2.5-1.4*u;S1.root.location.z=.04*abs(math.sin(t*9))*(0<u<1);k=t>q2-.1;S1.hand(0,(-.44,-.36,.56),rot=(-.3,-1.2,0),point=k) if k else S1.hand(0,(-.38,-.28,.80),rot=(-.3,.6,0));S1.hand(1,(.40,-.12,.2),rot=(0,-2.4,0));S1.pose(look=(-.7,-.7) if not k else (-.9,.05),lid=lid(t,.15,.15,3.0),brow=((.02,-.1),(.10,-.1)),smile=-.3,op=.8*abs(math.sin(t*13))*(k and t<q2+1.0),head=(.10*(not k),0,-.14))
        r.hand(0,(-.36,-.30,.48),rot=(-.4,.4,0));r.hand(1,(.36,-.30,.48),rot=(-.4,-.4,0));r.pose(look=(.5,-.8) if t<q else (.9,.1),lid=lid(t,0,0,1.3),brow=((.05,.1),(.05,-.1)) if not k else ((.14,.3),(.14,-.3)),smile=.6 if t<q else -.2 if not k else -1.4,head=(.06*(t<q),0,.20))
        for i,b in enumerate(B): b['e'].location.z=(.40 if t<q2 else .40-.22*SM(R(t,q2+.4,q2+.8)));lk(b,.8,.2)
    return f,(0,5.6)
def L26():   # everybody turns
    deck();Q=[sailor((-1.15,.35,0),.25,1.0,'tan'),sailor((0,.05,0),0,1.12,'teal'),sailor((1.15,.35,0),-.25,1.0,'red')];cv((0,-3.8,1.55),(0,0,1.20),42,(0,-.2,1.3),5);finish()
    def f(t):
        for i,r in enumerate(Q): u=back(R(t,.15+.16*i,.45+.16*i));r.root.rotation_euler=(0,0,(.25,0,-.25)[i]+2.5*(1-u));idle(r);r.pose(look=(0,0),lid=(.36,.36),brow=((-.03,-.3),(-.03,.3)),smile=-.9,head=(.04,0,0))
    return f,(0,2.1)
def L27():   # medicine for gout, fake recipe
    deck();r=Raccoon((0,.0,0),0);wig(r);s=scroll(None,(0,0,0),.40,.56);S1=sailor((-1.45,.45,0),.5,1.0,'tan');S2=sailor((1.45,.45,0),-.5,1.0,'teal');cv((0,-3.9,1.55),(0,0,1.18),42,(0,-.2,1.3),5);finish();q=g('e4','he');q2=g('e4','and')
    def f(t):
        k=t>q-.1;r.hand(0,(-.36,-.44,.62) if k else (-.38,-.30,.70),rot=(-.6,.3,0));r.hand(1,(.42,-.26,.92+.05*math.sin(t*9)) if k else (.38,-.30,.70),rot=(-.1,.2,0),point=k);C.view_layer.update();p=r.arm[0]['h'].matrix_world.translation;s.location=(p.x+.02,p.y-.10,p.z+.02-9*(not k));s.rotation_euler=(-.1,.06*math.sin(t*4),.15);r.pose(look=(-.5,-.6) if k and math.sin(t*3)>0 else (0,0),lid=lid(t,.1,.1,1.4,3.1),brow=((.10,.05),(.10,-.05)),smile=.6 if t<q2 else 1.3,op=.35+.7*abs(math.sin(t*12)) if t<q2-.2 else 0,head=(-.04,.03*math.sin(t*6),.10*math.sin(t*4)))
        for x,sx in((S1,1),(S2,-1)): y=t>q2-.3;x.hand(0,(-.30,-.38,.86) if not y else (-.40,-.12,.2),rot=(-.3,.6,0));idle(x,1);x.pose(look=(.8*sx,.0),lid=lid(t,.25,.25,2.0+sx*.2),brow=((.0,-.1),(.10,-.1)) if not y else ((.09,0),(.09,0)),smile=-.5 if not y else 1.0,op=.6*(y and t<q2+.5),head=(.03+.14*math.sin(t*9)*y,0,.12*sx))
    return f,(0,5.2)
def beach():
    world((.40,.74,.94),(1,.92,.78),1.0);sun((.8,.25,.6),3.8);plane((0,30,-.02),(160,54),mat('sea',(.05,.46,.60),.18,spec=.9,noise=1.2),rot=(0,0,0));plane((0,-1,0),(40,8.6),mat('sandb',(.96,.84,.60),.95,noise=3),rot=(0,0,0))
    for x in(-1.4,1.2): box((x*3,3.35,.01),(6.4,.35,.03),mat('foam',(1,1,1),.8,noise=6),ol=0,rot=(0,0,.05*x),bev=.01)
    for x,y,l in((-2.9,1.8,.5),(3.1,2.0,-.4),(4.3,2.8,-.6)):
        P=[(x+l*k*.28*k*.35,y,.62*k) for k in range(6)];tube(P,.11,mat('trunk',(.52,.36,.22),.9),ol=0);tx,ty,tz=P[-1]
        for k in range(8): a=k*.785;tube([(tx,ty,tz),(tx+.6*math.cos(a),ty+.4*math.sin(a),tz+.28),(tx+1.2*math.cos(a),ty+.8*math.sin(a),tz-.25)],.055,mat('leaf',(.16,.52,.26),.7,noise=4))
    area((-2.4,-3.4,2.8),(0,0,1),70,1.6,(1,.92,.80))
def L28():   # most plants look terrible, some bugs alive
    beach();e,l,B=crate((.55,-.30,0),1.35,None,3,0,3,wilt=True);l.rotation_euler=(-1.9,0,0);b=arms(bug((.42,-.55,.55),1.7));b2=bug((.95,-.50,.50),1.3);r=Raccoon((-.80,.0,0),.35);wig(r);cv((0,-4.0,1.55),(0,0,1.08),42,(0,-.2,1.1),5);finish();q=g('f1','most');q2=g('f1','but');q3=g('f1','alive')
    def f(t):
        u=back(R(t,q2+.3,q2+.6));b['e'].location.z=.36+.42*u;v=back(R(t,q3-.1,q3+.15));b2['e'].location.z=.30+.42*v;b['e'].rotation_euler=(0,1.2*(1-SM(R(t,q3-.3,q3)))*(1)+.12*math.sin(t*6)*(t>q3),0);b['a'].rotation_euler=(0,.9*math.sin(t*14)*(t>q3-.2),0);lk(b,-.7*(t>q3),.1);k=t>q3-.05;r.hand(0,(-.38,-.24,.40+.50*k),rot=(-.2,-.3,0));r.hand(1,(.40,-.28,.50+.40*k),rot=(-.2,.3,0));r.pose(look=(0,.3) if t<q-.2 else (.8,-.6),lid=lid(t,.05,.05,2.0,5.2),brow=((.09,0),(.09,0)) if t<q or k else ((.09,.38),(.09,-.38)),smile=1.0 if t<q-.2 else -1.3 if not k else 1.5,op=1.3*(k and t<q3+.8),head=(.06*(t>q),0,.05 if t<q else .24))
    return f,(0,8.6)
def L29():   # royal garden
    garden(15,4);e,P=nopal((-1.15,.25,0),1.10,4,3);nopal((1.45,.35,0),1.10,4,6,-.1);r=Raccoon((.12,-.25,0),0);wig(r);md=cyl((0,-.345,.34),.10,.03,GO(),r.body,rot=(math.pi/2-.1,0,0),ol=.005);tube([(-.16,-.27,.56),(0,-.335,.42),(.16,-.27,.56)],.022,mat('ribr',(.80,.10,.14),.6),r.body);K=Raccoon((2.9,.0,0),-.3,1.1,coat='purple');crown(K);robe(K);rr=random.Random(3);B=[]
    for k in range(16): x=(-1.15 if k%2 else 1.45)+rr.uniform(-.42,.42);z=rr.uniform(.45,1.55);B.append((bug((x,-.02 if k%2 else .06,z),.62),2.6+.13*k))
    cv((0,-4.0,1.50),(0,0,1.08),42,(0,-.2,1.2),5);finish();q=g('f2','the',1);q3=g('f2','he')
    def f(t):
        a=SM(R(t,.0,.6))-SM(R(t,q-.4,q+.2));K.root.location.x=2.9-1.75*a;K.hand(0,(-.44,-.32,.62),rot=(-.3,-.9,0));idle(K,1);K.pose(look=(-.8,0),lid=(.25,.25),smile=1.0,op=.6*abs(math.sin(t*12))*(t<2.4),head=(0,0,-.15))
        for i,(b,t0) in enumerate(B): v=back(R(t,t0,t0+.2));b['e'].scale=(.62*max(v,.001),)*3;b['e'].rotation_euler=(1.3+.12*math.sin(t*8+i),0,.25*math.sin(t*5+i));lk(b,math.sin(t*2+i),0)
        k=t>q3-.1;w=.05*math.sin(t*10);r.hand(0,(-.36,-.24,.18) if not k else (-.44,-.18,.95+w),rot=(0,1.9,0) if not k else (0,0,0));r.hand(1,(.36,-.24,.18) if not k else (.44,-.18,.95-w),rot=(0,-1.9,0) if not k else (0,0,0));r.pose(look=(.8,0) if t<2.2 else (-.8*math.cos(t*2),-.1),lid=lid(t,.12,.12,1.4,4.0),brow=((.08,-.05),(.08,.05)),smile=1.4,op=1.0*(k and t<q3+.7),head=(-.06,0,.06*math.sin(t*3)))
    return f,(0,6.8)
def L30():   # quiet: hat, dry cactus
    desert(18,True,True);nopal((-.85,.35,0),1.10,0,3,0,m=mat('cwilt2',(.56,.48,.34),.9,noise=6));e,l,B=crate((.55,-.05,0),1.15,None,0,0,3);w=mat('wig',(.95,.94,.92),.9,noise=16);h=empty((.55,-.05,.60));sph((0,0,.06),(.27,.22,.17),w,h,ol=.010)
    for sx in(-1,1):
        for z in(-.02,): cyl((.27*sx,-.02,z),.065,.20,w,h,rot=(math.pi/2,0,0),ol=.007,bev=.02,seg=20)
    b=bug((-.45,-.75,0),1.0);lv=[sph((0,0,-9),(.035,.012,.05),mat('dlf',(.70,.52,.30),.9),ol=.003,seg=12) for _ in range(8)];cv((0,-4.4,1.35),(0,0,.80),41,(0,-.1,.8),5);finish()
    def f(t):
        for k,o in enumerate(lv): p=(t*.16+k*.13)%1;o.location=(-1.9+4.6*p+.2*math.sin(t+k),-.6+.35*(k%3),1.5-1.3*p+.12*math.sin(t*2+k));o.rotation_euler=(t*1.5+k,t+k,0)
        b['e'].location.x=-.45+.05*t;b['e'].rotation_euler=(0,0,.5);b['e'].scale=(1,1,.94+.03*math.sin(t*2));lk(b,.6,.4)
    return f,(0,7.3)
def L31():   # modern kitchen: candy, yogurt, ice cream
    kit(11);I=[gummy((-1.0,-.42,1.0),.66),yog((-.32,-.48,.80),1.25)];ic=empty((.36,-.44,.80));cyl((0,0,.10),.17,.20,mat('ygc'),ic,ol=.006,r2=.20);sph((0,0,.26),(.17,.17,.15),mat('ygp',(.98,.56,.66),.35),ic,ol=.006);sph((.05,0,.40),(.12,.12,.11),mat('icc2',(.98,.40,.46),.35),ic,ol=.006);sph((.05,-.02,.52),.04,RDc(),ic,ol=.004,seg=14);I.append(ic);r=Raccoon((-.30,.62,.18),0);p=empty((1.08,-.40,1.22));box((0,.05,0),(.80,.09,.86),mat('pkr',(.92,.16,.22),.3,spec=.6),p,ol=.012,bev=.03);label(p,(0,-.005,0),.70,.72);cv((.05,-3.5,1.62),(.08,0,1.20),40,(0,-.3,1.2),4);finish();T0=[g('g1',w) for w in('candy','yogurt','ice')];q=g('g1','find');Z=[o.location.z for o in I]
    def f(t):
        for o,z,t0 in zip(I,Z,T0): o.location.z=z+1.0*(1-R(t,t0-.2,t0-.02))**2+.04*math.sin(math.pi*R(t,t0,t0+.25));o.rotation_euler=(0,0,.2*math.sin(t*2))
        u=back(R(t,q-.15,q+.15));p.location.x=1.08+1.4*(1-u);k=sum(t>x for x in T0);r.hand(0,(-.40,-.28,.46),rot=(-.6,.2,0));r.hand(1,(.44,-.32,.56) if t>q else (.40,-.28,.46),rot=(-.4,.8 if t>q else -.2,0),point=t>q);r.pose(look=((0,-.7,0,.5)[min(k,3)],-.8) if t<q else (1,-.1),lid=lid(t,.05,.05,1.2,5.5),brow=((.08,.1),(.08,-.1)),smile=-.4,op=0,head=(.10*(t<q),0,(0,-.18,0,.16)[min(k,3)] if t<q else .24))
    return f,(0,6.9)
def L32():   # label macro + bug
    kit(13);p=empty((0,-.30,1.22));box((0,.05,0),(2.1,.09,1.5),mat('pkr',(.92,.16,.22),.3,spec=.6),p,ol=.012,bev=.03);label(p,(0,-.005,0),1.86,1.28);gl=magn(None,2.0);b=arms(bug((0,0,-9),2.6));cv((0,-3.9,1.60),(0,0,1.50),39,(0,-.4,1.3),5);finish();q=g('g2','but');q2=g('g2','that')
    def f(t):
        u=SM(R(t,.0,.6));w=SM(R(t,q,q+.5));gl.location=(-1.4+1.4*u+1.7*w,-.62,1.24+.02*math.sin(t*3));gl.rotation_euler=(0,.3*(1-u)+.4*w,0);v=back(R(t,q2-.05,q2+.25));b['e'].location=(.0,-.46,1.30+.42*v) if v>0 else (0,0,-9);wob(b,t,0,.6);b['a'].rotation_euler=(0,.9*math.sin(t*14),0);lk(b,0,.1);p.rotation_euler=(0,.01*math.sin(t*2),0)
    return f,(0,5.1)
def L33():   # grocery bag
    world((.50,.78,.96),(1,.92,.80),1.0);street();bg_=empty((0,0,0));m=mat('pbag',(.80,.62,.40),.85,noise=8);box((0,0,.26),(.46,.30,.52),m,bg_,ol=.010,bev=.01);b=arms(bug((0,-.05,.50),1.25,bg_));gummy((-.13,.0,.56),.30,bg_);sph((.15,.02,.55),(.09,.09,.10),mat('apl',(.90,.12,.12),.3),bg_,ol=.004,seg=18);r=Raccoon((0,0,0),1.0);area((-2.4,-3.4,2.8),(0,0,1),70,1.6,(1,.92,.80));cv((0,-4.2,1.45),(0,0,1.05),42,(0,-.2,1.1),6);finish()
    def f(t):
        x=-1.25+.52*t;s=math.sin(t*8);r.root.location=(x,0,.05*abs(s));r.root.rotation_euler=(0,.04*s,.75)
        for i,l in enumerate(r.legs): l.rotation_euler=(.55*math.sin(t*8+math.pi*i),0,0)
        r.hand(0,(-.24,-.48,.40),rot=(-1.0,.4,0));r.hand(1,(.24,-.48,.40),rot=(-1.0,-.4,0));C.view_layer.update();p=(r.arm[0]['h'].matrix_world.translation+r.arm[1]['h'].matrix_world.translation)/2;bg_.location=(p.x+.10,p.y-.10,p.z-.16);bg_.rotation_euler=(0,.04*s,.45);k=t>2.1;b['e'].location.z=.42+.16*back(R(t,1.6,1.9));b['a'].rotation_euler=(0,.9*math.sin(t*14),0);lk(b,0,.2);r.pose(look=(.2,.1) if not k else (.4,-1),lid=lid(t,.12,.12,1.0),brow=((.05,0),(.05,0)) if not k else ((.13,.2),(.13,-.2)),smile=1.2 if not k else -.5,op=.9*(k and t<3.2),head=(-.03+.15*k,0,-.30))
    return f,(0,4.5)
def L34():
    kit(7);r=Raccoon((-.38,.55,.16),0);b=arms(bug((.42,-.42,.80),1.9));gummy((1.05,-.36,.98),.62);yog((-1.15,-.36,.80),1.1);cv((0,-3.3,1.58),(0,0,1.22),40,(0,-.2,1.3),4);finish();P=2.4
    def f(t):
        q=t%P;c=.5-.5*math.cos(2*math.pi*q/P);b['e'].location.z=.80+.08*abs(math.sin(2*math.pi*q/P*2));b['a'].rotation_euler=(0,.9*math.sin(2*math.pi*q/P*5),0);lk(b,-.4*c,.1);b['e'].rotation_euler=(0,.12*math.sin(2*math.pi*q/P*2),.2*c);r.hand(1,(.42,-.34,.44+.16*c),rot=(-.3,.8,0));r.hand(0,(-.38,-.28,.40),rot=(-.5,.3,0));r.pose(look=(.8*c,-.4*c),lid=(1,1) if 1.6<q<1.72 else (.08,.08),brow=((.05+.05*c,.1),(.05,-.2)),smile=1.0-.8*c,head=(.03,0,.14*c))
    return f,(0,P)
S={k:v for k,v in globals().items() if k[0]=='L' and k[1:].isdigit()}
