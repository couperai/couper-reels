from d28 import *
import d28
SNW=lambda:mat('snw',(.90,.94,1),.8,noise=1.2)
def barkm(cold=False): return mat('barkc' if cold else 'bark',(.40,.38,.46) if cold else (.50,.34,.23),.9,noise=9)
def yard(mode='day',house=True,seed=3):
    if mode=='day': world((.36,.66,.94),(1,.94,.84),1.0);sun((.80,.45,.9),4.0,(1,.90,.70))
    elif mode=='gold': world((.98,.62,.30),(1,.86,.56),1.0);sun((1.0,0,1.15),4.6,(1,.80,.46))
    else: world((.03,.07,.20),(.14,.24,.46),.75);sun((.7,-.3,-.7),1.0,(.6,.76,1))
    plane((0,8,0),(80,60),SNW(),rot=(0,0,0));r=random.Random(seed)
    if house:
        for x,c in((-4.4,(.72,.24,.20)),(4.6,(.30,.48,.58))):
            m=mat('hs%d'%int(x),c,.7,noise=2);box((x,11,1.3),(3.4,2.6,2.6),m,ol=.02,bev=.01)
            for sx in(-1,1): box((x+.95*sx,11,3.1),(2.5,3.1,.14),SNW(),ol=.02,rot=(0,.62*sx,0),bev=.02)
            for sx in(-1,1): box((x+.8*sx,9.68,1.5),(.7,.04,.8),mat('winw',(1,.80,.42),.4,em=2.2 if mode=='night' else .8),ol=.012,bev=0)
            box((x,9.68,.85),(.6,.05,1.5),mat('dr',(.20,.13,.10),.6),ol=.012,bev=.01)
    for k in range(14):
        x,y=r.uniform(-11,11),r.uniform(12,20);h=r.uniform(2.2,4.4)
        for q in range(3): cyl((x,y,h*(.30+.24*q)),h*(.30-.07*q),h*.36,mat('fir2',(.12,.34,.30),.9),r2=.02,ol=.02,seg=12)
    for k in range(14): x,y=r.uniform(-5,5),r.uniform(2.5,8);sph((x,y,-.05),(r.uniform(.5,1.2),r.uniform(.4,.8),r.uniform(.12,.28)),SNW(),ol=.008,seg=24)
def trunk(loc,R_=.42,H_=4.2,m=None,split=False,twigs=True,par=None):
    e=empty(loc,par);m=m or barkm();N=56;Z=26;vs=[];fs=[];rr=random.Random(7);ph=[rr.uniform(0,6) for _ in range(9)]
    def rad(a,z): return R_*(1+.55*math.exp(-z*3.2)+.030*math.sin(9*a+ph[0]+.8*math.sin(z*3))+.018*math.sin(17*a+ph[1]+1.5*z))
    for j in range(Z+1):
        z=H_*j/Z
        for i in range(N): a=2*math.pi*i/N;q=rad(a,z);vs.append((q*math.cos(a),q*math.sin(a),z))
    for j in range(Z):
        for i in range(N): fs.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    o=fin(mesh('tr',vs,fs),m,e,.012)
    for k in range(34):
        a=rr.uniform(3.3,6.1);z=rr.uniform(.2,H_-.3);q=rad(a,z);h=rr.uniform(.12,.36);tube([(q*1.005*math.cos(a),q*1.005*math.sin(a),z),(q*1.01*math.cos(a+.03),q*1.01*math.sin(a+.03),z+h/2),(q*1.005*math.cos(a),q*1.005*math.sin(a),z+h)],.010,mat('bdk',(.22,.14,.10),.95),e)
    sph((0,-.05,0),(R_*2.3,R_*2.0,.13),SNW(),e,ol=.006,seg=30);return e
def crk(par,R_,z0,z1,w,seed=2):   # jagged crack on the front; returns setter 0..1
    r=random.Random(seed);n=15;L=[];zs=[z0+(z1-z0)*k/n for k in range(n+1)];xs=[r.uniform(-.055,.055)*(1 if k%2 else -1) for k in range(n+1)];Q=empty((0,0,0),par);P=[]
    for nm,m,kx,dy in(('o',mat('wood',(.96,.76,.46),.6,noise=12),1.45,0),('i',mat('crb',(.10,.05,.04),.9),.80,-.012)):
        vs=[];fs=[]
        for k in range(n+1): hw=w*kx*math.sin(math.pi*(k+.35)/(n+.7))**.7;y=-R_*(1+.55*math.exp(-zs[k]*3.2))*1.035-.012+dy;vs+=[(xs[k]-hw,y,zs[k]),(xs[k]+hw,y,zs[k])]
        for k in range(n): fs.append((2*k,2*k+1,2*k+3,2*k+2))
        o=fin(mesh('ck',vs,fs),m,Q,0,False);P.append((o,[tuple(v.co) for v in o.data.vertices]))
    def st(u,up=1.0):
        for o,V0 in P:
            for v,c in zip(o.data.vertices,V0): k=(c[2]-z0)/(z1-z0);g=max(0,min(1,(u*1.6-abs(k-.35))*3));X=xs[min(n,round(k*n))];v.co.x=X+(c[0]-X)*g
            o.data.update()
    st(0);return st
def branches(e,z=2.6,snow=True):
    for sx,zz,l in((-1,2.3,1.3),(1,2.7,1.2),(-1,3.2,1.0),(1,3.5,1.0)):
        tube([(0,0,zz),(.5*l*sx,-.05,zz+.35),(l*sx,-.1,zz+.55)],.075,barkm(),e)
        if snow: tube([(.25*l*sx,-.02,zz+.30),(.55*l*sx,-.05,zz+.46),(l*sx,-.1,zz+.62)],.055,SNW(),e)
def suncam(): pass
def shades(r):
    m=BK()
    for sx in(-1,1): sph((.165*sx,-.415,.375),(.135,.045,.105),mat('dkg',(.03,.04,.05),.08,spec=.9),r.head,ol=.006,seg=24)
    box((0,-.445,.40),(.12,.02,.025),m,r.head,ol=0,bev=.005)
def bottle(par,s=1):
    e=empty((0,0,0),par);e.scale=(s,)*3;cyl((0,0,0),.10,.30,mat('ssb',(1,.62,.12),.3,spec=.6),e,ol=.007,bev=.03);cyl((0,0,.185),.055,.08,mat('ssc',(1,.97,.92),.35),e,ol=.006,bev=.01);box((0,-.098,0),(.13,.012,.17),mat('cream2',(1,.95,.86),.6),e,ol=.002,bev=.004);sign3('SPF',(0,-.108,.03),.062,(.9,.35,.05),e,.001);sign3('TREE',(0,-.108,-.035),.050,(.10,.40,.36),e,.001);return e
def chunks(n,seed,ctr): 
    f=chips(n,seed,mat('bark',(.50,.34,.23),.9,noise=9),.06);g_=chips(n,seed+1,SNW(),.05)
    def h(t): f(t,ctr,1.9,2.6);g_(t,(ctr[0],ctr[1]+.1,ctr[2]+.7),1.7,2.6)
    return h
def TA():
    yard();e=trunk((-.05,.0,0),.46,4.6);branches(e);st=crk(e,.46,.35,2.7,.17);r=Raccoon((.95,-.55,0),-.35);furhat(r);scarf(r);ch=chunks(20,3,(-.05,-.6,1.45));area((-2.4,-3.4,2.8),(0,0,1),70,1.6,(1,.92,.80));cv((.18,-4.3,1.32),(.20,0,1.30),46,(.2,-.5,1.3),6);finish()
    def f(t):
        u=R(t,.06,.26);st(back(u));k=math.exp(-4*max(0,t-.06))*(t>.05);e.rotation_euler=(0,.05*k*math.sin(t*46),0);ch(t-.07);j=R(t,.10,.62);r.root.location=(.95+.22*SM(j),-.55,.42*math.sin(math.pi*j));r.root.rotation_euler=(0,-.10*math.sin(math.pi*j),-.35);w=.10*math.sin(t*22);r.hand(0,(-.44,-.22,.95+w),rot=(0,0,0));r.hand(1,(.44,-.22,.95-w),rot=(0,0,0));r.pose(look=(-.9,.1),lid=(0,0),brow=((.13,.25),(.13,-.25)),smile=-1,op=1.6+.3*math.sin(t*24),head=(-.02,.10*math.sin(t*18),-.12))
        for i,l in enumerate(r.legs): l.rotation_euler=(.6*math.sin(math.pi*j)*(1 if i else -1),0,0)
    return f,(0,1.4)
def TB():
    yard();e=trunk((0,.0,0),.62,4.6);st=crk(e,.62,.55,2.35,.26,5);st(1);r=Raccoon((-1.05,-.35,.05),.7,1.05);furhat(r);scarf(r);dr=chips(14,6,SNW(),.03);area((-2.4,-3.4,2.8),(0,0,1),70,1.6,(1,.92,.80));cv((-.12,-3.0,1.36),(-.16,0,1.32),50,(-.2,-.6,1.3),4);finish()
    def f(t):
        st(.9+.10*math.sin(t*16));dr((t*1.1)%1.1,(.1,-.7,2.2),.8,2.0);u=back(R(t,0,.3));r.root.location.x=-1.55+.62*u;r.hand(0,(-.40,-.24,.40),rot=(-.3,0,0));r.hand(1,(.42,-.36,.72),rot=(-.3,.6,0),point=True);r.pose(look=(.8,.2+.3*math.sin(t*5)),lid=(0,0),brow=((.12,.1),(.12,-.1)),smile=-.5,op=.8+.3*math.sin(t*19),head=(-.05+.06*math.sin(t*7),0,.18+.10*math.sin(t*5)))
    return f,(0,1.3)
def TC():   # sounds like a gunshot, how?
    yard();e=trunk((.62,.55,0),.46,4.6);branches(e);st=crk(e,.46,.35,2.7,.17);st(1);r=Raccoon((-.36,-.35,0),.12);furhat(r);scarf(r);area((-2.4,-3.4,2.8),(0,0,1),70,1.6,(1,.92,.80));cv((.0,-3.9,1.3),(0,0,1.22),50,(-.2,-.4,1.2),5);finish();q=tm('tree','a','but')
    def f(t):
        if t<q-.1: r.hand(0,(-.42,-.16,1.02),rot=(0,.8,0));r.hand(1,(.42,-.16,1.02),rot=(0,-.8,0));r.pose(look=(.5*math.sin(t*6),0),lid=(.05,.05) if t>.35 else (1,1),brow=((.10,.2),(.10,-.2)),smile=-.7,head=(.04,.03*math.sin(t*20),.12*math.sin(t*3)),squash=.97)
        else: u=back(R(t,q-.1,q+.2));r.hand(0,(-.40,-.12,.16+.1*u),rot=(0,2.4,0));r.hand(1,(.18,-.50,.52+.1*u),rot=(-.3,-.5,0),point=True);r.pose(look=(.7,.7),lid=lid(t,.2,.05,3.0),brow=((-.02,-.15),(.11,-.05)),smile=-.2,head=(-.06,0,.20+.04*math.sin(t*3)))
    return f,(0,4.4)
def TD():   # sun warms one side
    yard('gold');e=trunk((.10,.1,0),.52,4.6);s=sph((-2.5,6.0,3.4),.95,mat('sunb',(1,.80,.24),em=5),ol=0,seg=30);th=empty((.10,-.62,1.55));cyl((0,0,0),.075,1.05,mat('thw',(1,.98,.94),.25,spec=.7),th,ol=.010,bev=.03);sph((0,-.01,-.60),.14,RDc(),th,ol=.010);me_=cyl((0,-.074,-.45),.034,1,RDc(),th,ol=0);r=Raccoon((-.98,-.55,0),.35);furhat(r);scarf(r);area((-3.4,-1.6,2.2),(0,0,1.4),260,1.0,(1,.66,.24));cv((-.25,-4.1,1.42),(-.28,0,1.42),50,(0,-.4,1.3),6);finish()
    def f(t):
        u=SM(R(t,.2,2.0));me_.scale.z=.12+.78*u;me_.location.z=-.48+(.12+.78*u)/2;s.scale=(1+.05*math.sin(t*6),)*3;r.hand(0,(-.46,-.10,.62+.05*math.sin(t*3)),rot=(0,-.6,0));r.hand(1,(.46,-.10,.62-.05*math.sin(t*3)),rot=(0,.6,0));r.pose(look=(0,.3),lid=(1,1),brow=((.06,.1),(.06,-.1)),smile=1.3,head=(-.10,0,.10*math.sin(t*2)))
    return f,(0,2.8)
def TE():   # night: outside freezes and shrinks, inside warm (cutaway)
    yard('night');w=empty((0,0,0));o=trunk((0,.2,0),.62,2.0,barkm(True));cyl((0,.2,2.005),.62,.05,mat('ringo',(.60,.74,.92),.5),ol=.012,seg=56);ci=cyl((0,.2,2.03),.50,.06,mat('ringi',(1,.60,.22),.5,em=1.0),ol=.008,seg=56)
    for k in range(3): tor((0,.2,2.062),.14+.12*k,.012,mat('rgl',(.80,.34,.10),.6),ol=0)
    fr=[cyl((.64*math.cos(a),.2+.64*math.sin(a),1.9-.12*(k%3)),.05,.34+.10*(k%2),mat('icc',(.76,.92,1),.06,spec=1,em=.25),rot=(math.pi,0,0),r2=.003,ol=.004,seg=10) for k,a in enumerate([3.3+.28*k for k in range(11)])];r=Raccoon((.0,1.28,1.12),0);furhat(r);scarf(r);area((-2,-3.2,3.4),(0,0,1.6),110,1.4,(.62,.80,1));area((0,.1,3.4),(0,.1,2),34,.7,(1,.62,.26));cv((0,-3.3,2.85),(0,.2,1.80),50,(0,-.1,2),5);finish();q=tm('tree','c','the',1);b=tm('tree','c','it')
    def f(t):
        u=SM(R(t,tm('tree','c','shrinks')-.4,tm('tree','c','shrinks')+.2));o.scale=(1-.035*u,1-.035*u,1);g=R(t,.3,1.6)
        for c in fr: c.scale=(1,1,max(.02,g))
        ci.scale=(1+.03*math.sin(t*5)*(t>q),)*2+(1,);k=.03*math.sin(t*34);r.hand(0,(-.30+k,-.34,.42),rot=(-.6,.9,0));r.hand(1,(.30+k,-.34,.42),rot=(-.6,-.9,0));r.pose(look=(0,-1),lid=lid(t,.15,.15,2.2,4.4),brow=((.06,.30),(.06,-.30)),smile=-.6,op=.35 if int(t*14)%2 else .1,head=(.16+k*.3,0,k))
    return f,(0,6.4)
def TF():   # pulls... pulls... and
    yard('night');e=trunk((0,.1,0),.60,4.6,barkm(True));st=crk(e,.60,.7,2.3,.24,5);R1=Raccoon((-.98,-.35,0),.95,.92,coat='teal');R2=Raccoon((.98,-.35,0),-.95,.92,coat='teal')
    for x in(R1,R2): furhat(x)
    rp=mat('rope',(.80,.66,.42),.9);a1=tube([(-.7,-.6,.8),(-.5,-.65,1.0),(-.20,-.66,1.2)],.022,rp);a2=tube([(.7,-.6,.8),(.5,-.65,1.0),(.20,-.66,1.2)],.022,rp);ch=chunks(20,4,(0,-.7,1.45));area((-2,-3.4,3),(0,0,1.2),120,1.4,(.70,.84,1));area((2.4,-3,2),(0,0,1),60,1.4,(1,.76,.5));cv((0,-4.3,1.45),(0,0,1.30),48,(0,-.5,1.2),6);finish();p1=tm('tree','d','pulls');p2=tm('tree','d','pulls',1);sn=tm('tree','d','and...') if any(w[0].lower().startswith('and...') for w in AL28['tree']['L']['d']) else 2.8;sn+=.55
    def f(t):
        u=.35*SM(R(t,p1-.1,p1+.3))+.45*SM(R(t,p2-.1,p2+.4));bang=t>=sn;v=back(R(t,sn,sn+.15));st(max(.10*u,v));e.rotation_euler=(0,.006*math.sin(t*60)*u*(not bang)+.05*math.exp(-5*max(0,t-sn))*bang*math.sin(t*44),0);ch(t-sn);fl=SM(R(t,sn,sn+.4))
        for r,sx,a in((R1,-1,a1),(R2,1,a2)):
            r.root.location.x=sx*(.98+.10*u+.5*fl);r.root.location.z=.35*math.sin(math.pi*fl);r.root.rotation_euler=(0,sx*(.16*u+.9*fl),-sx*.95)
            for i in(0,1): r.hand(i,((-.12,.12)[i],-.50,.62+.05*i),rot=(-1,0,0))
            r.pose(look=(0,.1),lid=(1,1) if u>.1 and not bang else (.1,.1),brow=((-.03,-.3),(-.03,.3)) if not bang else ((.12,.2),(.12,-.2)),smile=-1,op=1.5 if bang else 0,head=(.05+.03*math.sin(t*30)*u,0,0));C.view_layer.update();h=r.arm[1]['h'].matrix_world.translation;P=a.data.splines[0].points;q=(h.x*.55+sx*-.0,-.62,h.z*.6+.45);P[0].co=(*h,1);P[1].co=(*q,1);P[2].co=(sx*.16*(1-fl)+sx*.8*fl,-.70,1.2-.3*fl,1)
    return f,(0,4.2)
def TG():   # sunscreen
    yard();e=trunk((.70,.45,0),.44,4.6);branches(e);r=Raccoon((-.22,-.30,0),0);shades(r);b=bottle(None,1.25);area((-2.4,-3.4,2.8),(0,0,1),80,1.6,(1,.92,.80));cv((.02,-3.7,1.28),(.02,0,1.18),50,(0,-.4,1.2),5);finish();q=tm('tree','e','sunscreen')
    def f(t):
        u=back(R(t,q-.15,q+.1));r.hand(1,(.36,-.42,.30+.55*u),rot=(-.2,.2,0));C.view_layer.update();h=r.arm[1]['h'].matrix_world.translation;b.location=(h.x+.02,h.y-.08,h.z+.20-3*(u<.02));b.rotation_euler=(0,.12*math.sin(t*5),0);r.hand(0,(-.40,-.16,.30),rot=(0,1.6,0));s=t>q+1.0;r.pose(look=(0,0),lid=(0,0),brow=((.03,.05),(.03+.09*s,-.05)),smile=1.0 if not s else .4,head=(.02,0,-.10+.18*s+.03*math.sin(t*3)))
    return f,(0,3.9)
def TH():   # paint + rays bounce
    yard();e=trunk((.18,.1,0),.50,4.6);wh=mat('wpnt',(1,.99,.96),.55);P=[]
    N=48;Z=20;vs=[];fs=[]
    for j in range(Z+1):
        z=.12+1.9*j/Z
        for i in range(N): a=2*math.pi*i/N;q=.50*(1+.55*math.exp(-z*3.2))*1.055;vs.append((q*math.cos(a),q*math.sin(a),z))
    for j in range(Z):
        for i in range(N): fs.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    pt=fin(mesh('pt',vs,fs),wh,e,.004);Z0=[tuple(v.co) for v in pt.data.vertices];r=Raccoon((-.82,-.42,0),.75);br=empty((0,0,0));cyl((0,0,-.10),.022,.30,WD(),br,ol=.005);box((0,0,.10),(.20,.07,.10),ST(),br,ol=.006,bev=.01);box((0,0,.19),(.19,.06,.12),wh,br,ol=.005,bev=.02);bk=cyl((-.28,-.95,.17),.16,.32,ST(),ol=.010);cyl((-.28,-.95,.325),.145,.03,wh,ol=0)
    ry=[tube([(0,0,0),(.1,0,0),(.2,0,0)],.028,mat('ray',(1,.76,.16),em=2.6)) for _ in range(5)];area((-2.4,-3.4,2.8),(0,0,1),80,1.6,(1,.92,.80));cv((-.05,-4.1,1.32),(-.08,0,1.25),50,(0,-.4,1.2),6);finish();q=tm('tree','f','away')
    def f(t):
        u=SM(R(t,0,1.7));top=.12+1.9*u
        for v,c in zip(pt.data.vertices,Z0): v.co.z=min(c[2],top+.05*math.sin(9*math.atan2(c[1],c[0])))
        pt.data.update();y=top+.0 if u<1 else 1.6;sw=.12*math.sin(t*12)*(u<1);r.hand(1,(.42+sw*.3,-.42,min(1.15,.25+.95*u)),rot=(-.2,.4,0));C.view_layer.update();h=r.arm[1]['h'].matrix_world.translation;br.location=(h.x+.05,h.y-.05,h.z+.14);br.rotation_euler=(0,.5,0);r.hand(0,(-.40,-.16,.26),rot=(0,2.2,0));r.pose(look=(.5,.2+.6*u),lid=lid(t,.1,.1,2.4),brow=((.05,.05),(.05,-.05)),smile=1.0,head=(-.08*u,0,.10*math.sin(t*3)))
        for k,o in enumerate(ry):
            p=((t*.95+k*.2)%1.0);z=.75+.28*k;A=V((1.9,-1.6,z+1.0));B=V((.52,-.55,z));Cc=V((1.7,-1.5,z-.55));g=lambda s:A.lerp(B,s*2) if s<.5 else B.lerp(Cc,(s-.5)*2);on=t>1.0
            for i,s in enumerate((p,min(1,p+.09),min(1,p+.18))): o.data.splines[0].points[i].co=(*(g(s) if on else V((0,0,-9))),1)
    return f,(0,4.9)
def painted(e,R_,top=1.85):
    N=48;Z=20;vs=[];fs=[]
    for j in range(Z+1):
        z=.12+(top-.12)*j/Z
        for i in range(N): a=2*math.pi*i/N;q=R_*(1+.55*math.exp(-z*3.2))*1.062+.004;vs.append((q*math.cos(a),q*math.sin(a),z+(.04*math.sin(9*a) if j==Z else 0)))
    for j in range(Z):
        for i in range(N): fs.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    return fin(mesh('pt',vs,fs),mat('wpnt',(1,.99,.96),.55),e,.004)
def TI():   # row of white trees with sunglasses
    yard(seed=5);X=(-1.25,0.02,1.30);E_=[]
    for k,x in enumerate(X):
        y=.5+.0*k;e=trunk((x,y,0),.34,4.6);painted(e,.34);g=empty((0,-.40,1.42),e)
        for sx in(-1,1): sph((.125*sx,0,0),(.12,.045,.085),mat('dkg',(.03,.04,.05),.08,spec=.9),g,ol=.006,seg=22)
        box((0,-.02,.025),(.10,.02,.022),BK(),g,ol=0,bev=.004);tube([(-.10,-.02,-.24),(0,-.05,-.29),(.10,-.02,-.24)],.012,BK(),g);E_.append((e,g))
    r=Raccoon((.62,-.75,0),0,.92);shades(r);area((-2.4,-3.4,2.8),(0,0,1),80,1.6,(1,.92,.80));cv((.0,-4.9,1.28),(0,0,1.18),50,(0,-.3,1.2),7);finish();q=tm('tree','g',"they're")
    def f(t):
        for i,(e,g) in enumerate(E_): u=back(R(t,q-.15+.16*i,q+.10+.16*i));g.location.z=1.42+1.7*(1-u);g.hide_render=False;e.rotation_euler=(0,.045*math.sin(t*4.4+i*.6)*(t>q),0);[setattr(c,'hide_render',t<q-.15+.16*i) for c in g.children]
        r.hand(0,(-.34,-.34,.44),rot=(-.6,.9,0));r.hand(1,(.34,-.32,.38),rot=(-.6,-.9,0));r.pose(look=(0,0),lid=(0,0),brow=((.03,0),(.03,0)),smile=1.1,head=(.03,0,.14*math.sin(t*4.4)),squash=1+.02*math.sin(t*8.8))
    return f,(0,4.4)
def TZ():
    yard();e=trunk((.66,.35,0),.40,4.6);painted(e,.40);r=Raccoon((-.28,-.30,0),.05);furhat(r);scarf(r);area((-2.4,-3.4,2.8),(0,0,1),80,1.6,(1,.92,.80));cv((.0,-3.8,1.28),(0,0,1.18),50,(0,-.4,1.2),5);finish();P=2.4
    def f(t):
        q=t%P;c=.5-.5*math.cos(2*math.pi*q/P);r.hand(1,(.52,-.12,.72+.10*c),rot=(0,.9,0));r.hand(0,(-.42,-.20,.90),rot=(0,-.2+.6*math.sin(2*math.pi*q/P*3),0));r.pose(look=(0,0),lid=(1,1) if 1.5<q<1.62 else (.08,.08),brow=((.05+.03*c,.08),(.05+.03*c,-.08)),smile=1.2,head=(.02,0,.10*math.sin(2*math.pi*q/P)))
    return f,(0,P)
S=dict(TA=TA,TB=TB,TC=TC,TD=TD,TE=TE,TF=TF,TG=TG,TH=TH,TI=TI,TZ=TZ)
