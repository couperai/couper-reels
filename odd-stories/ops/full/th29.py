import sys,d27,sh,d28,d28l
from d28l import *
from th28 import grip,shout,W
O='/home/claude/odd/d28/th/'
def sweat(r,n=4):
    C.view_layer.update();M=r.head.matrix_world
    for i in range(n): s=sph(M@V(((-.40,.42,-.30,.33)[i],-.30,(.42,.36,.16,.60)[i])),(.030,.022,.042),mat('swt',(.70,.90,1),.05,spec=1,em=.4),ol=.004,seg=14)
def lights(k=1):
    area((-2.2,-3.4,3.4),(0,-.6,1.2),230*k,1.4,(1,.92,.80));area((2.6,-3,1.8),(.4,-.6,1.1),80*k,1.8,(1,.80,.55));area((-1.6,2.4,3.4),(-.5,.6,1.8),280,1.2,(1,.60,.30));area((2.4,1.6,2.6),(.4,-.7,1.2),220,1,(.45,.95,1))
def box_():
    world((.16,.62,.66),(.06,.26,.30),1.1);plane((0,3.2,2),(16,9),mat('bk',(.08,.46,.50),.95,noise=2))
    r=Raccoon((.80,-.30,.42),-.12,1.12);bighat(r);r.bag=None
    e,l,B=crate((.34,-1.10,.16),1.62,None,0,0,2);l.rotation_euler=(-.42,0,0);box((.34,-1.10,.44),(1.40,.80,.05),mat('drk',(.03,.015,.02),1),ol=0)
    bs=[bug((x,y,z),s) for x,y,z,s in((-.08,-1.16,.70,1.9),(.36,-1.20,.68,2.2),(.78,-1.14,.70,1.8))]
    for i,b in enumerate(bs): lk(b,(-.5,-.7,-.4)[i],.5)
    G=guard((-1.40,.0,-.42),.42,1.42);lights()
    look.upgrade();cam((.0,-4.6,1.72),(-.06,0,1.30),37,dof=(.2,-.9,1.2),f=8)
    r.pose(look=(-.95,.0),lid=(0,0),brow=((.14,.38),(.14,-.38)),smile=-1.3,op=0,head=(.04,.03,.12));G.pose(look=(.8,-.65),lid=(.32,.32),brow=((-.05,-.36),(-.05,.36)),smile=-.7,head=(.14,0,.05))
    C.view_layer.update();M=l.matrix_world;grip(G,1,(-.24,-1.42,1.22),(1.2,0,.2),1.15);W(r,1,(.98,-1.1,1.14),rot=(-1.2,0,0));W(r,0,(.50,-1.1,1.16),rot=(-1.2,0,0));sweat(r)
def chew():
    world((.16,.62,.66),(.06,.26,.30),1.1);plane((0,3.2,2),(16,9),mat('bk',(.08,.46,.50),.95,noise=2))
    r=Raccoon((1.02,.0,-.62),-.22,1.74);r.bag=None;c=gummy((.12,-.95,.92),1.30);b=arms(bug((.10,-.92,1.16),2.5));lk(b,.7,.4);b['a'].rotation_euler=(0,.5,0);lights()
    look.upgrade();cam((.05,-4.4,1.50),(.0,0,1.50),40,dof=(.2,-.9,1.4),f=8)
    r.pose(look=(-.95,-.25),lid=(0,0),brow=((.14,.36),(.14,-.36)),smile=-1.2,op=1.9,head=(.04,.05,-.16));shout(r,1.6,1.9);W(r,0,(.10,-.88,.60),rot=(-.3,0,0));W(r,1,(1.62,-.55,.95),rot=(0,.4,0))
if __name__=='__main__':
    q=sys.argv[2]=='go'
    for n in sys.argv[1].split(','):
        reset();s=C.scene;s.render.image_settings.file_format='PNG';W_,H_=(1920,1080) if q else (640,360);s.render.resolution_x,s.render.resolution_y=W_,H_;sh.W_,sh.H_=W_,H_
        dict(box=box_,chew=chew)[n]();s.cycles.denoising_quality='HIGH';rend(s,O+f'{n}{"" if q else "_t"}.png',None,24 if q else 8);print('OK',n,flush=True)
