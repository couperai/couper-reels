from sh import *
os.makedirs('sp',exist_ok=True)
def sp(name,w,h,fn,camargs,smp=24):
    s=reset();s.render.film_transparent=True;s.render.resolution_x=w;s.render.resolution_y=h;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';world((.6,.72,.72),(.9,.85,.75),1.0);sun((.7,.2,.5),3.4);fn();cam(*camargs[:2],camargs[2]);s.cycles.samples=smp;s.render.filepath=f'{os.getcwd()}/sp/{name}.png';bpy.ops.render.render(write_still=True);print('SP',name,flush=True)
def rc(coat,pose,ex=None):
    def f():
        r=Raccoon((0,0,0),0,coat=coat);idle(r);pose(r)
        if ex: ex(r)
    return f
sp('c64',520,260,lambda:c64(0,0,1,'mint'),((.0,-9,1.0),(0,0,.62),88))
sp('cab',520,300,lambda:cab(0,0,1),((0,-9,1.1),(0,0,.72),100))
sp('btn',360,480,lambda:(box((0,0,0),(.26,.13,.34),Y(),ol=.010,bev=.035),tor((0,-.072,0),.085,.018,ST(),rot=(math.pi/2,0,0),ol=.005),cyl((0,-.085,0),.068,.06,ST(),rot=(math.pi/2,0,0),ol=.006,bev=.014)),((-.12,-2,.1),(0,0,0),150))
sp('thm',420,520,lambda:thermostat(0,0,0)[1](1),((-.2,-3,.1),(0,0,0),140))
sp('rteal',700,900,rc('teal',lambda r:(r.hand(0,(-.40,-.30,.42),rot=(0,.2,0)),r.hand(1,(.34,-.40,.44),rot=(0,0,0)),r.pose(look=(.3,-.1),lid=(.38,.38),brow=((0,.05),(0,-.05)),smile=.1,head=(0,.05,.12)),tkt(r.arm[1]['h'],(0,-.06,.20),'t_tk1.png',s=1.2))),((0,-6,1.0),(0,0,.98),112))
sp('rred',700,900,rc('red',lambda r:(r.hand(0,(-.36,-.42,.50),rot=(0,0,0)),r.hand(1,(.40,-.30,.62),rot=(0,.1,0)),r.pose(look=(-.3,0),lid=(.08,.08),brow=((.03,-.1),(.03,-.1)),smile=1.4,head=(-.04,-.06,-.12)),tkt(r.arm[0]['h'],(0,-.06,.20),'t_tk2.png',s=1.2))),((0,-6,1.0),(0,0,.98),112))
sp('rpress',760,900,rc('tan',lambda r:(r.hand(0,(-.30,-.40,.40),rot=(0,0,0)),r.hand(1,(.30,-.38,.46),rot=(0,.1,0),point=True),r.pose(look=(.6,.2),lid=(.2,.05),brow=((0,.1),(.05,-.15)),smile=.4,head=(0,.03,.2)),fedora(r),box((0,-.075,.10),(.30,.03,.36),mat('cream2',(1,.95,.86),.6),r.arm[0]['h'],ol=.008,bev=.01))),((0,-6,1.05),(0,0,1.05),104))
