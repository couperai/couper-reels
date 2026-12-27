import sys,d27,sh,d27l
from d27l import *
O='/home/claude/odd/d27/th/'
def moth(p,s=1,a=.4,tilt=1.0):
    q=empty(p);q.rotation_euler=(tilt,0,a);q.scale=(s,)*3;w=mat('moth',(.96,.90,.76),.7);sph((0,0,0),(.022,.07,.022),mat('camd',(.52,.34,.18),.95),q,ol=.005,seg=16)
    for sx in(-1,1): sph((.085*sx,.025,.02),(.085,.065,.006),w,q,ol=.006,seg=20,rot=(0,-.35*sx,.25*sx));sph((.06*sx,-.05,.015),(.055,.045,.006),w,q,ol=.006,seg=20,rot=(0,-.35*sx,0));tube([(.008*sx,.06,.01),(.03*sx,.11,.03)],.004,mat('camd'),q)
def circlet(r):
    for k in range(13):
        a=k*2*math.pi/13;cyl((.315*math.cos(a),.03+.29*math.sin(a),.93),.055,.20,GO(),r.head,r2=.012,ol=.008,seg=14);sph((.315*math.cos(a),.03+.29*math.sin(a),1.04),(.028,)*3,GO(),r.head,ol=.006,seg=12)
    tor((0,.03,.83),.32,.035,GO(),r.head,ol=.008)
def W(r,i,p,**k): C.view_layer.update();r.hand(i,r.body.matrix_world.inverted()@V(p),**k)
def tunnel(cz,a=1.02,b=.60,yr=-.86):
    N=72;vs=[];fs=[];R=[(yr,1.0),(yr-.25,1.05),(yr-.9,1.02),(yr-1.7,.95),(yr-2.8,.9)]
    for y,k in R:
        for i in range(N):
            t=2*math.pi*i/N;c,s=math.cos(t),math.sin(t);e=.62;w=1+.018*math.sin(5*t+y*3)+.012*math.sin(11*t+1);vs.append((a*k*w*math.copysign(abs(c)**e,c),y,cz+b*k*w*math.copysign(abs(s)**e,s)))
    for j in range(len(R)-1):
        for i in range(N): fs.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    o=mesh('tun',vs,fs);m=mat('lthin',(.34,.17,.08),.75,noise=9);o.data.materials.append(m);o.visible_shadow=False
    for p in o.data.polygons: p.use_smooth=True
    rim=[V(v) for v in vs[:N]]+[V(vs[0])];t=tube(rim,.045,mat('lrim',(.62,.34,.15),.5,noise=10));t.visible_shadow=False
    for i in range(0,N,2):
        p=rim[i];q=V((p.x*.985,p.y-.045,cz+(p.z-cz)*.985));d=(rim[i+1]-rim[i]);e=box(q,(.05,.02,.014),mat('stitch',(1,.86,.55),.7),ol=0,bev=0);e.rotation_euler=(0,-math.atan2(d.z,d.x),0)
def grip(r,i,p,rot,s=1.0):
    C.view_layer.update();A=r.arm[i];A['h'].location=r.body.matrix_world.inverted()@V(p);A['h'].rotation_euler=rot;A['h'].scale=(s,)*3
    for q in('u','l','e'): A[q].hide_render=True
def shout(r,sx=1.6,sz=2.0):
    r.open.scale=(sx,1.1,sz);r.open.location.z=-.05;sph((0,-.022,-.085),(.050,.012,.035),mat('tong',(.88,.30,.30),.4),r.mouth,ol=0,seg=16);box((0,-.022,.022),(.10,.012,.022),mat('teeth',(1,.98,.92),.3),r.mouth,ol=0,bev=.006)
def bagview(v=0):
    world((.16,.62,.66),(.05,.26,.30),1.0);cz=1.50
    k=king((-.47,.16,-.50),.20,1.46);circlet(k);r=hero((.60,-.10,.02),-.20,s=1.13);r.bag.location=(0,0,9)
    tunnel(cz,1.06,.62);moth((.13,-1.62,1.14),.85,.5,1.0)
    area((-1.8,-3.0,3.2),(0,-.3,1.4),190,1.2,(1,.90,.74));area((2.2,-2.6,2.2),(.4,-.3,1.3),70,1.6,(1,.80,.55));area((-1.4,2.0,3.2),(-.3,0,1.7),300,1.2,(1,.66,.28));area((1.8,2.0,3.0),(.5,0,1.5),240,1.2,(1,.75,.40));area((0,-3.0,.5),(0,-1.4,.9),14,1,(1,.7,.45))
    look.upgrade();cam((0,-3.10,1.36),(0,0,1.335),30.5,dof=(0,-.55,1.4),f=6)
    k.pose(look=(.45,-.45),lid=(.24,.24),brow=((-.075,-.50),(-.075,.50)),smile=-1.2,op=1.8,head=(.16,0,.06));shout(k)
    r.pose(look=(-.95,.30),lid=(0,0),brow=((.14,.36),(.14,-.36)),smile=-1.0,op=0,head=(.10,.06,.02),ear=-.4)
    grip(k,0,(-.70,-.90,.95),(1.9,0,.1),1.0);grip(r,1,(.62,-.90,.95),(1.9,0,-.1),1.0)
def secret(v=0):
    world((.16,.62,.66),(.06,.26,.30),1.1);plane((0,3.2,2),(16,9),mat('bk',(.08,.46,.50),.95,noise=2))
    k=king((-.80,.55,.0),.46,1.42);circlet(k);r=hero((.42,-.75,0),-.10,s=1.0);r.bag.location=(0,0,9)
    e=empty((-.16,-1.45,.66));e.rotation_euler=(.80,0,.10);L=mat('lth',(.56,.29,.12),.5,noise=8);
    lathe([(.0,-.22),(.20,-.21),(.27,-.08),(.25,.10),(.215,.20),(.245,.27),(.225,.275),(.19,.20),(.20,.0),(.0,-.12)],L,e,ol=.012);tor((0,0,.20),.222,.020,mat('stitch',(1,.80,.36),.5),e,ol=.005);sph((0,0,.02),(.19,.19,.10),mat('lthi',(.05,.025,.015),1),e,ol=0)
    moth((-.36,-1.95,1.02),.7,.5,1.1)
    area((-2.2,-3.4,3.4),(0,-.6,1.2),230,1.4,(1,.92,.80));area((2.6,-3,1.8),(.4,-.6,1.1),70,1.8,(1,.80,.55));area((-1.6,2.4,3.4),(-.5,.6,1.8),300,1.2,(1,.60,.30));area((2.4,1.6,2.6),(.4,-.7,1.2),220,1,(.45,.95,1))
    look.upgrade();cam((.12,-4.4,1.35),(.16,0,1.36),40,dof=(.4,-1.1,1.2),f=6)
    k.pose(look=(.6,-.7),lid=(.20,.20),brow=((-.06,-.42),(-.06,.42)),smile=-1.2,op=1.7,head=(.16,0,.10));shout(k,1.5,1.8)
    r.pose(look=(.0,.05),lid=(0,0),brow=((.13,.34),(.13,-.34)),smile=-.9,op=0,head=(-.02,0,.05),ear=-.3)
    W(r,1,(.40,-1.33,1.02),rot=(0,0,0),point=True);W(r,0,(-.02,-1.42,.50),rot=(-.6,0,0));W(k,1,(-.02,-.05,1.05),rot=(-1.3,0,.3))
if __name__=='__main__':
    q=sys.argv[2]=='go'
    for n in sys.argv[1].split(','):
        reset();s=C.scene;s.render.image_settings.file_format='PNG';W_,H_=(1920,1080) if q else (640,360);s.render.resolution_x,s.render.resolution_y=W_,H_;sh.W_,sh.H_=W_,H_
        dict(bag=bagview,secret=secret)[n]();s.cycles.denoising_quality='HIGH';rend(s,O+f'{n}{"" if q else "_t"}.png',None,24 if q else 8);print('OK',n,flush=True)
