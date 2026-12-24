import * as THREE from 'three';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
export {THREE,mergeGeometries};
let S=7; export const R=()=>{S=(S*16807)%2147483647;return S/2147483647}; export const rr=(a,b)=>a+(b-a)*R();
const P=new Uint8Array(512);{const p=[...Array(256).keys()];for(let i=255;i>0;i--){const j=Math.floor(R()*(i+1));[p[i],p[j]]=[p[j],p[i]]}for(let i=0;i<512;i++)P[i]=p[i&255]}
function vn(x,y,per){const xi=Math.floor(x),yi=Math.floor(y),xf=x-xi,yf=y-yi,u=xf*xf*(3-2*xf),v=yf*yf*(3-2*yf);const m=a=>((a%per)+per)%per;
 const h=(a,b)=>P[P[m(a)&255]+(m(b)&255)]/255;const a=h(xi,yi),b=h(xi+1,yi),c=h(xi,yi+1),d=h(xi+1,yi+1);return a+(b-a)*u+(c-a)*v+(a-b-c+d)*u*v}
export function fbm(x,y,per,o=5){let s=0,a=.5,f=1;for(let i=0;i<o;i++){s+=a*vn(x*f,y*f,per*f);a*=.5;f*=2}return s}
// f(u,v) -> [height, r,g,b, rough]
export function maps(n,f,bump=3){const H=new Float32Array(n*n),c=document.createElement('canvas');c.width=c.height=n;const g=c.getContext('2d'),im=g.createImageData(n,n);
 const nc=document.createElement('canvas');nc.width=nc.height=n;const ng=nc.getContext('2d'),ni=ng.createImageData(n,n);const rc=document.createElement('canvas');rc.width=rc.height=n;const rg=rc.getContext('2d'),ri=rg.createImageData(n,n);
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){const q=f(x/n,y/n),i=y*n+x;H[i]=q[0];im.data.set([q[1],q[2],q[3],255],i*4);const r=q[4]*255;ri.data.set([r,r,r,255],i*4)}
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){const i=y*n+x,l=H[y*n+(x+n-1)%n],r=H[y*n+(x+1)%n],u=H[((y+n-1)%n)*n+x],d=H[((y+1)%n)*n+x];let nx=(l-r)*bump*n/256*4,ny=-(u-d)*bump*n/256*4;const k=1/Math.hypot(nx,ny,1);ni.data.set([(nx*k*.5+.5)*255,(ny*k*.5+.5)*255,(k*.5+.5)*255,255],i*4)}
 g.putImageData(im,0,0);ng.putImageData(ni,0,0);rg.putImageData(ri,0,0);
 const T=(c,s)=>{const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=4;if(s)t.colorSpace=THREE.SRGBColorSpace;return t};return{map:T(c,1),normalMap:T(nc),roughnessMap:T(rc)}}
function blocks(rows,cols,base,vary,mort,stain){const tint=[];for(let i=0;i<rows*cols*2;i++)tint.push([rr(-1,1),rr(-1,1),rr(.75,1)]);
 return (u,v)=>{const w=fbm(u*8,v*8,8,4)-.5;const vy=v*rows+w*.18,r=Math.floor(vy);const off=(((r%rows)+rows)%rows)%2?.5:0;const ux=u*cols+off+w*.12,cc=Math.floor(ux);const fx=ux-cc,fy=vy-r;const e=Math.min(fx*(rows/cols)*1.6,(1-fx)*(rows/cols)*1.6,fy,1-fy);
 const t=tint[(((r+rows)%rows)*cols+((cc+cols)%cols))];const n=fbm(u*32,v*32,32,4),big=fbm(u*4+9,v*4,4,4);let edge=Math.min(1,Math.max(0,(e-.035)/.07));edge=edge*edge*(3-2*edge);
 const s=(1+t[0]*vary)*(0.62+n*.7)*(stain?(.7+big*.6):1);const k=edge;const h=edge*(.7+.25*t[2])+n*.22;
 const m=mort;return[h,Math.min(255,(base[0]*s+t[1]*8)*k+m[0]*(1-k)),Math.min(255,base[1]*s*k+m[1]*(1-k)),Math.min(255,base[2]*s*k+m[2]*(1-k)),.75+.2*n]}}
function plaster(base,under){return(u,v)=>{const n=fbm(u*24,v*24,24,4),b=fbm(u*3,v*3,3,5);let p=Math.min(1,Math.max(0,(b-.62)/.03));const st=.78+.4*fbm(u*10,v*2+3,10,4);const c=base.map((x,i)=>(x*st*(.9+n*.2))*(1-p)+under[i]*(.7+n*.6)*p);return[(1-p)*.5+n*.25,c[0],c[1],c[2],.85]}}
const M=(m,o={})=>new THREE.MeshStandardMaterial({...m,...o});
export function mats(){const N=768;return{
 stone:M(maps(N,blocks(8,5,[176,140,100],.16,[62,46,34],1),2.4)),
 red:M(maps(N,blocks(10,5,[150,82,62],.14,[78,48,38],1),2.2)),
 pave:M(maps(N,blocks(6,5,[184,160,128],.12,[84,70,56],1),1.6)),
 yellow:M(maps(N,plaster([232,176,98],[150,92,66]),2.2)),
 pink:M(maps(N,plaster([206,112,102],[150,92,70]),2.2)),
 teal:M(maps(N,plaster([92,160,160],[150,110,86]),2.2)),
 cream:M(maps(N,plaster([232,216,184],[176,130,96]),1.6)),
 wood:M(maps(N,(u,v)=>{const g=fbm(u*3,v*40,40,4),r=Math.sin((v*7+fbm(u*2,v*4,4,3)*1.4)*22)*.5+.5;const pl=Math.abs(((v*4)%1)-.5)>.485?0:1;const s=(.6+.35*r+.35*g)*(.25+.75*pl);return[pl*.6+r*.12+g*.1,150*s,86*s,46*s,.45+.2*g]},1.5)),
 cloth:M(maps(512,(u,v)=>{const w=fbm(u*6,v*3,6,4);const k=.75+.5*w;const weave=(Math.sin(u*800)*Math.sin(v*800))*.012;return[w*1.6+weave,235*k,235*k,235*k,.9]},2.2)),
}}
export const solid=(c,r=.7,m=0,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m,...o});
export function clothMat(base,c){const m=base.clone();m.color=new THREE.Color(c);m.side=THREE.DoubleSide;return m}
// batching set
export class Kit{constructor(){this.g=new THREE.Group();this.b=new Map()}
 add(geo,mat,x=0,y=0,z=0,rx=0,ry=0,rz=0,s=1){let q=geo.index?geo.toNonIndexed():geo.clone();const m=new THREE.Matrix4().compose(new THREE.Vector3(x,y,z),new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,ry,rz)),Array.isArray(s)?new THREE.Vector3(...s):new THREE.Vector3(s,s,s));q.applyMatrix4(m);for(const k of Object.keys(q.attributes))if(!['position','normal','uv'].includes(k))q.deleteAttribute(k);if(!this.b.has(mat))this.b.set(mat,[]);this.b.get(mat).push(q);return this}
 box(w,h,d,mat,x,y,z,ry=0,sc=.25){const g=new THREE.BoxGeometry(w,h,d).toNonIndexed(),p=g.attributes.position,n=g.attributes.normal,u=g.attributes.uv;const o=(x*.37+z*.21)%1;for(let i=0;i<p.count;i++){const X=p.getX(i),Y=p.getY(i),Z=p.getZ(i),nx=Math.abs(n.getX(i)),ny=Math.abs(n.getY(i));if(nx>.5)u.setXY(i,Z*sc+o,(Y+y)*sc);else if(ny>.5)u.setXY(i,X*sc+o,Z*sc);else u.setXY(i,X*sc+o,(Y+y)*sc)}return this.add(g,mat,x,y,z,0,ry)}
 cyl(r1,r2,h,mat,x,y,z,seg=16,sc=.25){const g=new THREE.CylinderGeometry(r1,r2,h,seg);const u=g.attributes.uv;const rep=Math.max(1,Math.round(2*Math.PI*r2*sc));for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*rep,u.getY(i)*Math.max(.2,h*sc));return this.add(g,mat,x,y,z)}
 lathe(pts,mat,x,y,z,seg=24,s=1){return this.add(new THREE.LatheGeometry(pts.map(p=>new THREE.Vector2(...p)),seg),mat,x,y,z,0,0,0,s)}
 build(){for(const[m,l]of this.b){const me=new THREE.Mesh(mergeGeometries(l),m);me.castShadow=me.receiveShadow=true;this.g.add(me)}this.b.clear();return this.g}}
export function archShape(w,h,pt=.35){const s=new THREE.Shape();const a=w/2,b=h-w*(.5+pt*.4);s.moveTo(-a,0);s.lineTo(-a,b);s.bezierCurveTo(-a,b+w*.35,-a*.35,h-w*.12,0,h);s.bezierCurveTo(a*.35,h-w*.12,a,b+w*.35,a,b);s.lineTo(a,0);s.closePath();return s}
export function archWin(k,w,h,frame,dark,x,y,z,ry=0,dep=.18){const o=archShape(w*1.28,h*1.12),i=archShape(w,h);o.holes.push(new THREE.Path(i.getPoints(10)));const g=new THREE.ExtrudeGeometry(o,{depth:dep,bevelEnabled:false,curveSegments:10});const c=Math.cos(ry),s=Math.sin(ry);k.add(g,frame,x,y,z,0,ry);k.add(new THREE.ShapeGeometry(i,10),dark,x+s*.03,y,z+c*.03,0,ry)}
export const dome=[[0,1.32],[.03,1.25],[.05,1.12],[.12,1.02],[.34,.92],[.56,.72],[.68,.45],[.66,.2],[.58,0],[.7,-.03],[.7,-.12],[0,-.12]];
export function txt(w,h,draw,o={}){const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');draw(g,w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return new THREE.MeshStandardMaterial({map:t,roughness:.6,...o})}
