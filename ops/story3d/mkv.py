import re
q=open('s1.js').read()
def body(k,end):
    i=q.index(f"S.{k}=async()=>{{")+len(f"S.{k}=async()=>{{");j=q.index(end,i);return q[i:j]
fac=body('factory'," const r=put(").replace('await factory(m)','await factory(m,FO)').replace("sf.position.set(-4.3,0,-.9)","sf.position.set(-4.3,0,-.9)")
sub=body('subah'," const r=put(")+" s.add(dust(90,[-2.4,.4,-1.8],[1,2.4,.6],.008,0xa8c8ff,.4));const kf=spot(s,[-1.5,1.5,.9],[-.45,1.05,-.4],0xffb878,9,.45,1,0);spot(s,[-2.2,2.2,2.6],[-.3,1,-.4],0x9fb8e8,20,.8,1,0);"
rang=body('rang'," const sh=put(").replace('{extra:0}','{extra:0,wood:0}').replace("sun(s,[-5,9.5,-13],[-.4,0,-.4],0xffc98a,9)","sun(s,[-5,6.5,-13],[-.4,0,-.4],0xff9a5a,8)").replace("0xffe6c8,330","0xffc090,260").replace("s.environmentIntensity=.75","s.environmentIntensity=.6")
rang=rang.replace('{extra:0,wood:0}',"{extra:0,wood:0,tube:5,skyI:.16,sky0:'#1c2c58',sky1:'#3a4a78'}");i=rang.index('sun(s,');j=rang.index('const so=');rang=rang[:i]+"sun(s,[-5,9.5,-13],[-.4,0,-.4],0x86a8ff,1.2);spot(s,[-.6,4.0,2.4],[.1,.4,-.2],0xfff0d8,95,1.0,.7,1);spot(s,[2.8,3.4,4.4],[.3,1.1,.2],0xffdcb4,24,.8,1,0);spot(s,[-1,3.5,-3.2],[-1,0,-3.6],0xeaf4ff,26,1.2,1,0);spot(s,[2.8,3.5,-.9],[2.8,0,-2.6],0xeaf4ff,30,1.2,1,0);s.add(dust(260,[-4,.3,-4],[4,3.2,2.5],.01));\n "+rang[j:]
rang=rang.replace('s.environmentIntensity=.6','s.environmentIntensity=.2')
kur=body('kursi',"// people in the audience")
raat=body('raat'," const r=put(")+" s.add(dust(260,[-2,.4,-1.6],[1.8,2.8,2],.009,0xffc080,.6));spot(s,[4,3.4,2],[.2,.8,0],0x6f94ff,20,.6,1,0);"
boa=body('board'," const r=put(")
head=q[:q.index("const S={};")]
head=re.sub(r"const over=.*?\nexport function overlay.*?\n","",head,flags=re.S)
kur=kur.replace("const bm=mesh(new THREE.PlaneGeometry(4.6,.84),ban,-.9,2.9,-6.2);s.add(bm);","const bm=mesh(new THREE.PlaneGeometry(4.6,.84),ban,-.9,2.9,-6.2);s.add(bm);const ban2=poster(1200,220,(g,w,h)=>{g.fillStyle='#1f4a7a';g.fillRect(0,0,w,h);g.strokeStyle='#f0c050';g.lineWidth=10;g.strokeRect(14,14,w-28,h-28);g.fillStyle='#fbe9b8';g.font='800 104px Baloo';g.textAlign='center';g.fillText('वार्षिक उत्सव 2027',w/2,146)});const bm2=mesh(new THREE.PlaneGeometry(4.6,.84),ban2,-.9,2.9,-6.2);bm2.visible=false;s.add(bm2);")
out=head+open('v_part.js').read()
for k,b in dict(FAC=fac,SUB=sub,RANG=rang,KUR=kur,RAAT=raat,BOA=boa).items():out=out.replace('/*'+k+'*/',b)
# keep only one place that defines helpers fit/sofa/velvet
i=q.index("function fit(o,w)");j=q.index("// ---------- subah 5:40")
out=out.replace('/*HELP*/',q[i:j]).replace('/*SHOTS*/',open('shots_v.js').read())
out=out.replace("chair}from'./world.js'","chair}from'./world.js'")
out=out.replace("calendar,sash,chair}","calendar,sash,chair,neem,cable,shavings,pile}",1)
open('v.js','w').write(out)
f=open('film.js').read()
f=f.replace("s+=(h(v*777.)-.5)*.022;","")
if 'o.keep' not in f:
    f=f.replace("if(scene.userData.mirror){","if(scene.userData.mirror&&!o.rect){").replace("sc(scene.userData.mirror?.rt,2);","")
    f=f.replace("r.setRenderTarget(null);r.render(fs,fc);","r.setRenderTarget(null);r.setScissorTest(!!o.rect);if(o.rect)r.setScissor(...o.rect);r.render(fs,fc);r.setScissorTest(false);/*o.keep*/")
    f=f.replace("r.clippingPlanes=[];M.mesh","r.clippingPlanes=[];r.shadowMap.autoUpdate=au;M.mesh")
open('film.js','w').write(f)
c=open('cast.js').read()
c=c.replace("beti:{seed:2,macro:{gender:0,age:.33","beti:{seed:2,macro:{gender:0,age:.27")
if 'guard:' not in c:
    c=c.rstrip().rstrip(';')[:-1]+",\n guard:{seed:21,macro:{gender:1,age:.78,weight:.5,muscle:.45,height:.42},skin:'k2',mous:{w:62,drop:30,top:8,n:2100,col:0x3a3632,col2:0x9a928a,g:1},hair:0x6a645e,wear:[['outfit:male_casualsuit01',0xffd28a],['shoes:shoes04'],['hair:short01'],['eyebrows:eyebrow004'],['hat:jujube_newsboy_cap',0x9a8a5a]]}};\n"
open('cast.js','w').write(c)
