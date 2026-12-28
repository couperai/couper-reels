import sys,json;from lib import *;import lib
def dump(props,out):
    reset();r=Raccoon((0,0,0),0,1);X=[]
    if props: props(r)
    C.view_layer.update();dg=C.evaluated_depsgraph_get();ids={};names={}
    for k,v in(('root',r.root),('body',r.body),('head',r.head),('tail',r.tail),('earL',r.earL),('earR',r.earR),('mouth',r.mouth),('open',r.open),('smile',r.smile),('leg0',r.legs[0]),('leg1',r.legs[1])): names[v]=k
    for i in(0,1):
        A=r.arm[i];[names.__setitem__(A[a],f'{b}{i}') for a,b in(('u','au'),('l','al'),('e','ae'),('h','ah'),('i','ai'),('t','at'))];[names.__setitem__(f,f'af{i}{k}') for k,f in enumerate(A['f'])]
        E=r.eye[i];[names.__setitem__(E[a],f'{b}{i}') for a,b in(('p','ep'),('lid','elid'),('b','ebr'))]
    al=[];stack=[r.root]
    while stack: o=stack.pop(0);al.append(o);stack+=list(o.children)
    N=[];P=[];I=[];No=[];vo=0;io=0
    for o in al: ids[o]=len(ids)
    for o in al:
        n=dict(p=ids.get(o.parent,-1),l=list(o.location),r=list(o.rotation_euler),s=list(o.scale),n=names.get(o,''));ol=0
        if o.type in('MESH','CURVE'):
            for m in list(o.modifiers):
                if m.type=='SOLIDIFY': ol=m.thickness;o.modifiers.remove(m)
            C.view_layer.update();dg=C.evaluated_depsgraph_get();me=o.evaluated_get(dg).to_mesh();me.calc_loop_triangles();cn=me.corner_normals
            key={};v=[];nn=[];ix=[]
            for t in me.loop_triangles:
                for li in t.loops:
                    vi=me.loops[li].vertex_index;q=tuple(round(x,2) for x in cn[li].vector);k=(vi,q)
                    if k not in key: key[k]=len(key);v+=[round(x,4) for x in me.vertices[vi].co];nn+=[round(x,3) for x in cn[li].vector]
                    ix.append(key[k])
            m=o.data.materials[0];b=m.node_tree.nodes['Principled BSDF'];ns=[x for x in m.node_tree.nodes if x.type=='TEX_NOISE'];col=list(b.inputs['Base Color'].default_value)[:3]
            n.update(v=v,nn=nn,i=ix,c=[round(x,4) for x in col],ro=b.inputs['Roughness'].default_value,em=b.inputs['Emission Strength'].default_value,m=m.name,ol=ol)
        N.append(n)
    json.dump(N,open(out,'w'));print(len(N),sum(len(n.get('i',[]))//3 for n in N))
dump(None,'/home/claude/odd/gk/data/rac.json')
