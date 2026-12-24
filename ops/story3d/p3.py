q=open('shots.py').read()
q=q.replace("5.0,2.8,1.95);r.stand();r.head(-.08,.5,.03)","5.0,2.5,1.85);r.stand();r.head(-.08,.55,.03)").replace("Math.min(1.95,fp.y+.03),fp.z","1.74,z0+.5").replace("r.arm('L',.22,1.62,.62,V(.8,-.8,-.1))","r.arm('L',.3,1.55,.6,V(.8,-.8,-.1))")
q=q.replace("4.7,1.75,1.5);b.stand()","4.75,1.5,1.5);b.stand()")
q=q.replace("r.sit(.465,.4,.2,.42);r.head(.2,-.12,-.1);const hd","r.sit(.465,.42,.2,.78);r.head(-.08,-.06,0);const hd")
i=q.index("r.arm('R',hd.x-.115");j=q.index("r.face(",i)
q=q[:i]+"r.arm('R',hd.x-.105,hd.y-.03,hd.z+.12,V(-.5,-1,.1)).hand('R',[.25,.9,-.25],[.75,0,-.65]).grip('R',.3,.1);r.arm('L',hd.x+.105,hd.y-.03,hd.z+.12,V(.5,-1,.1)).hand('L',[-.25,.9,-.25],[-.75,0,-.65]).grip('L',.3,.1);"+q[j:]
q=q.replace("cam([-1.15,1.2,2.7],[-.02,.98,.1],41),o:{foc:2.6","cam([-1.25,1.02,2.6],[0,.88,.1],40),o:{foc:2.55")
i=q.index("const pl=new THREE.PointLight(0xffa552");j=q.index("spot(s,[-1.4,1.9,2.6]",i)
q=q[:i]+"const pl=spot(s,[-.15,2.32,.36],[-.15,0,.35],0xffa552,46,1.25,.35,1);pl.shadow.camera.near=.2;const pg=new THREE.PointLight(0xffa552,5,0,2);pg.position.set(-.15,2.2,.6);s.add(pg);"+q[j:]
# beti arms relaxed
i=q.index("b.arm('R',-.09,.86,.2)");j=q.index("b.face(",i);q=q[:i]+q[j:]
q=q.replace("// people in the audience","for(const z of[-4,-1,2]){const p=skyPlane('#cfe0ee','#f2dcb8',3,3);p.position.set(-6.6,2.2,-1-(z+1));p.rotation.y=Math.PI/2;p.material.color.setScalar(2);s.add(p)}\n // people in the audience").replace("s.environmentIntensity=.35;const k=new Kit();","s.environmentIntensity=.6;const k=new Kit();")
q=q.replace("ph.rotation.set(-1.15,.2,.3);r.hold(ph,'L',[0,.035,.02])","ph.rotation.set(-1.3,.1,.3);r.hold(ph,'L',[.01,.022,.0])")
q=q.replace("return JSON","return JSON")
open('shots.py','w').write(q)
t=open('sets.js').read()
if 'frontwall' not in t:
  t=t.replace(" // roof: tin"," /*frontwall*/wall(k,m.cream,X*2,4.4,[],[0,7.9]);k.box(X*2,1.15,.02,m.green,0,.575,7.77,0,.33);for(let i=0;i<16;i++){const h=rr(1.6,2.8);k.box(rr(.12,.24),h,.03,R()<.5?m.rawV:m.raw2V,5.9-i*.19,h/2*.985,7.55-(i%3)*.05,0,1.1)}for(let i=0;i<4;i++)k.add(new RB(.6,.7,.4,5,.14),m.jute,2.2-i*.5,.34,7.4,0,rr(-.2,.2));\n // roof: tin")
open('sets.js','w').write(t)
f=open('film.js').read()
if 'o.rect' not in f:
  f=f.replace("const u=fin.uniforms;if(scene","const u=fin.uniforms;const sc=(T,d)=>{if(!T)return;T.scissorTest=!!o.rect;if(o.rect)T.scissor.set(o.rect[0]/d|0,o.rect[1]/d|0,Math.ceil(o.rect[2]/d),Math.ceil(o.rect[3]/d));else T.scissor.set(0,0,T.width,T.height)};sc(rt,1);sc(scene.userData.mirror?.rt,2);if(ao)for(const T of[ao.normalRenderTarget,ao.gtaoRenderTarget,ao.pdRenderTarget,aoT])sc(T,3);if(scene")
open('film.js','w').write(f)
s=open('s1.js').read()
i=s.index("window.prof=");j=s.index("window.shot=async")
s=s[:i]+'''const bbox=(q)=>{let a=1e9,b=1e9,c=-1e9,d=-1e9;q.s.traverse(o=>{if(o.isBone&&/head$|wrist|foot|finger3-3|upperarm|toe1|spine03/.test(o.name)){const v=o.getWorldPosition(V()).project(q.c);if(v.z>1)return;a=Math.min(a,v.x);c=Math.max(c,v.x);b=Math.min(b,v.y);d=Math.max(d,v.y)}});const x=Math.max(0,(a*.5+.5)*W-60),y=Math.max(0,(b*.5+.5)*H-60);return[x,y,Math.min(W,(c*.5+.5)*W+60)-x,Math.min(H,(d*.5+.5)*H+130)-y]};
window.prof=async(n,k)=>{const q=C[n];const main=q.main;const G=F.r.getContext(),b4=new Uint8Array(4);const F1=o=>{F.render(q.s,q.c,o);G.readPixels(0,0,1,1,6408,5121,b4)};const T=o=>{F1(o);const a=performance.now();F1(o);F1(o);return Math.round((performance.now()-a)/2)};const o={full:T(q.o)};const m0=bbox({s:main||q.s,c:q.c});o.rect=m0.map(Math.round);const oo={...q.o,rect:m0};o.rectT=T(oo);F.r.shadowMap.autoUpdate=false;o.rectNoShadow=T(oo);F.r.shadowMap.autoUpdate=true;let tri=0;o.tri=F.r.info.render.triangles;return JSON.stringify(o)};
'''+s[j:]
s=s.replace("const q=C[n]??=await S[n]();","const q=C[n]??=await S[n]();q.main=P[n=='kursi'?'beti':'ramesh'].g;")
open('s1.js','w').write(s)
