from shots import *
a,b,fn=SH['s8'];s=reset();f=fn();c=s.cycles
def go(lbl,w,h,sm,n,**k):
    for q,v in k.items(): setattr(c,q,v)
    s.render.resolution_x,s.render.resolution_y=w,h;c.samples=sm;f(n/15);s.render.filepath=f'/home/claude/odd/p_{lbl}.png';t=time.time();bpy.ops.render.render(write_still=True);print('P',lbl,round(time.time()-t,1),flush=True)
go('warm',64,36,1,1)
go('A_720_4_b3',1280,720,4,3,use_adaptive_sampling=False)
go('B_720_4_b1',1280,720,4,3,max_bounces=1,diffuse_bounces=1,glossy_bounces=1)
go('C_720_4_fastgi',1280,720,4,3,max_bounces=2,diffuse_bounces=1,glossy_bounces=1,use_fast_gi=True,ao_bounces_render=1,transparent_max_bounces=6)
go('D_720_3_q',1280,720,3,3,denoising_prefilter='FAST',denoising_quality='FAST',use_light_tree=False)
go('E_720_4_nolt',1280,720,4,3)
