import * as THREE from 'three'; import { loadMan } from './man.js'; import { CAST } from './cast.js';
export async function hmt2(env){const S=new THREE.Scene();S.environment=env;S.environmentIntensity=.5;S.background=new THREE.Color(.10,.22,.22);const k=new THREE.DirectionalLight(0xffe6c8,2.2);k.position.set(-2.5,4,4);S.add(k);const PT={ao:0,R:0,z0:50,z1:90};const m=await loadMan('sam',{...CAST.sam,skin:0xb98a6c});S.add(m.g);
return{S,post:PT,at(shot,t,cam){cam.near=.02;cam.far=20;const i=Math.floor(t);
m.pose({L:{to:[.25,1.25,.5],dir:[0,1,0],palm:[0,0,1],curl:i===2?'fist':i===3?'pen':'open',spread:.1},R:{to:[-.25,1.25,.5],dir:[0,1,0],palm:[0,0,1],curl:i===2?'fist':i===3?'pen':'open',spread:.1}});
cam.position.set(0,1.36,i===1?-.35:1.35);cam.lookAt(0,1.34,.5);cam.fov=i===1?42:42;cam.updateProjectionMatrix();cam.updateMatrixWorld(true);}};}
