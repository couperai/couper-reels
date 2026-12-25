import time
from lib import *
s=reset();world((.45,.78,.85),(.85,.93,.88),.9);sun((.75,.25,.5),3.2);s.render.resolution_x=1280;s.render.resolution_y=720
plane((0,0,0),(20,20),mat('g',(.72,.70,.66),noise=6),rot=(0,0,0))
r=Raccoon();r.hand(0,(-.42,-.15,.15));r.hand(1,(.30,-.42,.55),point=True);r.pose(lid=(.35,.1),brow=((0,.25),(.06,-.2)))
cam((-.5,-4.2,1.35),(0,0,.88),62)
s.render.filepath='/home/claude/odd/t1.png';t=time.time();bpy.ops.render.render(write_still=True);print('TIME',time.time()-t)
