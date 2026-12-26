# LOOK v2: physical versions of the 30 render keywords. call look.upgrade(rain=bool) after a set is built, look.grade(img) on the final frame
import bpy,math,random
from mathutils import Vector as V
import lib
from lib import mat,box,cyl,sph,tor,area,empty,D,C
def _bump(m,scale,strength,dist=.01,kind='noise'):
    n=m.node_tree.nodes;l=m.node_tree.links;b=n.get('Principled BSDF')
    if not b: return
    tc=n.new('ShaderNodeTexCoord');t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=4;l.new(tc.outputs['Object'],t.inputs['Vector']);h=t.outputs[0]
    if kind=='brick':
        k=[x for x in n if x.type=='TEX_BRICK']
        if k: s=n.new('ShaderNodeMath');s.operation='SUBTRACT';s.inputs[0].default_value=1;l.new(k[0].outputs['Fac'],s.inputs[1]);a=n.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.18;l.new(h,a.inputs[0]);l.new(s.outputs[0],a.inputs[2]);h=a.outputs[0]
    p=n.new('ShaderNodeBump');p.inputs['Strength'].default_value=strength;p.inputs['Distance'].default_value=dist;l.new(h,p.inputs['Height']);l.new(p.outputs[0],b.inputs['Normal'])
def _rough(m,a,z,scale):   # roughness variation
    n=m.node_tree.nodes;l=m.node_tree.links;b=n.get('Principled BSDF');tc=n.new('ShaderNodeTexCoord');t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=3;l.new(tc.outputs['Object'],t.inputs['Vector']);r=n.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.35;r.inputs['From Max'].default_value=.65;r.inputs['To Min'].default_value=a;r.inputs['To Max'].default_value=z;l.new(t.outputs[0],r.inputs['Value']);l.new(r.outputs[0],b.inputs['Roughness'])
def _wet(m,dark=.42,scale=.55):   # wet darkening + puddles + reflections
    n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];src=b.inputs['Base Color'].links;hs=n.new('ShaderNodeMixRGB');hs.blend_type='MULTIPLY';hs.inputs[0].default_value=1;hs.inputs[2].default_value=(dark,dark*1.02,dark*1.10,1)
    if src: l.new(src[0].from_socket,hs.inputs[1])
    else: hs.inputs[1].default_value=b.inputs['Base Color'].default_value
    l.new(hs.outputs[0],b.inputs['Base Color']);b.inputs['Specular IOR Level'].default_value=.9
    tc=n.new('ShaderNodeTexCoord');t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;l.new(tc.outputs['Object'],t.inputs['Vector'])
    r=n.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.44;r.inputs['From Max'].default_value=.56;r.inputs['To Min'].default_value=.04;r.inputs['To Max'].default_value=.30;l.new(t.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Roughness'])
    f=n.new('ShaderNodeTexNoise');f.inputs['Scale'].default_value=18;l.new(tc.outputs['Object'],f.inputs['Vector']);k=n.new('ShaderNodeBump');k.inputs['Distance'].default_value=.02;l.new(f.outputs[0],k.inputs['Height']);q=n.new('ShaderNodeMapRange');q.inputs['From Min'].default_value=.44;q.inputs['From Max'].default_value=.56;q.inputs['To Min'].default_value=.03;q.inputs['To Max'].default_value=.35;l.new(t.outputs[0],q.inputs[0]);l.new(q.outputs[0],k.inputs['Strength']);l.new(k.outputs[0],b.inputs['Normal'])
def rain(n=1100,seed=3,box_=((-4,4),(-2.2,6),(0,5))):   # streaks as one mesh; move it by frames for animation
    r=random.Random(seed);vs=[];fs=[]
    for _ in range(n):
        x,y,z=[r.uniform(*q) for q in box_];L=r.uniform(.10,.26);w=.0018+.0008*max(y+2,0);dx=.05*L;i=len(vs);vs+=[(x-w,y,z),(x+w,y,z),(x+w+dx,y,z+L),(x-w+dx,y,z+L)];fs.append((i,i+1,i+2,i+3))
    me=D.meshes.new('rain');me.from_pydata(vs,[],fs);o=D.objects.new('rain',me);C.scene.collection.objects.link(o);m=mat('rainm',(.80,.90,1),.2,em=.85);bs=m.node_tree.nodes['Principled BSDF'];bs.inputs['Alpha'].default_value=.34;me.materials.append(m);o.visible_shadow=False;return o
def drops(n=26,seed=5,xr=(-2.2,2.2),yr=(-2.4,1.2),z=.012):   # ripples + splash crowns
    r=random.Random(seed);w=mat('watr',(.75,.88,.95),.05,spec=1,em=.10)
    for _ in range(n):
        x,y=r.uniform(*xr),r.uniform(*yr);R=r.uniform(.04,.15)
        for q in(1,.55): tor((x,y,z),R*q,.0035,w,ol=0,scale=(1,1,.5))
        if r.random()<.55:
            for k in range(7): a=k*.9+x;sph((x+.045*math.cos(a),y+.045*math.sin(a),z+.03+.02*r.random()),(.006,.006,.011),w,ol=0,seg=8)
def shops(seed=4):   # warm interiors: shelves, bottles, lamps in every shop window
    r=random.Random(seed);wd=mat('shelf',(.34,.19,.09),.6);L=mat('lampw',(1,.86,.55),.3,em=2.4)
    for o in [o for o in D.objects if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name=='shop']:
        bb=[o.matrix_world@V(c) for c in o.bound_box];x0,x1=min(c.x for c in bb),max(c.x for c in bb);y=min(c.y for c in bb)-.03;z0=min(c.z for c in bb)
        if y>20 or y<0 or abs((x0+x1)/2)>12: continue
        box(((x0+x1)/2,y,z0+.22),(x1-x0,.05,.44),wd,ol=0,bev=0)
        for z in(.72,1.12): box(((x0+x1)/2,y,z0+z),(x1-x0,.04,.035),wd,ol=0,bev=0)
        x=x0+.12
        while x<x1-.1:
            for z in(.74,1.14):
                if r.random()<.72: h=r.uniform(.12,.26);c=r.randrange(6);box((x,y-.01,z0+z+h/2),(r.uniform(.06,.13),.05,h),mat(f'gd{c}',[(.55,.20,.10),(.12,.34,.30),(.70,.42,.10),(.30,.14,.10),(.62,.56,.40),(.18,.26,.38)][c],.4),ol=0,bev=0)
            x+=r.uniform(.15,.26)
        for q in range(3): sph((x0+(q+.5)*(x1-x0)/3,y-.03,z0+1.52),(.09,.05,.06),L,ol=0,seg=16)
def upgrade(wet=False):
    C.view_layer.update();shops();M=lib.MAT;s=C.scene;s.cycles.glossy_bounces=2;s.cycles.max_bounces=3
    for k,m in list(M.items()):
        if k in('fur','mask','cream'): _bump(m,46,.22,.010)
        elif k.startswith('coat') : _rough(m,.24 if wet else .34,.46 if wet else .58,5);
        elif k.startswith('br'): _bump(m,9,.7,.03,'brick');_rough(m,.35 if wet else .7,.7 if wet else .95,1.4)
        elif k in('pole','steel','yel','boot'): _rough(m,.12,.42,7)
        elif k.startswith('aw'): _bump(m,60,.2,.006)
        if wet and k in('road','walk','curb','zebra','joint'): _wet(m,.40 if k!='zebra' else .72,.55 if k!='road' else .8)
        elif k in('road','walk'): _bump(m,22,.35,.02);_rough(m,.6,.95,2)
def grade(im,warm=1.0,bloom=1.0,gain=1.0):   # bloom + colour grade, uint8 BGR in/out
    import cv2,numpy as np
    if gain!=1: im=cv2.convertScaleAbs(im,alpha=gain)
    h,w=im.shape[:2];sm=cv2.resize(im,(w//4,h//4),interpolation=cv2.INTER_AREA);hi=cv2.subtract(sm,(150,150,150,0));g=cv2.addWeighted(cv2.GaussianBlur(hi,(0,0),6),.75*bloom,cv2.GaussianBlur(hi,(0,0),22),.65*bloom,0);im=cv2.add(im,cv2.resize(g,(w,h)))
    x=np.arange(256)/255.;c=x+.055*np.sin((x-.5)*2*np.pi)*(1);S=lambda lo,hi_:np.clip((c+lo*(1-x)**2+hi_*x**2)*255,0,255).astype(np.uint8)
    return cv2.LUT(im,np.dstack([S(.022,-.020*warm),S(.004,.0),S(-.010,.022*warm)]).reshape(256,1,3).transpose(0,1,2))
