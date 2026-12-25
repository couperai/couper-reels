import bpy,math,random
from mathutils import Vector as V, Matrix, Euler
D=bpy.data;C=bpy.context
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=C.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=20;c.use_adaptive_sampling=False;c.use_light_tree=False;c.denoising_prefilter='FAST';c.denoising_quality='BALANCED'
    c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=2;c.diffuse_bounces=1;c.glossy_bounces=1;c.transparent_max_bounces=8;c.transmission_bounces=1
    c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=3
    s.render.use_persistent_data=True;s.view_settings.view_transform='Standard';s.view_settings.look='None'
    s.world=D.worlds.new('w');s.world.use_nodes=True;MAT.clear()
    return s
MAT={}
def mat(name,col=(1,1,1),rough=.55,em=0,img=None,brick=None,spec=.35,noise=0):
    if name in MAT: return MAT[name]
    m=D.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF']
    lin=lambda c:tuple(((x/12.92) if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
    b.inputs['Base Color'].default_value=lin(col);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=spec
    src=None
    if img:
        t=n.new('ShaderNodeTexImage');t.image=D.images.load('//'+img if 0 else '/home/claude/odd/full/'+img,check_existing=True);src=t.outputs[0]
    if brick:
        tc=n.new('ShaderNodeTexCoord');k=n.new('ShaderNodeTexBrick');k.inputs['Color1'].default_value=lin(col);k.inputs['Color2'].default_value=lin(tuple(x*.82 for x in col));k.inputs['Mortar'].default_value=lin(tuple(min(1,x*1.25+.05) for x in col))
        k.inputs['Scale'].default_value=brick;mp=n.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(math.pi/2,0,0);l.new(tc.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],k.inputs[0]);src=k.outputs[0]
    if noise:
        t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=noise;r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin(tuple(x*.86 for x in col));r.color_ramp.elements[1].color=lin(tuple(min(1,x*1.08) for x in col));r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.65
        l.new(t.outputs[0],r.inputs[0]);src=r.outputs[0]
    if src: l.new(src,b.inputs['Base Color'])
    if em:
        m.cycles.emission_sampling='NONE'
        b.inputs['Emission Strength'].default_value=em
        if src: l.new(src,b.inputs['Emission Color'])
        else: b.inputs['Emission Color'].default_value=lin(col)
    MAT[name]=m;return m
def outline_mat():
    if 'OUT' in MAT: return MAT['OUT']
    m=D.materials.new('OUT');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear()
    o=n.new('ShaderNodeOutputMaterial');t=n.new('ShaderNodeBsdfTransparent');e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(.004,.014,.017,1)
    g=n.new('ShaderNodeNewGeometry');lp=n.new('ShaderNodeLightPath');s=n.new('ShaderNodeMath');s.operation='SUBTRACT';s.inputs[0].default_value=1;mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';x=n.new('ShaderNodeMixShader')
    l.new(g.outputs['Backfacing'],s.inputs[1]);l.new(s.outputs[0],mu.inputs[0]);l.new(lp.outputs['Is Camera Ray'],mu.inputs[1]);l.new(mu.outputs[0],x.inputs[0]);l.new(t.outputs[0],x.inputs[1]);l.new(e.outputs[0],x.inputs[2]);l.new(x.outputs[0],o.inputs[0]);MAT['OUT']=m;return m
def fin(o,m,par=None,ol=0,smooth=True):
    o.data.materials.clear();o.data.materials.append(m)
    if smooth: o.data.shade_smooth()
    if ol:
        o.data.materials.append(outline_mat());s=o.modifiers.new('ol','SOLIDIFY');s.thickness=ol;s.offset=1;s.use_flip_normals=True;s.material_offset=1;s.use_rim=False
        sc=max(abs(x) for x in o.scale)
    if par: o.parent=par
    return o
def mesh(name,verts,faces):
    me=D.meshes.new(name);me.from_pydata(verts,[],faces);me.update();o=D.objects.new(name,me);C.scene.collection.objects.link(o);return o
def bake(o):
    C.view_layer.update();o.data.transform(Matrix.Diagonal((*o.scale,1)));o.scale=(1,1,1);return o
import bmesh
def _o(bm,loc,rot):
    me=D.meshes.new('m');bm.to_mesh(me);bm.free();o=D.objects.new('o',me);C.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;return o
def sph(loc,scale,m,par=None,ol=.012,rot=(0,0,0),seg=40):
    sc=(scale,)*3 if isinstance(scale,(int,float)) else scale
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=1);bmesh.ops.scale(bm,vec=sc,verts=bm.verts);return fin(_o(bm,loc,rot),m,par,ol)
def cyl(loc,r,h,m,par=None,ol=.012,rot=(0,0,0),r2=None,seg=40,bev=0):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=h);o=_o(bm,loc,rot)
    if bev: b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4;b.limit_method='ANGLE'
    fin(o,m,par,ol,smooth=False)
    o.data.shade_smooth()
    for p in o.data.polygons:
        if len(p.vertices)>4: p.use_smooth=False
    return o
def box(loc,size,m,par=None,ol=.012,rot=(0,0,0),bev=.02):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=size,verts=bm.verts);o=_o(bm,loc,rot)
    if bev: b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    return fin(o,m,par,ol,smooth=bev>0)
def tor(loc,R,r,m,par=None,ol=.012,rot=(0,0,0),scale=(1,1,1),arc=1.0):
    A,B=48,16;v=[];f=[];nA=A if arc>=1 else int(A*arc)+1
    for i in range(nA):
        a=2*math.pi*i/A
        for j in range(B):
            q=2*math.pi*j/B;v.append(((R+r*math.cos(q))*math.cos(a)*scale[0],(R+r*math.cos(q))*math.sin(a)*scale[1],r*math.sin(q)*scale[2]))
    for i in range(A if arc>=1 else nA-1):
        for j in range(B): i2=(i+1)%nA;f.append((i*B+j,i2*B+j,i2*B+(j+1)%B,i*B+(j+1)%B))
    me=D.meshes.new('t');me.from_pydata(v,[],f);me.update();o=D.objects.new('t',me);C.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;return fin(o,m,par,ol)
def lathe(prof,m,par=None,ol=.012,seg=48,loc=(0,0,0),sy=1):
    v=[];f=[];k=len(prof)
    for i in range(seg):
        a=2*math.pi*i/seg
        for r,z in prof: v.append((r*math.cos(a),r*math.sin(a)*sy,z))
    for i in range(seg):
        for j in range(k-1): a=i*k+j;b=((i+1)%seg)*k+j;f.append((a,b,b+1,a+1))
    o=mesh('lathe',v,f);o.location=loc;s=o.modifiers.new('s','SUBSURF');s.levels=1;s.render_levels=1;return fin(o,m,par,ol)
def tube(pts,r,m,par=None,ol=0):
    c=D.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=5;c.use_fill_caps=True;s=c.splines.new('NURBS');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_endpoint_u=True;s.order_u=min(4,len(pts));s.resolution_u=10
    o=D.objects.new('tube',c);C.scene.collection.objects.link(o);c.materials.append(m)
    if par:o.parent=par
    return o
def plane(loc,size,m,rot=(math.pi/2,0,0),par=None):
    me=D.meshes.new('p');x,y=size[0]/2,size[1]/2;me.from_pydata([(-x,-y,0),(x,-y,0),(x,y,0),(-x,y,0)],[],[(0,1,2,3)]);u=me.uv_layers.new()
    for l,c in zip(u.data,((0,0),(1,0),(1,1),(0,1))): l.uv=c
    o=D.objects.new('p',me);C.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;return fin(o,m,par,0,False)
def empty(loc=(0,0,0),par=None):
    o=D.objects.new('e',None);C.scene.collection.objects.link(o);o.location=loc
    if par:o.parent=par
    return o
def cam(loc,tgt,lens=50,dof=None,f=2.8):
    s=C.scene
    if not s.camera: c=D.cameras.new('cam');o=D.objects.new('cam',c);C.scene.collection.objects.link(o);s.camera=o
    o=s.camera;o.location=loc;d=V(tgt)-V(loc);o.rotation_euler=d.to_track_quat('-Z','Y').to_euler();o.data.lens=lens
    if dof is not None: o.data.dof.use_dof=True;o.data.dof.focus_distance=(V(dof)-V(loc)).length;o.data.dof.aperture_fstop=f
    else: o.data.dof.use_dof=False
def sun(rot,e,col=(1,.93,.8),ang=.06):
    l=D.lights.new('s','SUN');l.energy=e;l.color=col;l.angle=ang;o=D.objects.new('s',l);C.scene.collection.objects.link(o);o.rotation_euler=rot;return o
def area(loc,tgt,e,size=1,col=(1,1,1)):
    l=D.lights.new('a','AREA');l.energy=e;l.size=size;l.color=col;o=D.objects.new('a',l);C.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
def spot(loc,tgt,e,ang=30,col=(1,.9,.7),blend=.4):
    l=D.lights.new('sp','SPOT');l.energy=e;l.spot_size=math.radians(ang);l.spot_blend=blend;l.color=col;l.shadow_soft_size=.05;o=D.objects.new('sp',l);C.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
def world(top,bot,st=1):
    w=C.scene.world;n=w.node_tree.nodes;l=w.node_tree.links;n.clear();o=n.new('ShaderNodeOutputWorld');b=n.new('ShaderNodeBackground');b.inputs[1].default_value=st
    t=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');lin=lambda c:tuple(x**2.2 for x in c)+(1,)
    r.color_ramp.elements[0].position=.0;r.color_ramp.elements[0].color=lin(bot);r.color_ramp.elements[1].position=.55;r.color_ramp.elements[1].color=lin(top)
    l.new(t.outputs['Generated'],s.inputs[0]);l.new(s.outputs[2],r.inputs[0]);l.new(r.outputs[0],b.inputs[0]);l.new(b.outputs[0],o.inputs[0])

class Raccoon:
    def __init__(s,loc=(0,0,0),rz=0,scale=1,coat=None):
        G=mat('fur',(.50,.47,.47),.8,noise=14);K=mat('mask',(.17,.15,.17),.75);W=mat('cream',(1,.92,.80),.75);O=mat('coat',(1,.58,.06),.38,spec=.5) if coat is None else mat('coat_%s'%coat,dict(teal=(.08,.52,.50),red=(.86,.22,.16),purple=(.48,.34,.70),navy=(.16,.26,.44),white=(.94,.92,.86),tan=(.72,.58,.40),green=(.34,.58,.28))[coat],.42,spec=.5);DK=mat('dark',(.10,.13,.15),.4)
        EW=mat('eyew',(1,.98,.93),.15,spec=.6);P=mat('pup',(.06,.035,.03),.1,spec=.8);HL=mat('hl',(1,1,1),.3,em=1.2);NO=mat('nose',(.05,.045,.05),.18,spec=.8);BT=mat('boot',(.06,.42,.41),.35,spec=.5);IN=mat('coatin',(.86,.42,.03),.6) if coat is None else mat('coatin_%s'%coat,tuple(x*.75 for x in dict(teal=(.08,.52,.50),red=(.86,.22,.16),purple=(.48,.34,.70),navy=(.16,.26,.44),white=(.94,.92,.86),tan=(.72,.58,.40),green=(.34,.58,.28))[coat]),.6)
        r=s.root=empty(loc);r.rotation_euler=(0,0,rz);r.scale=(scale,)*3
        b=s.body=empty((0,0,.30),r)
        # legs
        s.legs=[]
        for sx in(-1,1):
            e=empty((.15*sx,0,.34),r);cyl((0,0,-.12),.085,.26,K,e);sph((0,-.05,-.27),(.115,.17,.075),BT,e);cyl((0,0,-.19),.10,.13,BT,e,bev=.02);s.legs.append(e)
        # coat
        lathe([(.0,.0),(.40,.0),(.405,.04),(.37,.25),(.31,.46),(.22,.60),(.0,.64)],O,b,sy=.82)
        tor((0,-.0,.03),.385,.022,IN,b,ol=.006,scale=(1,.83,1))
        tube([(0,-.345,.02),(0,-.315,.25),(0,-.262,.45),(0,-.2,.57)],.008,DK,b)
        for z,y in((.14,-.335),(.29,-.308),(.43,-.268)): sph((.055,y,z),(.03,.016,.03),DK,b,ol=.004)
        for sx in(-1,1): box((.2*sx,-.285,.17),(.15,.03,.12),IN,b,ol=.007,rot=(-.12,0,.42*sx),bev=.015)
        tor((0,.03,.60),.225,.085,O,b,scale=(1.12,1,.85),rot=(.12,0,0)); sph((0,.2,.60),(.27,.17,.17),O,b)
        for sx in(-1,1): tube([(.09*sx,-.23,.60),(.10*sx,-.29,.52),(.095*sx,-.305,.40)],.011,DK,b);cyl((.095*sx,-.306,.39),.018,.05,DK,b,ol=.004)
        # tail
        s.tail=empty((0,.26,.12),b)
        for i in range(8): sph((.05*math.sin(i*.7),.06+.085*i,.03+.012*i*i),(.115+.02*math.sin(i*.45),.075,.115+.02*math.sin(i*.45)),K if i%2 else G,s.tail,ol=.008,seg=28)
        # arms
        s.arm=[]
        for sx in(-1,1):
            u=cyl((0,0,0),.082,1,O,b,r2=.075,ol=.01);l=cyl((0,0,0),.078,1,O,b,r2=.088,ol=.01);el=sph((0,0,0),.079,O,b,ol=.01,seg=24);sh=sph((.25*sx,-.0,.49),.095,O,b,ol=.01,seg=24)
            h=empty((0,0,0),b);sph((0,0,0),(.082,.082,.075),K,h,ol=.009,seg=28)
            fing=[]
            for k in range(3): fing.append(sph((-.045+.045*k,-.030,.066),(.024,.026,.045),K,h,ol=.006,seg=20))
            th=sph((-.07*sx,-.03,.02),(.026,.026,.045),K,h,ol=.006,seg=20,rot=(0,-.8*sx,0));idx=sph((-.045*sx,-.02,.125),(.030,.030,.085),K,h,ol=.006,seg=20);idx.hide_render=True
            s.arm.append(dict(u=u,l=l,e=el,h=h,sx=sx,f=fing,i=idx,t=th));
        # head
        h=s.head=empty((0,-.02,.66),b)
        sph((0,0,.36),(.44,.37,.36),G,h,seg=56)
        for sx in(-1,1):
            cyl((.40*sx,.0,.24),.17,.30,W,h,r2=.012,rot=(0,1.95*sx,0),ol=.01);cyl((.385*sx,.03,.36),.15,.26,G,h,r2=.012,rot=(0,1.62*sx,0),ol=.01)
            sph((.235*sx,-.135,.215),(.22,.20,.155),W,h,ol=.0)
            sph((.205*sx,-.235,.375),(.185,.13,.125),K,h,ol=0,rot=(0,.38*sx,.35*sx))
            sph((.185*sx,-.205,.505),(.17,.12,.052),W,h,ol=0,rot=(-.35,.30*sx,.3*sx))
            e=empty((.30*sx,.03,.66),h);e.rotation_euler=(0,.42*sx,0);sph((0,0,.02),(.145,.07,.175),G,e,seg=32);sph((0,-.032,.02),(.115,.05,.145),W,e,ol=0,seg=32);sph((0,-.058,.0),(.075,.035,.105),K,e,ol=0,seg=32);setattr(s,'earL' if sx<0 else 'earR',e)
        sph((0,-.215,.52),(.045,.13,.12),K,h,ol=0,rot=(.5,0,0))
        for x,rr,z in((-.06,-.35,.73),(.0,.0,.76),(.07,.3,.73)): cyl((x,-.02,z),.05,.15,G,h,r2=.005,rot=(0,rr,0),ol=.008)
        sph((0,-.33,.205),(.185,.17,.125),W,h,ol=.009)
        sph((0,-.495,.265),(.068,.05,.048),NO,h,ol=0)
        s.eye=[]
        for sx in(-1,1):
            e=empty((.165*sx,-.342,.375),h);sph((0,0,0),(.098,.062,.105),EW,e,ol=.008,seg=36);p=empty((0,0,0),e);sph((0,-.05,0),(.052,.022,.062),P,p,ol=0,seg=28);sph((-.018,-.071,.024),(.016,.007,.018),HL,p,ol=0,seg=16)
            lid=sph((0,-.002,0),(.112,.080,.118),K,e,ol=0,seg=32);bm=lid.data;
            import bmesh
            q=bmesh.new();q.from_mesh(bm);bmesh.ops.bisect_plane(q,geom=q.verts[:]+q.edges[:]+q.faces[:],plane_co=(0,0,0),plane_no=(0,0,1),clear_inner=True);q.to_mesh(bm);q.free()
            br=empty((.165*sx,-.375,.515),h);tube([(-.095,.012,-.008),(-.03,-.008,.016),(.035,-.008,.016),(.095,.016,-.008)],.021,NO,br)
            s.eye.append(dict(e=e,p=p,lid=lid,b=br,sx=sx))
        s.mouth=empty((0,-.455,.150),h);s.smile=tube([(x,-.45,.13) for x in(-.12,-.08,-.04,0,.04,.08,.12)],.0095,NO,h)
        s.open=sph((0,.012,-.02),(.052,.03,.045),mat('mo',(.35,.05,.05),.5),s.mouth,ol=.008,seg=24);s.open.hide_render=True
        for sx in(-1,1):
            for k in range(2): tube([(.12*sx,-.42,.21-.03*k),(.26*sx,-.40,.225-.055*k),(.37*sx,-.33,.25-.085*k)],.0035,W,h)
        s.pose()
    def setmouth(s,k):
        for p in s.smile.data.splines[0].points:
            x=p.co[0];z=.125+k*.05*((x/.12)**2-.45);q=max(1-(x/.185)**2-((z-.205)/.125)**2,.02);p.co=(x,-.33-.17*math.sqrt(q)-.006,z,1)
    def press(s,i,target,d,back=0,rootpad=.215):
        C.view_layer.update();M=s.body.matrix_world.inverted();d=V(d).normalized();dl=(M.to_3x3()@d).normalized();p=M@(V(target)-d*(rootpad+back))
        s.hand(i,p,rot=dl.to_track_quat('Z','Y').to_euler(),point=True)
    def seg(s,o,a,b):
        a=V(a);b=V(b);d=b-a;o.location=(a+b)/2;o.scale=(1,1,max(d.length,.01));o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    def hand(s,i,p,rot=(0,0,0),point=False,bend=1):
        A=s.arm[i];sh=V((.25*A['sx'],-.0,.49));p=V(p);L=.30;d=p-sh;dist=min(d.length,2*L-.002);p=sh+d.normalized()*dist
        hh=math.sqrt(max(L*L-(dist/2)**2,0));perp=V((A['sx']*.9,.25,-.9));perp=(perp-perp.project(d)).normalized();e=(sh+p)/2+perp*hh*bend
        s.seg(A['u'],sh,e);s.seg(A['l'],e,p);A['e'].location=e;A['h'].location=p;A['h'].rotation_euler=rot;A['i'].hide_render=not point
        for f in A['f']: f.scale=(1,1.25,.30) if point else (1,1,1)
    def pose(s,look=(0,0),lid=(.25,.25),brow=((0,0),(0,0)),smile=1,op=0,head=(0,0,0),squash=1,ear=0):
        for k,E in enumerate(s.eye):
            E['p'].location=(look[0]*.04,0,look[1]*.045);E['p'].rotation_euler=(0,0,look[0]*.25);E['lid'].rotation_euler=(-1.35+lid[k]*1.75,0,0)
            E['b'].location=(.165*E['sx'],-.375,.515+brow[k][0]);E['b'].rotation_euler=(0,brow[k][1]*E['sx'],0)
        s.setmouth(smile);s.open.hide_render=op<=0;s.open.scale=(1,1,max(op,.05));s.smile.hide_render=op>0
        s.head.rotation_euler=head;s.body.scale=(1/math.sqrt(squash),1/math.sqrt(squash),squash)
        s.earL.rotation_euler=(ear,-.42,0);s.earR.rotation_euler=(ear,.42,0)
