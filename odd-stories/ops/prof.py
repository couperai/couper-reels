from shots import *
import time
t=time.time();a,b,fn=SH['s8'];s=reset();f=fn();print('PBUILD',time.time()-t,len(D.objects),sum(len(o.data.polygons) for o in D.objects if o.type=='MESH'))
def go(lbl,w,h,sm,n,dn=True):
    s.render.resolution_x,s.render.resolution_y=w,h;s.cycles.samples=sm;s.cycles.use_denoising=dn;f(n/15);t=time.time();bpy.ops.render.render();print('P',lbl,round(time.time()-t,1),flush=True)
go('first tiny',64,36,1,1);go('tiny',64,36,1,2);go('540 s8 nodn',960,540,8,3,False);go('540 s8 dn',960,540,8,4)
for o in D.objects:
    for m in o.modifiers: pass
dg=C.evaluated_depsgraph_get();
import bpy
C.view_layer.update()
# bake modifiers to plain meshes
for o in list(D.objects):
    if o.type in('MESH','CURVE') and (o.modifiers or o.type=='CURVE'):
        pass
go('tiny again',64,36,1,5)
s.render.use_persistent_data=False;go('tiny nopersist',64,36,1,6)
