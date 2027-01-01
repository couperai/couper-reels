// Acting layer for the raccoon: keyed poses with overshoot, drag on the ears, squash on hits, breathing, eye darts, auto blinks.
import { sat, lerp } from './kit.js'; import * as THREE from 'three';
const DEF={p:[0,.26,-.62],ry:0,look:[0,0],lid:.08,brow:[.05,.05],smile:.8,op:0,head:[0,0,0],h0:[-.42,.98,-.1],r0:[-.6,0,0],pt0:0,h1:[.42,.98,-.1],r1:[-.6,0,0],pt1:0,talk:0,d:.24};
const bk=x=>{x=sat(x);const c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2;},sm=x=>{x=sat(x);return x*x*(3-2*x);},mix=(a,b,k)=>Array.isArray(a)?a.map((v,i)=>lerp(v,b[i],k)):lerp(a,b,k);
const norm=K=>{let q={...DEF};return K.map(k=>(q={...q,hit:0,d:.24,...k}));};const CA=new Map();
export function act(rac,t,K,o={}){let N=CA.get(K);if(!N){N=norm(K);CA.set(K,N);}
 const ev=T=>{let i=0;while(i+1<N.length&&T>=N[i+1].t)i++;const b=N[i],a=N[Math.max(0,i-1)],u=(T-b.t)/b.d,B=i?bk(u):1,F=i?sm(u*1.3):1,r={};for(const k in DEF)r[k]=k==='d'?b.d:(k==='pt0'||k==='pt1'||k==='talk')?b[k]:mix(a[k],b[k],/p$|ry|head|h0|h1|r0|r1/.test(k)&&k!=='op'?B:F);return r;};
 const s=ev(t),l=ev(t-.09);let sq=1+.012*Math.sin(t*3.1);for(const k of N)if(k.hit&&t>=k.t){const u=t-k.t;sq+=-.13*k.hit*Math.exp(-7*u)*Math.cos(24*u);}for(let i=1;i<N.length;i++){const u=t-N[i].t;if(u>0&&u<.5&&!N[i].hit)sq+=.035*Math.exp(-8*u)*Math.sin(20*u);}
 const seed=o.seed||0,per=2.35,bt=(t+seed+per*.62)%per,bl=bt<.12&&!o.noblink?1:0;const da=Math.floor((t+seed)*1.4),dx=.07*Math.sin(da*12.9),dy=.05*Math.sin(da*7.7);
 const op=s.talk?s.talk*Math.max(0,.55+.55*Math.sin(t*19+Math.sin(t*7)*2)):s.op;
 rac.o.position.set(...s.p);rac.o.rotation.y=s.ry;const hd=s.head.map((v,i)=>v+(i===2?.018*Math.sin(t*2.3+seed):.012*Math.sin(t*1.9+seed)));
 rac.pose({look:[s.look[0]+dx,s.look[1]+dy],lid:Math.max(s.lid,s.op>.9?0:bl),brow:[[s.brow[0],s.brow[1]],[s.brow[0],-s.brow[1]]],smile:s.smile,op,head:hd,squash:sq,ear:.9*(l.head[0]-s.head[0])+.9*(l.p[1]-s.p[1])+.05*Math.sin(t*5)});
 const j=o.shake||0,q=(a,i)=>new THREE.Vector3(a[0]+j*Math.sin(t*61+i*9),a[1]+j*Math.cos(t*53+i*5)+.006*Math.sin(t*2.6+i),a[2]);
 rac.handW(0,q(s.h0,0),s.r0,!!s.pt0);rac.handW(1,q(s.h1,1),s.r1,!!s.pt1);if(rac.n.tail)rac.n.tail.rotation.z=(rac.t0??(rac.t0=rac.n.tail.rotation.z))+.22*Math.sin(t*3.3);return s;}
