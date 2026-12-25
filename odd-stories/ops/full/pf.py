from sh import *
d,a,b,s,f=setup('A1');D=b-a;c=s.cycles
def go(l,smp=3):
    f(go.t);go.t+=.1;s.render.use_border=False;c.samples=smp;s.render.filepath=f'/home/claude/odd/full/pf_{l}.png';t=time.time();bpy.ops.render.render(write_still=True);print('P',l,round(time.time()-t,2),flush=True)
go.t=1.0
go('warm',1);go('s1',1);go('s3',3)
c.denoising_quality='FAST';go('s3fast',3);c.use_denoising=False;go('s3nodn',3);c.use_denoising=True
c.transparent_max_bounces=3;go('tr3',3)
s.camera.data.dof.use_dof=False;go('nodof',3)
for o in D_.objects:
    m=o.modifiers.get('ol')
    if m: m.show_render=False
go('nool',3)
c.max_bounces=1;c.diffuse_bounces=0;c.glossy_bounces=0;go('b0',3)
print('threads',s.render.threads,c.debug_use_spatial_splits)
