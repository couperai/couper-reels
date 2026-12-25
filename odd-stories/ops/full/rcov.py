import rv,sys
from rv import *
for n,t,o in (('D2',1.7,'c1'),('D9',2.6,'c2')):
    d,a,b,s,f=vsetup(n);f(t);sh.W_,sh.H_=1080,1920;s.render.resolution_x,s.render.resolution_y=1080,1920;rend(s,f'/home/claude/odd/reel/{o}.png',None,8);sh.W_,sh.H_=720,1280
