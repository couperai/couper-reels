import sys,d27,sh,d27l
from d27l import *
d27.S27.update(d27l.S)
O='/home/claude/odd/d27/'
def TH(v=False):
    tent(6,throne=False);k=king((-.62,.28,.0),.38,1.42);r=hero((.80,-.30,0),-.14,s=1.0);r.bag.location=(0,0,9);b=empty((.80,-.92,.78));m=mat('lth',(.46,.25,.12),.55,noise=8);box((0,0,0),(.42,.20,.34),m,b,ol=.012,bev=.04);box((0,-.105,.05),(.44,.03,.20),mat('lth2',(.36,.18,.08),.5),b,ol=.008,bev=.02);box((0,-.02,-.18),(.35,.14,.02),mat('lthi',(.10,.05,.03),.9),b,ol=0,bev=0)
    for x,z,a in((.62,.36,.5),(1.0,.28,-.6)):
        q=empty((x,-1.0,z));q.rotation_euler=(1.0,0,a);w=mat('moth',(.90,.84,.70),.7);sph((0,0,0),(.02,.06,.02),mat('camd',(.52,.34,.18),.95),q,ol=.004,seg=12)
        for sx in(-1,1): sph((.075*sx,.01,.02),(.075,.06,.005),w,q,ol=.004,seg=16)
    area((-1.6,-2.8,1.0),(-.5,0,1.5),60,1.0,(1,.55,.25));look.upgrade()
    if v: k.root.location=(-.42,.55,.35);cam((.05,-4.1,1.60),(.08,0,1.34),50,dof=(.3,-.3,1.3),f=5);C.scene.camera.data.sensor_fit='HORIZONTAL'
    else: cam((.0,-3.35,1.52),(-.12,0,1.27),31,dof=(.1,-.2,1.3),f=5)
    k.hand(1,(.46,-.50,.60),rot=(-.2,.9,0),point=True);k.hand(0,(-.42,-.28,.62),rot=(-.4,.3,0));k.pose(look=(.75,-.45),lid=(.18,.18),brow=((-.05,-.40),(-.05,.40)),smile=-1.1,op=1.35,head=(.06,0,.10));C.view_layer.update()
    for i,sx in((0,-1),(1,1)): r.hand(i,r.body.matrix_world.inverted()@V((.80+sx*.26,-.86,.84)),rot=(-.8,.3*-sx,0))
    r.pose(look=(-.75,.45),lid=(0,0),brow=((.11,.32),(.11,-.32)),smile=-.9,op=0,head=(-.02,0,.06),ear=-.3)
for n in sys.argv[1:]:
    w=n=='TH';s=reset();s=C.scene;s.render.image_settings.file_format='PNG'
    if n in('TH','TV'): TH(n=='TV');f=None
    else: f,_=d27.S27[n]()
    W_,H_=(1920,1080) if w else (1080,1920);t='t' if len(sys.argv)<2 else 'c'
    s.render.resolution_x,s.render.resolution_y=W_,H_;sh.W_,sh.H_=W_,H_
    if f: f(1.6 if n=='BA' else 1.0)
    s.cycles.denoising_quality='HIGH';rend(s,O+f'cv_{n}.png',None,14);print('OK',n,flush=True)
