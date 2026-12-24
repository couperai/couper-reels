import re
s=open('world.js').read()
s=s.replace("f=(Math.sin(u*900)*Math.sin(v*900))*.5+.5;","f=fbm(u*120,v*120,120,2);")
s=s.replace(".7+.25*q]},1.8));",".7+.25*q]},.55));")
s=s.replace("export const poster=",'''// fractal neem: branches split, leaves are alpha cards
export function neem(m,h=5,seed=3){let S=seed;const r=()=>(S=(S*16807)%2147483647)/2147483647;for(let i=0;i<9;i++)r();const k=new Kit(),L=[];const up=new THREE.Vector3(0,1,0);const go=(p,d,l,w,n)=>{const e=p.clone().addScaledVector(d,l);const c=p.clone().lerp(e,.5).add(new THREE.Vector3(r()-.5,0,r()-.5).multiplyScalar(l*.16));k.add(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(p,c,e),4,w,n>3?7:4),m.rust);if(n<=2)for(let i=0;i<(n?9:16);i++)L.push([p.clone().lerp(e,r()).add(new THREE.Vector3(r()-.5,r()-.5,r()-.5).multiplyScalar(.55)),r()]);if(!n)return;const q=n>3?3:2+(r()<.5);for(let i=0;i<q;i++){const a=r()*6.283,t=.35+r()*.45;const x=new THREE.Vector3(Math.cos(a),0,Math.sin(a));const nd=d.clone().multiplyScalar(Math.cos(t)).addScaledVector(x,Math.sin(t)).add(new THREE.Vector3(0,.12,0)).normalize();go(e,nd,l*(.68+r()*.16),w*.66,n-1)}};go(new THREE.Vector3(),new THREE.Vector3(.06,1,.03).normalize(),h*.3,h*.034,5);
 const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');for(let s=0;s<3;s++){g.save();g.translate(64,122);g.rotate((s-1)*.62);g.strokeStyle='#5a6a2a';g.lineWidth=2;g.beginPath();g.moveTo(0,0);g.lineTo(0,-104);g.stroke();for(let i=0;i<8;i++)for(const z of[-1,1]){g.save();g.translate(0,-14-i*12);g.rotate(z*(1.05-i*.05));g.fillStyle=`hsl(${82+r()*22},${42+r()*18}%,${26+r()*16}%)`;g.beginPath();g.ellipse(0,-13,4.4,14,0,0,7);g.fill();g.restore()}g.restore()}const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;const mt=new THREE.MeshStandardMaterial({map:t,alphaTest:.45,side:2,roughness:.7});const I=new THREE.InstancedMesh(new THREE.PlaneGeometry(.42,.42),mt,L.length);const M=new THREE.Matrix4(),Q=new THREE.Quaternion(),E=new THREE.Euler();L.forEach(([p,a],i)=>{M.compose(p,Q.setFromEuler(E.set(r()*6,r()*6,r()*6)),new THREE.Vector3(1,1,1).multiplyScalar((.7+a*.7)*h/5));I.setMatrixAt(i,M)});I.castShadow=true;const G=new THREE.Group();G.add(k.build(),I);return G}
export const poster=''')
open('world.js','w').write(s)
t=open('sets.js').read()
t=t.replace("shaft,poster,calendar}","shaft,poster,calendar,neem}")
t=t.replace(" G.userData={fans"," if(!G.nt)for(const[x,z,h,q]of[[-5.2,-9,6,3],[1.6,-10.5,6.4,8],[-10.5,3.4,5.6,5]]){const n=neem(m,h,q);n.position.set(x,-.6,z);G.add(n)}\n G.userData={fans")
# wall relief: brick patches standing in the peeled plaster (displacement)
t=t.replace(" // posters, calendar",''' {const br=new Kit();for(const[cx,cy,w,h]of[[-2.75,1.62,.5,.34],[3.1,3.55,.7,.36],[.95,3.35,.4,.3]]){for(let y=0;y<h;y+=.075)for(let x=0;x<w;x+=.21){const ox=x+((y/.075|0)%2)*.1;const e=Math.pow((ox-w/2)/(w/2),2)+Math.pow((y-h/2)/(h/2),2);if(e>1+R()*.25)continue;br.add(new RB(.195,.065,.05,2,.008),m.brick,cx+ox-w/2,cy+y-h/2,-Z+.125+R()*.012)}}G.add(br.build())}
 // posters, calendar''')
open('sets.js','w').write(t)
s=open('world.js').read()
s=s.replace(" for(const n of['raw'"," m.brick=Mt(maps(256,(u,v)=>{const f=fbm(u*20,v*20,20,4),a=fbm(u*3,v*3,3,4);const k=.6+.6*f*.6+.3*a;return[f*.5,164*k,84*k,58*k,.9]},1));\n for(const n of['raw'")
open('world.js','w').write(s)
# PCSS + fast settings + reflection
f=open('film.js').read()
f=f.replace("export const W=1920,H=1080;",'''export const W=1920,H=1080;
{const c=THREE.ShaderChunk.shadowmap_pars_fragment;const i=c.indexOf('float getShadow(');let d=0,j=c.indexOf('{',i);const st=j;for(;j<c.length;j++){if(c[j]=='{')d++;if(c[j]=='}'&&--d==0)break}
THREE.ShaderChunk.shadowmap_pars_fragment=c.slice(0,st)+`{shadowCoord.xyz/=shadowCoord.w;shadowCoord.z+=shadowBias;if(shadowCoord.x<0.||shadowCoord.x>1.||shadowCoord.y<0.||shadowCoord.y>1.||shadowCoord.z>1.)return 1.;
 float ph=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.283;vec2 px=1./shadowMapSize;float R=shadowRadius*3.;float b=0.,n=0.;for(int i=0;i<6;i++){float a=float(i)*2.39996+ph,q=sqrt((float(i)+.5)/6.);float z=unpackRGBAToDepth(texture2D(shadowMap,shadowCoord.xy+vec2(cos(a),sin(a))*q*R*px));if(z<shadowCoord.z){b+=z;n+=1.;}}if(n<.5)return 1.;b/=n;float w=clamp((shadowCoord.z-b)*140.,.25,1.)*R;float s=0.;for(int i=0;i<10;i++){float a=float(i)*2.39996+ph,q=sqrt((float(i)+.5)/10.);s+=texture2DCompare(shadowMap,shadowCoord.xy+vec2(cos(a),sin(a))*q*w*px,shadowCoord.z);}return mix(1.,s/10.,shadowIntensity);}`+c.slice(j+1)}
''')
f=f.replace("r.shadowMap.type=THREE.PCFSoftShadowMap","r.shadowMap.type=THREE.PCFShadowMap;r.shadowMap.autoUpdate=true")
f=f.replace("samples:4,depth","samples:2,depth").replace("i<49","i<26").replace("/49.","/26.")
f=f.replace("new GTAOPass(scene,cam,W/2,H/2)","new GTAOPass(scene,cam,W/3,H/3)").replace("const aoT=new THREE.WebGLRenderTarget(W/2,H/2)","const aoT=new THREE.WebGLRenderTarget(W/3,H/3)").replace("samples:12","samples:8")
f=f.replace("render(scene,cam,o={}){const u=fin.uniforms;","render(scene,cam,o={}){const u=fin.uniforms;if(scene.userData.mirror){const M=scene.userData.mirror;const c=cam.clone();c.position.y*=-1;const e=new THREE.Vector3();cam.getWorldDirection(e);e.y*=-1;c.up.set(0,1,0);c.lookAt(c.position.clone().add(e));c.updateMatrixWorld();M.mesh.visible=false;M.floor.visible=false;const au=r.shadowMap.autoUpdate;r.clippingPlanes=[new THREE.Plane(new THREE.Vector3(0,1,0),-.003)];r.setRenderTarget(M.rt);r.clear();r.render(scene,c);r.clippingPlanes=[];M.mesh.visible=true;M.floor.visible=true}")
open('film.js','w').write(f)
# hold cleanup
p=open('people.js').read()
p=p.replace(" reset(){"," reset(){this.held?.forEach(o=>o.removeFromParent());this.held=[];").replace("this.g.add(o);return this}\n done","this.att(o);return this}\n att(o){this.held.push(o);this.g.add(o);return this}\n done")
p=p.replace("mt.color.set(0xe4dccb);mt.roughness=.3","mt.color.set(0x8d8474);mt.roughness=.35")
open('people.js','w').write(p)
q=open('shots.py').read()
q=q.replace("k3.g.add(pk.build())","k3.att(pk.build())").replace("r.g.add(ph)","r.att(ph)")
# subah
q=q.replace("r.head(.12,-.05,-.1);const he","r.head(-.02,-.28,-.12);const he")
q=q.replace("r.arm('R',he.x-.118,he.y+.0,he.z+.045,V(-.7,-.8,.25)).hand('R',[.1,.85,-.25],[.95,.05,-.1]).grip('R',.42,.35)","r.arm('R',he.x-.105,he.y-.045,he.z+.1,V(-.6,-1,.15)).hand('R',[-.02,.8,-.5],[1,.05,-.1]).grip('R',.3,.25)")
q=q.replace("ph.position.set(he.x-.088,he.y+.055,he.z+.045)","ph.position.set(he.x-.095,he.y+.05,he.z+.055)")
q=q.replace("0x7f9fd8,9,.8,1,0)","0x9fb8e8,20,.8,1,0);spot(s,[-1.5,1.5,.9],[-.45,1.05,-.4],0xffb878,9,.45,1,0)")
# raat
q=q.replace("r.head(.42,0,.05)","r.head(.2,-.12,-.1)").replace("r.arm('R',-.07,hd.y+.02,hd.z+.15,V(-.7,-.9,.2)).hand('R',[.35,.85,-.1],[.1,.1,-1])","r.arm('R',hd.x-.115,hd.y-.05,hd.z+.1,V(-.6,-1,.2)).hand('R',[.12,.9,-.35],[.95,0,-.25])").replace("r.sit(.465,.4,.2,.62)","r.sit(.465,.4,.2,.42)")
q=q.replace("s.add(pl);\n const so=await sofa(VS,2.4","s.add(pl);spot(s,[-1.4,1.9,2.6],[.15,1.05,.3],0xffb070,16,.5,1,0);\n const so=await sofa(VS,2.4").replace("cam([-1.55,1.12,3.0],[-.1,1.0,-.1],41),o:{foc:3.0","cam([-1.15,1.2,2.7],[-.02,.98,.1],41),o:{foc:2.6")
# kursi
q=q.replace("const cy=1.02+R()*.14","const cy=.86+R()*.1").replace(",cy,.33).hand('L',[-.15,.75,.6]",",cy,.3).hand('L',[-.2,.6,.8]").replace(",cy,.33).hand('R',[.15,.75,.6]",",cy,.3).hand('R',[.2,.6,.8]").replace("o=.03+R()*.05","o=.0+R()*.05")
q=q.replace("-.62,1.62,2.75);b.stand();b.head(.13,.32,.02)","-.95,1.35,1.95);b.stand();b.head(.12,.1,.02)").replace("[-3,2.6,2.8],[-.6,1.2,1.6],0xffe0b8,14,.5","[.9,2.4,3.2],[-.95,1.2,1.35],0xffe0b8,34,.4")
q=q.replace("cam([.25,1.42,3.25],[-.12,.92,-.2],44)","cam([.35,1.4,3.35],[-.2,.95,-.2],42)")
q=q.replace("s.add(k.build());\n // paper flags","s.add(k.build());{const fl=mesh(new THREE.PlaneGeometry(16,16),m.tile,0,.001,0);fl.rotation.x=-Math.PI/2;fl.castShadow=false;const uv=fl.geometry.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)*4,uv.getY(i)*4);s.add(fl);const rt=new THREE.WebGLRenderTarget(960,540,{type:THREE.HalfFloatType});const mm=mesh(new THREE.PlaneGeometry(16,16),new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{r:{value:rt.texture},n:{value:m.tile.roughnessMap}},vertexShader:'varying vec3 w;void main(){vec4 q=modelMatrix*vec4(position,1.);w=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}',fragmentShader:'varying vec3 w;uniform sampler2D r,n;void main(){vec2 u=gl_FragCoord.xy/vec2(1920.,1080.);float g=texture2D(n,w.xz*.25).r;u+=(g-.45)*.012;vec3 e=normalize(cameraPosition-w);float f=.1+.75*pow(1.-e.y,3.);vec3 c=vec3(0.);for(int i=-3;i<=3;i++)c+=min(texture2D(r,vec2(u.x,u.y)+vec2(float(i)*.0009,float(i)*.0022)).rgb,vec3(4.));gl_FragColor=vec4(c/7.,f*(1.15-g));}'}),0,.004,0);mm.rotation.x=-Math.PI/2;mm.castShadow=false;mm.userData.noao=1;s.add(mm);s.userData.mirror={mesh:mm,floor:fl,rt}}\n // paper flags")
q=q.replace("k.box(16,.2,16,m.tile,0,-.1,0,0,.25);wall(k,m.white,14,4.6,[],[0,-6.4])","wall(k,m.white,14,4.6,[],[0,-6.4])")
# rang
q=q.replace("cam([.05,1.45,4.25],[.08,.98,-.3],37),o:{foc:3.9","cam([.05,1.42,3.95],[.08,1.0,-.3],36),o:{foc:3.6")
# board
q=q.replace("cam([2.35,1.5,.9],[5.6,1.42,2.05],40),o:{foc:2.9","cam([3.55,1.5,-.25],[5.5,1.4,2.05],42),o:{foc:2.9").replace("5.05,2.45,1.95);r.stand();r.head(-.12,-.45,-.03)","5.0,2.8,1.95);r.stand();r.head(-.08,.5,.03)").replace("4.75,1.3,1.35);b.stand();b.head(-.3,.1,.03)","4.7,1.75,1.5);b.stand();b.head(-.22,-.15,.03)").replace("5.0,3.35,2.1);k2","4.4,3.6,1.9);k2")
q=q.replace("window.shot=async","window.prof=async n=>{const q=C[n];const g=F.r.getContext(),b=new Uint8Array(4);const T=(f,k=3)=>{f();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);const a=performance.now();for(let i=0;i<k;i++){f();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b)}return Math.round((performance.now()-a)/k)};window.shot=async")
open('shots.py','w').write(q)
