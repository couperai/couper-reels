import d26,sh
from d26 import *
sh.W_,sh.H_=1080,1920
for n,t in(('PA',1.0),('WA',1.0)):
    s,f,a=vs(n);s.render.resolution_x,s.render.resolution_y=1080,1920;f(t);rend(s,f'/home/claude/odd/d26/cv_{n}.png',None,12)
