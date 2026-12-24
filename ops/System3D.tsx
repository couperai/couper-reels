// 24 Dec 2026: "Agar ye business hum chala rahe hote" – one continuous Three.js world, camera flies through the system.
import React from 'react';
import {AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import * as THREE from 'three';
import {useFrame, useThree} from '@react-three/fiber';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/examples/jsm/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import {ShaderPass} from 'three/examples/jsm/postprocessing/ShaderPass.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';

const NAVY = '#0B2A4A', TEAL = '#16B8A6', RED = '#B00020', GREEN = '#12A150', WOOD = '#C98B4B', WOOD2 = '#A96E35', WHITE = '#FFFFFF', ORG = '#F28C28';
const W = 1080, H = 1920, FPS = 30;
type V3 = [number, number, number];
export type Sc = {kind: string; dur: number; cap: string; k?: string; h1: string; h2?: string; tone?: string; amp?: number[]};
export type S3Props = {scenes: Sc[]; brand?: string; labels?: any};
export const s3Frames = (p: S3Props) => Math.max(1, Math.round(p.scenes.reduce((a, s) => a + s.dur, 0) * FPS));
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const ease = (t: number) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
const mix = (a: V3, b: V3, t: number): V3 => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
const ramp = (f: number, a: number, b: number) => interpolate(f, [a, b], [0, 1], cl);
const pop = (f: number, d = 0) => (f < d ? 0 : spring({frame: f - d, fps: FPS, config: {damping: 11, stiffness: 130}}));

/* ---------- low level ---------- */
const G: Record<string, THREE.BufferGeometry> = {};
const geo = (k: string, mk: () => THREE.BufferGeometry) => (G[k] ||= mk());
const M: Record<string, THREE.Material> = {};
const mat = (c: string, o: any = {}) => (M[c + JSON.stringify(o)] ||= new THREE.MeshStandardMaterial({color: c, roughness: 0.62, metalness: 0.02, ...o}));
const B: React.FC<{s: V3; p?: V3; c: string; r?: number; rot?: V3; o?: any; ns?: boolean}> = ({s, p = [0, 0, 0], c, r = 0.08, rot, o, ns}) => {
  const rr = Math.min(r, Math.min(...s) / 2.05);
  return <mesh position={p} rotation={rot} castShadow={!ns} receiveShadow geometry={geo('b' + s.join() + rr, () => new RoundedBoxGeometry(s[0], s[1], s[2], 3, rr))} material={mat(c, o)} />;
};
const Cyl: React.FC<{r: number; h: number; p?: V3; c: string; rot?: V3; o?: any; r2?: number}> = ({r, h, p = [0, 0, 0], c, rot, o, r2}) =>
  <mesh position={p} rotation={rot} castShadow receiveShadow geometry={geo(`c${r},${r2},${h}`, () => new THREE.CylinderGeometry(r2 ?? r, r, h, 28))} material={mat(c, o)} />;
const Ball: React.FC<{r: number; p: V3; c: string; o?: any}> = ({r, p, c, o}) =>
  <mesh position={p} castShadow geometry={geo('s' + r, () => new THREE.SphereGeometry(r, 24, 18))} material={mat(c, o)} />;
const glow = (c: string, k = 0.9) => ({emissive: c, emissiveIntensity: k * 2.6, roughness: 0.4});
const lerpC = (a: string, b: string, t: number) => new THREE.Color(a).lerp(new THREE.Color(b), t);

/* INSTANCING: many copies, one draw call */
const Inst: React.FC<{n: number; g: THREE.BufferGeometry; m: THREE.Material; at: (i: number, o: THREE.Object3D) => void; shadow?: boolean}> = ({n, g, m, at, shadow}) => {
  const ref = React.useRef<THREE.InstancedMesh>(null);
  React.useLayoutEffect(() => { const o = new THREE.Object3D(); const x = ref.current; if (!x) return; for (let i = 0; i < n; i++) { o.position.set(0, 0, 0); o.rotation.set(0, 0, 0); o.scale.set(1, 1, 1); at(i, o); o.updateMatrix(); x.setMatrixAt(i, o.matrix); } x.instanceMatrix.needsUpdate = true; });
  return <instancedMesh ref={ref} args={[g, m, n]} frustumCulled={false} castShadow={shadow} receiveShadow />;
};
const rnd = (i: number, s = 1) => { const v = Math.sin(i * 127.1 * s + s * 311.7) * 43758.5453; return v - Math.floor(v); };
/* PARTICLES: sawdust, paint mist, floating dust, confetti */
const Burst: React.FC<{p: V3; f: number; n?: number; c: string; up?: number; sp?: number; r?: number; life?: number; e?: number}> = ({p, f, n = 40, c, up = 2.2, sp = 1.6, r = 0.05, life = 34, e = 0}) =>
  <Inst n={n} g={geo('pt' + r, () => new THREE.SphereGeometry(r, 8, 6))} m={mat(c, e ? glow(c, e) : {})} at={(i, o) => { const q = ((f + rnd(i) * life) % life) / life; const an = rnd(i, 2) * 6.28; const R = sp * q * (0.4 + rnd(i, 3)); o.position.set(p[0] + Math.cos(an) * R, p[1] + up * (0.4 + rnd(i, 4)) * q - 3.2 * q * q, p[2] + Math.sin(an) * R); o.scale.setScalar(Math.max(0.01, 1 - q)); }} />;
const Dust: React.FC<{f: number}> = ({f}) => <Inst n={140} g={geo('dust', () => new THREE.SphereGeometry(0.045, 6, 5))} m={mat('#FFE7B0', glow('#FFD27A', 0.55))} at={(i, o) => o.position.set(-16 + rnd(i) * 38 + Math.sin(f / 50 + i) * 0.5, 0.8 + ((rnd(i, 2) * 9 + f * 0.012 * (0.5 + rnd(i, 3))) % 9), -5 + rnd(i, 4) * 14)} />;

/* WATER SHADER around the factory island */
const waterMat = new THREE.ShaderMaterial({uniforms: {u: {value: 0}, day: {value: 1}, cam: {value: new THREE.Vector3()}, far: {value: new THREE.Color()}},
  vertexShader: 'varying vec3 w; void main(){ vec4 q = modelMatrix * vec4(position,1.); w = q.xyz; gl_Position = projectionMatrix * viewMatrix * q; }',
  fragmentShader: `uniform float u, day; uniform vec3 cam, far; varying vec3 w;
  float h(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7))) * 43758.5453); }
  float n(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x), mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x), f.y); }
  float wv(vec2 p){ return n(p*.55+vec2(u*.5,u*.3))*.6 + n(p*1.3-vec2(u*.4,-u*.55))*.3 + n(p*2.7+vec2(-u*.7,u*.2))*.12; }
  void main(){ vec2 p=w.xz*4.; float e=.08; float a=wv(p); vec3 N=normalize(vec3((a-wv(p+vec2(e,0)))/e*.55, 1., (a-wv(p+vec2(0,e)))/e*.55)); vec3 V=normalize(cam-w); float fr=pow(1.-max(dot(N,V),0.),3.);
    vec3 deep=mix(vec3(.012,.045,.11), vec3(.03,.30,.47), day); vec3 sky=mix(vec3(.05,.13,.26), vec3(.50,.76,.90), day); vec3 c=mix(deep, sky, clamp(fr*.85+a*.28,0.,1.));
    vec3 L=normalize(vec3(.42,.8,.4)); float sp=pow(max(dot(reflect(-L,N),V),0.),90.); c+=sp*mix(vec3(.35,.5,.8), vec3(1.5,1.45,1.3), day); float caps=smoothstep(.70,.80,a); c=mix(c, mix(vec3(.10,.22,.38),vec3(.86,.96,1.),day), caps*.35);
    float d=length(w-cam); c=mix(c, far, smoothstep(45.,130.,d)); gl_FragColor=vec4(c,1.); }`});
const Water: React.FC<{f: number; day: number; cam: V3; far: THREE.Color}> = ({f, day, cam, far}) => { const q = waterMat.uniforms; q.u.value = f / 22; q.day.value = day; q.cam.value.set(...cam); q.far.value.copy(far); return <>{[[5.1, -2.8], [6, -2.8], [6.9, -2.8]].map(([x, z]) => <mesh key={x} position={[x, 0.87, z]} rotation={[-Math.PI / 2, 0, 0]} material={waterMat}><circleGeometry args={[0.29, 24]} /></mesh>)}</>; };

/* LAND: real industrial area around the factory */
const TREES: [number, number, number][] = Array.from({length: 74}, (_, i) => { const back = i < 52; return [back ? -46 + rnd(i) * 108 : -30 - rnd(i, 5) * 30, back ? -27 - rnd(i, 2) * 34 : -20 + rnd(i, 2) * 52, 0.8 + rnd(i, 3) * 0.8]; });
const NEAR: [number, number, number][] = [[-19.5, -9, 1], [-21, 1, 1.15], [-20, 7, 0.9], [23.8, -9.5, 1.05], [26.4, -11, 1.25], [45, -7, 1.1], [47, 2, 1.2]];
const ALLT = [...TREES, ...NEAR];
const Land: React.FC<{day: number; f: number}> = ({day, f}) => {
  const win = day < 0.5; const wm = mat(win ? '#FFD98A' : '#9CC7E8', win ? glow('#FFB347', 0.24) : {roughness: 0.2, metalness: 0.3});
  return <>
    <mesh position={[4, -0.52, 0]} rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[420, 420]} /><meshStandardMaterial color="#8DB27A" roughness={1} /></mesh>
    <B s={[150, 0.1, 4.4]} p={[4, -0.47, 12]} c="#4A525E" r={0.04} o={{roughness: 0.95}} /><B s={[150, 0.16, 0.5]} p={[4, -0.45, 9.6]} c="#C9CED6" r={0.05} /><B s={[150, 0.16, 0.5]} p={[4, -0.45, 14.4]} c="#C9CED6" r={0.05} />
    <Inst n={42} g={geo('dash', () => new THREE.BoxGeometry(1.7, 0.03, 0.18))} m={mat('#F4F6F8')} at={(i, o) => o.position.set(-68 + i * 3.6, -0.4, 12)} />
    <Inst shadow n={ALLT.length} g={geo('trunk', () => new THREE.CylinderGeometry(0.2, 0.28, 1.8, 8))} m={mat('#7A5230')} at={(i, o) => { const [x, z, s] = ALLT[i]; o.position.set(x, 0.35 * s, z); o.scale.setScalar(s); }} />
    <Inst shadow n={ALLT.length} g={geo('leaf', () => new THREE.IcosahedronGeometry(1.6, 1))} m={mat('#3F8F5A', {flatShading: true})} at={(i, o) => { const [x, z, s] = ALLT[i]; o.position.set(x + Math.sin(f / 30 + i) * 0.05, 2.5 * s, z); o.scale.set(s, s * 1.12, s); o.rotation.y = i; }} />
    <Inst shadow n={ALLT.length} g={geo('leaf2', () => new THREE.IcosahedronGeometry(1.05, 1))} m={mat('#55A86E', {flatShading: true})} at={(i, o) => { const [x, z, s] = ALLT[i]; o.position.set(x + Math.sin(f / 30 + i) * 0.09, 4 * s, z); o.scale.setScalar(s); o.rotation.y = i * 2; }} />
    {/* factory building with saw-tooth roof */}
    <B s={[34, 6.4, 8]} p={[2, 2.7, -17]} c="#D9DEE6" r={0.12} /><B s={[34.1, 0.9, 8.1]} p={[2, 0.2, -17]} c="#5C7FA8" r={0.1} />
    {[0, 1, 2, 3, 4, 5].map((i) => <group key={i}><B s={[6.1, 0.24, 8.4]} p={[-12.2 + i * 5.67, 6.9, -17]} rot={[0, 0, 0.34]} c="#3E5C80" /><B s={[0.2, 1.9, 8]} p={[-9.5 + i * 5.67, 6.8, -17]} c="#B9D4EA" /></group>)}
    <Inst n={12} g={geo('win', () => new THREE.BoxGeometry(1.7, 1.5, 0.1))} m={wm} at={(i, o) => o.position.set(-13 + i * 2.75, 3.9, -12.98)} />
    <Cyl r={0.8} r2={0.6} h={11} p={[16, 5, -19]} c="#B5574A" /><Cyl r={0.72} h={0.7} p={[16, 9.4, -19]} c={WHITE} />
    {/* neighbours */}
    {[[-34, -30, 12, 7], [-14, -38, 14, 9], [12, -42, 12, 8], [34, -30, 13, 6.5], [52, -24, 11, 8.5]].map(([x, z, w, h], i) => <group key={i}><B s={[w, h, 8]} p={[x, h / 2 - 0.5, z]} c={['#E8D9C3', '#CFDBE8', '#E3CFCB', '#D5E3D8', '#DAD5E8'][i]} /><B s={[w + 0.5, 0.5, 8.5]} p={[x, h - 0.3, z]} c="#6D7F95" /><Inst n={8} g={geo('win', () => new THREE.BoxGeometry(1.7, 1.5, 0.1))} m={wm} at={(j, o) => o.position.set(x - w / 2 + 1.6 + (j % 4) * ((w - 3.2) / 3), 1.4 + Math.floor(j / 4) * 2.6, z + 4.05)} /></group>)}
    {/* street lights */}
    {[-24, -11, 2, 15.5, 28, 41].map((x) => <group key={x} position={[x, 0, 14.9]}><Cyl r={0.09} h={5} p={[0, 2, 0]} c="#55657A" /><B s={[0.12, 0.12, 1.5]} p={[0, 4.45, -0.7]} c="#55657A" /><B s={[0.42, 0.14, 0.62]} p={[0, 4.36, -1.35]} c={win ? '#FFE2A0' : '#E6EBF1'} o={win ? glow('#FFCF70', 0.6) : {}} /></group>)}
  </>;
};

/* BLOOM + COLOUR GRADING */
const Grade = {uniforms: {tDiffuse: {value: null}, day: {value: 1}}, vertexShader: 'varying vec2 v; void main(){ v=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform sampler2D tDiffuse; uniform float day; varying vec2 v; void main(){ vec3 c=max(texture2D(tDiffuse,v).rgb,0.); c=mix(c, c/(1.+max(max(c.r,max(c.g,c.b))-.92,0.)), 1.); float l=dot(c,vec3(.2126,.7152,.0722)); c=mix(vec3(l),c,mix(1.12,1.2,day)); c*=mix(vec3(.93,.99,1.12), vec3(1.035,1.0,.965), smoothstep(.05,.8,l)); c=pow(c, vec3(mix(1.02,1.08,day))); vec2 q=v-.5; c*=1.-dot(q,q)*mix(.55,.26,day);
  c=mix(c*12.92, 1.055*pow(c,vec3(1./2.4))-.055, step(.0031308,c)); gl_FragColor=vec4(c,1.); }`};
const Post: React.FC<{cam: THREE.Camera; day: number}> = ({cam, day}) => {
  const {gl, scene} = useThree();
  const P = React.useMemo(() => { const rt = new THREE.WebGLRenderTarget(W, H, {type: THREE.HalfFloatType, samples: 4}); const c = new EffectComposer(gl, rt); c.setPixelRatio(1); c.setSize(W, H); c.addPass(new RenderPass(scene, cam)); const b = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), 0.5, 0.55, 1.05); c.addPass(b); const g = new ShaderPass(Grade); c.addPass(g); const pm = new THREE.PMREMGenerator(gl); scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture; return {c, b, g}; }, [gl, scene, cam]);
  useFrame(() => { P.b.strength = 0.16 + (1 - day) * 0.59; P.b.threshold = 1.05 + day * 0.55; P.g.uniforms.day.value = day; scene.environmentIntensity = 0.16 + 0.14 * day; P.c.render(); }, 1);
  return null;
};

/* pipe between two points, drawn from 0..1 */
const Pipe: React.FC<{a: V3; b: V3; t: number; c: string; f: number; pulse?: boolean}> = ({a, b, t, c, f, pulse}) => {
  if (t <= 0.01) return null;
  const e = mix(a, b, t); const A = new THREE.Vector3(...a), E = new THREE.Vector3(...e); const L = A.distanceTo(E);
  const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), E.clone().sub(A).normalize());
  return <><mesh position={A.clone().add(E).multiplyScalar(0.5)} quaternion={q} scale={[1, L, 1]} geometry={geo('pipe', () => new THREE.CylinderGeometry(0.085, 0.085, 1, 12))} material={mat(c, glow(c, 0.35))} />
    {pulse && [0, 0.5].map((o, i) => <Ball key={i} r={0.22} p={mix(a, b, ((f / 32 + o) % 1))} c={WHITE} o={glow(TEAL, 1.4)} />)}</>;
};

const Person: React.FC<{p: V3; c: string; ry?: number; f: number; act?: string; hat?: string; s?: number}> = ({p, c, ry = 0, f, act = 'work', hat, s = 1}) => {
  const bob = Math.sin(f / 7 + p[0]) * 0.04;
  const arm = act === 'work' ? -1.1 + Math.sin(f / 4 + p[0]) * 0.5 : act === 'panic' ? -2.7 + Math.sin(f / 2.5 + p[0]) * 0.35 : act === 'phone' ? -1.5 : act === 'tea' ? -1.25 : -0.2;
  return <group position={p} rotation={[0, ry, 0]} scale={s}>
    <B s={[0.24, 0.7, 0.28]} p={[-0.17, 0.35, 0]} c={NAVY} /><B s={[0.24, 0.7, 0.28]} p={[0.17, 0.35, 0]} c={NAVY} />
    <group position={[0, bob, 0]}>
      <B s={[0.78, 0.95, 0.46]} p={[0, 1.12, 0]} c={c} r={0.2} /><Ball r={0.36} p={[0, 1.95, 0]} c="#C68A5E" />
      <mesh position={[0, 2.03, -0.03]} geometry={geo('hair', () => new THREE.SphereGeometry(0.385, 24, 14, 0, Math.PI * 2, 0, Math.PI / 2.1))} material={mat(hat || '#23180F')} castShadow />
      <Ball r={0.045} p={[-0.13, 1.96, 0.335]} c="#111" /><Ball r={0.045} p={[0.13, 1.96, 0.335]} c="#111" />
      {[-1, 1].map((d) => <group key={d} position={[d * 0.47, 1.48, 0]} rotation={[act === 'tea' && d < 0 ? -0.3 : arm, 0, 0]}><B s={[0.2, 0.75, 0.22]} p={[0, -0.33, 0]} c={c} r={0.1} /><Ball r={0.13} p={[0, -0.72, 0]} c="#C68A5E" /></group>)}
    </group></group>;
};

/* product: 0 order slip, 1 planks, 2 frame, 3 finished sofa, 4 box */
const Product: React.FC<{st: number; p: V3; ry?: number; s?: number}> = ({st, p, ry = 0, s = 1}) => <group position={p} rotation={[0, ry, 0]} scale={s}>
  {st === 0 && <><B s={[1.1, 0.07, 1.4]} p={[0, 0.1, 0]} c={WHITE} />{[0, 1, 2].map((i) => <B key={i} s={[0.75, 0.03, 0.1]} p={[0, 0.15, -0.4 + i * 0.3]} c={i ? '#9DB4CC' : TEAL} ns />)}</>}
  {st === 1 && [0, 1, 2, 3].map((i) => <B key={i} s={[1.9, 0.14, 0.32]} p={[0, 0.1 + Math.floor(i / 2) * 0.17, (i % 2) * 0.4 - 0.2]} c={i % 2 ? WOOD : WOOD2} />)}
  {st >= 2 && st <= 3 && <>
    {[[-0.85, -0.4], [0.85, -0.4], [-0.85, 0.4], [0.85, 0.4]].map(([x, z], i) => <B key={i} s={[0.14, 0.4, 0.14]} p={[x, 0.2, z]} c={WOOD2} />)}
    <B s={[2, 0.18, 1.05]} p={[0, 0.47, 0]} c={WOOD} /><B s={[2, 0.85, 0.18]} p={[0, 0.95, -0.46]} c={WOOD} />
    {st === 3 && <><B s={[0.86, 0.3, 0.85]} p={[-0.44, 0.7, 0.06]} c={TEAL} r={0.12} /><B s={[0.86, 0.3, 0.85]} p={[0.44, 0.7, 0.06]} c={TEAL} r={0.12} />
      <B s={[0.86, 0.62, 0.26]} p={[-0.44, 1.12, -0.28]} c="#1CCBB7" r={0.12} /><B s={[0.86, 0.62, 0.26]} p={[0.44, 1.12, -0.28]} c="#1CCBB7" r={0.12} />
      <B s={[0.26, 0.62, 1.05]} p={[-1.02, 0.72, 0]} c="#0F9384" r={0.12} /><B s={[0.26, 0.62, 1.05]} p={[1.02, 0.72, 0]} c="#0F9384" r={0.12} /></>}</>}
  {st === 4 && <><B s={[2.1, 1.35, 1.3]} p={[0, 0.7, 0]} c="#D9A566" /><B s={[2.12, 0.16, 0.3]} p={[0, 1.32, 0]} c={TEAL} /><B s={[0.5, 0.4, 0.04]} p={[0.4, 0.7, 0.66]} c={WHITE} ns /></>}
</group>;

const STX = [-12, -6, 0, 6, 12];
const Station: React.FC<{i: number; f: number; on: number; bad: boolean}> = ({i, f, on, bad}) => {
  const lamp = bad ? (Math.floor(f / 7 + i) % 2 ? '#FF2D43' : '#7A0A18') : on > 0.5 ? '#23E08A' : '#9FB4C8';
  return <group position={[STX[i], 0, 0]}>
    <B s={[4.6, 0.16, 3.2]} p={[0, 0.08, -2.9]} c={['#E3EEF9', '#FDEBD3', '#E3EEF9', '#D9F5F0', '#FDEBD3'][i]} />
    {i === 0 && <><B s={[2.6, 1, 1]} p={[0, 0.6, -2.9]} c={WHITE} /><B s={[1.5, 0.95, 0.09]} p={[0, 1.75, -2.95]} c={NAVY} /><B s={[1.3, 0.76, 0.04]} p={[0, 1.75, -2.88]} c={on > 0.5 ? TEAL : '#5D7690'} o={glow(on > 0.5 ? TEAL : '#5D7690', 0.4)} ns /></>}
    {i === 1 && <><B s={[2.6, 0.9, 1.3]} p={[0, 0.55, -2.8]} c="#7F95AB" /><Cyl r={0.62} h={0.07} p={[0, 1.15, -2.8]} rot={[Math.PI / 2, 0, bad ? 0 : f / 3]} c="#EEF3F8" o={{metalness: 0.6, roughness: 0.25}} /><B s={[0.12, 0.62, 0.1]} p={[Math.sin(bad ? 0 : f / 3) * 0.3, 1.15 + Math.cos(bad ? 0 : f / 3) * 0.3, -2.75]} rot={[0, 0, bad ? 0 : -f / 3]} c={ORG} /></>}
    {i === 2 && <><B s={[2.6, 0.85, 1.3]} p={[0, 0.5, -2.8]} c={WOOD2} /><Product st={2} p={[0, 0.95, -2.8]} s={0.62} /></>}
    {i === 3 && <><B s={[2.8, 2.5, 0.2]} p={[0, 1.4, -3.7]} c="#BFEDE5" /><Cyl r={0.34} h={0.7} p={[-0.9, 0.5, -2.8]} c={TEAL} /><Cyl r={0.34} h={0.7} p={[0, 0.5, -2.8]} c={ORG} /><Cyl r={0.34} h={0.7} p={[0.9, 0.5, -2.8]} c="#FFD166" /></>}
    {i === 4 && [0, 1, 2].map((b) => <B key={b} s={[1.2, 1, 1.1]} p={[-0.7 + (b % 2) * 1.35, 0.65 + (b > 1 ? 1.02 : 0), -2.9]} c="#D9A566" />)}
    <Cyl r={0.07} h={3.6} p={[2, 1.8, -3.9]} c="#8FA5BB" /><Ball r={0.27} p={[2, 3.7, -3.9]} c={lamp} o={glow(lamp, 0.9)} />
    <Person p={[-1.4, 0.16, -1.65]} c={[TEAL, ORG, '#3D7DD8', '#8E5BD0', ORG][i]} f={f + i * 13} act={bad ? 'panic' : 'work'} ry={bad ? 0.4 : 0.5} hat={i ? ORG : undefined} />
  </group>;
};
const Truck: React.FC<{p: V3; f: number}> = ({p, f}) => <group position={p}>
  <B s={[3.4, 2.1, 2]} p={[-0.6, 1.65, 0]} c={WHITE} r={0.14} /><B s={[3.42, 0.4, 2.02]} p={[-0.6, 1.3, 0]} c={TEAL} /><B s={[1.35, 1.6, 1.9]} p={[1.85, 1.38, 0]} c={NAVY} r={0.22} /><B s={[0.1, 0.65, 1.5]} p={[2.52, 1.75, 0]} c="#9CD4F2" />
  {[[-1.5, 1], [1.7, 1], [-1.5, -1], [1.7, -1]].map(([x, z], i) => <Cyl key={i} r={0.46} h={0.32} p={[x, 0.48, z]} rot={[Math.PI / 2, f / 5, 0]} c="#1C2733" />)}
</group>;

/* canvas textures */
const TX: Record<string, {c: HTMLCanvasElement; t: THREE.CanvasTexture}> = {};
const tex = (k: string, w: number, h: number, draw: (x: CanvasRenderingContext2D) => void) => {
  if (!TX[k]) { const c = document.createElement('canvas'); c.width = w; c.height = h; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; TX[k] = {c, t}; }
  const x = TX[k].c.getContext('2d')!; x.clearRect(0, 0, w, h); draw(x); TX[k].t.needsUpdate = true; return TX[k].t;
};
const rr = (x: CanvasRenderingContext2D, X: number, Y: number, w: number, h: number, r: number, c: string) => { x.fillStyle = c; x.beginPath(); (x as any).roundRect(X, Y, w, h, r); x.fill(); };
const tt = (x: CanvasRenderingContext2D, s: string, X: number, Y: number, z: number, c: string, w = 700, a: CanvasTextAlign = 'left') => { x.fillStyle = c; x.font = `${w} ${z}px Poppins, sans-serif`; x.textAlign = a; x.fillText(s, X, Y); };
const Plane: React.FC<{w: number; h: number; p: V3; t: THREE.Texture; rot?: V3}> = ({w, h, p, t, rot}) => <mesh position={p} rotation={rot}><planeGeometry args={[w, h]} /><meshBasicMaterial map={t} toneMapped={false} /></mesh>;

const phoneTex = (lf: number, tap: number) => tex('phone', 600, 1240, (x) => {
  rr(x, 0, 0, 600, 1240, 50, '#F4F8FD'); rr(x, 0, 0, 600, 190, 50, NAVY); x.fillRect(0, 120, 600, 70); tt(x, 'Order #1042', 40, 120, 52, '#fff'); tt(x, '3-seater sofa · Sharma ji', 40, 168, 28, '#A9C6E4', 500);
  ['Cutting', 'Frame', 'Polish', 'Packing', 'Delivery'].forEach((n, i) => { const done = i < 2 || (i === 2 && lf > tap); const cur = i === 2 && !done; const y = 230 + i * 150;
    rr(x, 30, y, 540, 128, 26, done ? '#DDF7EA' : cur ? '#FFF3DF' : '#fff'); x.lineWidth = 4; x.strokeStyle = done ? GREEN : cur ? ORG : '#D5E1EE'; x.stroke();
    x.fillStyle = done ? GREEN : cur ? ORG : '#C5D3E2'; x.beginPath(); x.arc(92, y + 64, 32, 0, 7); x.fill(); tt(x, done ? '✓' : String(i + 1), 92, y + 80, 42, '#fff', 800, 'center'); tt(x, n, 150, y + 80, 44, NAVY); if (done) tt(x, 'Done', 540, y + 78, 30, GREEN, 700, 'right'); });
  const pr = lf > tap - 3 && lf < tap + 6; rr(x, 40 + (pr ? 12 : 0), 1040 + (pr ? 6 : 0), 520 - (pr ? 24 : 0), 130 - (pr ? 12 : 0), 34, lf > tap ? GREEN : TEAL); tt(x, lf > tap ? 'Polish ho gaya ✓' : 'Polish DONE karo', 300, 1122, 44, '#fff', 800, 'center');
});
const dashTex = (lf: number) => tex('dash', 1200, 1100, (x) => {
  rr(x, 0, 0, 1200, 1100, 40, '#F7FAFE'); rr(x, 0, 0, 1200, 120, 40, NAVY); x.fillRect(0, 70, 1200, 50); tt(x, 'AAJ KI FACTORY', 40, 82, 50, '#fff', 800); tt(x, 'LIVE', 1150, 80, 40, '#23E08A', 800, 'right');
  const n = (v: number, d: number) => Math.round(v * ramp(lf, d, d + 28));
  [['Chalu order', String(n(38, 6)), NAVY], ['Late order', String(n(2, 14)), RED], ['Baaki paisa', '₹' + n(4, 22) + '.2L', ORG], ['Is hafte ready', String(n(17, 30)), GREEN]].forEach(([l, v, c], i) => { const X = 40 + (i % 2) * 570, Y = 160 + Math.floor(i / 2) * 230; rr(x, X, Y, 540, 200, 28, '#fff'); x.lineWidth = 4; x.strokeStyle = '#DCE7F3'; x.stroke(); tt(x, l, X + 34, Y + 60, 38, '#5B748E', 600); tt(x, v, X + 34, Y + 162, 96, c, 800); });
  tt(x, 'Is hafte ki delivery', 44, 690, 40, NAVY); [40, 62, 55, 80, 74, 96].forEach((v, i) => { const h = v * 3 * ease(ramp(lf, 14 + i * 5, 40 + i * 5)); rr(x, 60 + i * 188, 1050 - h, 130, h, 18, i === 5 ? GREEN : TEAL); });
});

/* ---------- camera ---------- */
const flowX = (t: number) => interpolate(t, [0, 1], [-12.5, 13], cl);
type Cam = {p: V3; t: V3};
const camOf = (k: string, t: number, f: number): Cam => {
  const e = ease(Math.min(1, Math.max(0, t)));
  switch (k) {
    case 'hook': return {p: mix([31, 20, 22], [27, 17, 19.5], t), t: mix([4, 2.2, 2], [4.6, 2.2, 2], t)};
    case 'problem': return {p: mix([5, 12.4, 25], [-3.5, 11.6, 24], t), t: [0, 9.6, 0]};
    case 'build': return {p: mix([12, 9, 15], [17, 17, 27], e), t: mix([0, 6.4, -5], [0.6, 4.2, -2], e)};
    case 'flow': { const x = flowX(t); return {p: [x + 8.5, 8.6, 16.5], t: [x + 0.3, 1.9, -0.6]}; }
    case 'phone': return {p: mix([17, 6.6, 33], [9, 6, 31.5], t), t: [12, 5.25, 6]};
    case 'stock': return {p: mix([-1, 9, 25], [-5, 7.6, 23], t), t: [-10, 2.9, 5]};
    case 'owner': return {p: mix([42, 7.4, 30], [36, 6, 28], t), t: [36, 4.9, 0]};
    default: return {p: mix([24, 40, 58], [12, 56, 78], e), t: [0.5, 0, 16]};
  }
};

/* ---------- world ---------- */
const World: React.FC<{k: string; lf: number; t: number; f: number; idx: number; order: string[]}> = ({k, lf, t, f, order}) => {
  const i = order.indexOf(k); const bi = order.indexOf('build'); const bad = i < bi; const built = k === 'build' ? ease(ramp(lf, 22, 60)) : bad ? 0 : 1;
  const hub: V3 = [0, 5.6 * Math.min(1, k === 'build' ? pop(lf, 6) : bad ? 0 : 1), -7.5];
  const trio = k === 'problem' ? 1 : k === 'build' ? 1 - ease(ramp(lf, 0, 22)) : 0;
  const fly = (p: V3): V3 => mix([0, 5.6, -7.5], p, trio);
  const px = k === 'flow' ? flowX(t) : 0; const pst = px < -8.5 ? 0 : px < -2.5 ? 1 : px < 3.6 ? 2 : px < 9.6 ? 3 : 4;
  const planks = k === 'stock' ? Math.round(interpolate(t, [0, 0.42, 0.62, 0.9], [11, 2, 2, 12], cl)) : 9;
  const tap = 0.36;
  return <>
    
    <B s={[38, 0.5, 17]} p={[2, -0.26, 0.6]} c="#DFE5EC" r={0.12} />
    <Inst n={12} g={geo('gl', () => new THREE.BoxGeometry(0.06, 0.03, 16.4))} m={mat('#D3E0EE')} at={(j, o) => o.position.set(-16 + j * 3.2, 0, 0.6)} />{[-5, 3.4, 6.6].map((z) => <B key={'h' + z} s={[37.4, 0.03, 0.06]} p={[2, 0, z]} c="#D3E0EE" ns />)}
    <B s={[37, 2.6, 0.3]} p={[2, 1.2, -5.2]} c="#D5E4F3" r={0.12} /><B s={[37.1, 0.3, 0.34]} p={[2, 2.4, -5.2]} c={TEAL} r={0.1} />
    {/* conveyor */}
    <B s={[28.5, 0.42, 2.1]} p={[0.6, 0.22, 0.6]} c={NAVY} r={0.2} /><B s={[28.1, 0.08, 1.7]} p={[0.6, 0.45, 0.6]} c="#34506E" />
    <Inst n={48} g={geo('slat', () => new THREE.BoxGeometry(0.1, 0.05, 1.6))} m={mat('#5C7B9C', {metalness: 0.5, roughness: 0.35})} at={(j, o) => o.position.set(-13.2 + j * 0.585 + (bad ? 0 : (f / 18) % 0.585), 0.5, 0.6)} />
    <Inst shadow n={46} g={geo('bolt', () => new THREE.CylinderGeometry(0.11, 0.11, 0.1, 12))} m={mat('#C9D6E4', {metalness: 0.9, roughness: 0.25})} at={(j, o) => { o.position.set(-13.2 + Math.floor(j / 2) * 1.23, 0.26, 0.6 + (j % 2 ? 1.07 : -1.07)); o.rotation.x = Math.PI / 2; }} />
    <Dust f={f} />
    {!bad && <><Burst p={[-6, 1.5, -2.6]} f={f} n={46} c="#E8B878" /><Burst p={[6, 1.9, -2.9]} f={f} n={40} c="#7FF0E2" up={3} sp={1.1} r={0.06} e={0.4} /></>}
    {k === 'build' && lf > 56 && <Inst n={150} g={geo('conf', () => new THREE.BoxGeometry(0.2, 0.02, 0.12))} m={mat('#FFD166', glow('#FFC233', 0.45))} at={(i, o) => { const q = (lf - 56) / 40; const an = rnd(i) * 6.28, R = (1 + rnd(i, 2) * 11) * Math.min(1, q * 1.6); o.position.set(Math.cos(an) * R, 8 + rnd(i, 3) * 6 * Math.min(1, q * 2) - q * q * 5, -5 + Math.sin(an) * R * 0.7); o.rotation.set(f / 5 + i, f / 7 + i * 2, 0); }} />}
    {STX.map((_, j) => <Station key={j} i={j} f={f} bad={bad} on={built} />)}
    {k !== 'flow' && [0, 1, 2, 3, 4].map((s) => { const m = bad ? 0 : ((f / 60) % 1) * 0; return <Product key={s} st={s} p={[STX[s] + m, 0.5, 0.6]} ry={bad ? Math.sin(s * 9) * 0.25 : 0} s={0.85} />; })}
    {k === 'flow' && <><Product st={pst} p={[px, 0.52 + Math.abs(Math.sin(f / 5)) * 0.03, 0.6]} s={1.12} />{[-8.5, -2.5, 3.6, 9.6].map((x, j) => { const d = Math.abs(px - x); return d < 1.1 ? Array.from({length: 10}, (_, q) => { const an = q / 10 * Math.PI * 2, R = 0.5 + ramp(px - x, -1.1, 1.1) * 2.2; return <Ball key={j + '-' + q} r={0.13} p={[x + Math.cos(an) * R, 1.3 + Math.sin(an) * R, 0.9]} c={q % 2 ? TEAL : ORG} o={glow(q % 2 ? TEAL : ORG, 0.8)} />; }) : null; })}</>}
    <Truck p={[k === 'cta' ? 19 + lf / 40 : 18.4, 0, 0.6]} f={k === 'cta' ? f : 0} />
    {k === 'hook' && ([[4, 6.2, '#E5383B'], [6.6, 5, '#3D7DD8'], [8.8, 6.6, '#FFB703'], [10.4, 5, '#8E5BD0'], [12.2, 6, '#2A9D8F']] as any[]).map(([x, z, c], j) => <Person key={j} p={[x, Math.abs(Math.sin(f / 5 + j)) * 0.14, z]} c={c} f={f + j * 7} act={j % 2 ? 'phone' : 'panic'} ry={j % 2 ? 0.7 : 0.5} s={1.12} />)}
    {/* hub */}
    {hub[1] > 0.05 && <group>
      <B s={[2.2, hub[1], 2.2]} p={[0, hub[1] / 2, -7.5]} c={NAVY} r={0.3} />
      <B s={[2.9, 2.9, 2.9]} p={[0, hub[1] + 1.3, -7.5]} c={TEAL} r={0.55} rot={[0, f / 45, 0]} o={glow(TEAL, 0.25)} />
      {[0, 1].map((r) => <mesh key={r} position={[0, hub[1] + 1.3, -7.5]} rotation={[Math.PI / 2 + (r ? 0.45 : -0.3), f / 40, 0]} geometry={geo('ring' + r, () => new THREE.TorusGeometry(2.7 + r * 0.55, 0.07, 10, 64))} material={mat(r ? NAVY : WHITE, glow(r ? '#2B6CB0' : WHITE, 0.4))} />)}
      {STX.map((x, j) => <React.Fragment key={j}><Pipe a={[0, hub[1] + 0.6, -6.4]} b={[x, 3.4, -4.4]} t={built} c={TEAL} f={f + j * 9} pulse={built > 0.95} /></React.Fragment>)}
    </group>}
    {/* scattered tools */}
    {trio > 0.02 && <>
      <group position={fly([-1.9, 11.5, 0])} rotation={[0.35, 0.5 + Math.sin(f / 20) * 0.15, 0.12]} scale={trio * 1.05}><B s={[2.5, 0.42, 3.1]} p={[0, 0, 0]} c="#A8322A" rot={[1.2, 0, 0]} /><B s={[2.3, 0.3, 2.9]} p={[0.06, 0.05, 0.17]} c="#FFF7E6" rot={[1.2, 0, 0]} /><B s={[2.5, 0.08, 3.1]} p={[0, 0.1, 0.32]} c="#C23B31" rot={[1.2, 0, 0]} /><B s={[1.5, 0.05, 0.6]} p={[0, 0.42, 0.44]} c="#FFE9C7" rot={[1.2, 0, 0]} ns /></group>
      <group position={fly([1.9, 8.9, 0.4])} rotation={[0, -0.4 + Math.sin(f / 17) * 0.15, -0.1]} scale={trio}><B s={[1.7, 3.1, 0.24]} c="#16202B" r={0.2} /><B s={[1.5, 2.8, 0.06]} p={[0, 0, 0.12]} c="#E7F6E9" r={0.05} ns />{[0, 1, 2, 3].map((q) => <B key={q} s={[0.95, 0.36, 0.05]} p={[q % 2 ? 0.2 : -0.2, 0.85 - q * 0.55, 0.17]} c={q % 2 ? '#25D366' : WHITE} ns />)}</group>
      <group position={fly([-1.8, 6.3, 0.6])} rotation={[-0.1, 0.35 + Math.sin(f / 23) * 0.12, 0.05]} scale={trio}><B s={[3.2, 2.3, 0.16]} c="#1E7145" r={0.1} />{Array.from({length: 20}, (_, q) => <B key={q} s={[0.66, 0.34, 0.05]} p={[-1.1 + (q % 4) * 0.73, 0.78 - Math.floor(q / 4) * 0.4, 0.1]} c={[6, 13].includes(q) && Math.floor(f / 8) % 2 ? '#FF4D5E' : WHITE} ns r={0.03} />)}</group>
      {k === 'problem' && [[[-0.7, 10.4, 0.2], [1.1, 9.9, 0.4]], [[1.0, 7.9, 0.4], [-0.4, 7.2, 0.6]]].map(([a, b], q) => [0, 1, 2, 3].map((s) => <Ball key={q + '-' + s} r={0.12} p={mix(a as V3, b as V3, s / 3)} c={RED} o={glow('#FF2D43', Math.floor(f / 6 + s) % 2 ? 0.9 : 0.1)} />))}
    </>}
    {/* wood rack */}
    <group position={[-9.8, 0, 6]}><B s={[5, 0.2, 2.2]} p={[0, 0.1, 0]} c="#8FA5BB" />{[-2.4, 2.4].map((x) => <B key={x} s={[0.2, 4.6, 0.3]} p={[x, 2.3, -0.9]} c={NAVY} />)}
      {Array.from({length: planks}, (_, j) => <B key={j} s={[4.3, 0.3, 0.62]} p={[0, 0.38 + Math.floor(j / 3) * 0.34, (j % 3) * 0.68 - 0.68]} c={j % 2 ? WOOD : WOOD2} />)}</group>
    {k === 'stock' && <Person p={[-13.2, 0, 7.2]} c={ORG} f={f} ry={0.9} act={t > 0.45 && t < 0.65 ? 'panic' : 'work'} hat={ORG} s={1.15} />}
    {/* phone */}
    {k === 'phone' && <group position={[12, 5.2 + Math.sin(f / 22) * 0.1, 6]} rotation={[-0.03, 0.22 - t * 0.5, 0.02]} scale={0.6 + 0.4 * Math.min(1.05, pop(lf, 3))}><B s={[4.3, 8.7, 0.42]} c="#111B26" r={0.21} /><Plane w={3.92} h={8.1} p={[0, 0, 0.225]} t={phoneTex(lf / 1000 + t, tap)} />
      {t > 0.2 && t < 0.5 && <group position={[1.1 + (1 - ramp(t, 0.2, tap)) * 2.4, -3.6 - (1 - ramp(t, 0.2, tap)) * 2, 0.75 - ramp(t, tap - 0.03, tap) * 0.3]} rotation={[-0.5, -0.2, 0.35]}><B s={[0.62, 1.9, 0.6]} p={[0.1, -0.8, 0]} c="#C68A5E" r={0.29} /></group>}</group>}
    {/* owner island */}
    <group position={[36, 0, 0]}>
      <B s={[13, 0.5, 11]} p={[0, -0.26, 0.6]} c="#DFE5EC" r={0.12} /><B s={[8.8, 8.1, 0.36]} p={[0, 5.3, -1.6]} c={NAVY} r={0.18} />
      {k === 'owner' && <Plane w={8.4} h={7.7} p={[0, 5.3, -1.4]} t={dashTex(lf)} />}
      <B s={[3.6, 0.2, 1.5]} p={[0.6, 1.25, 3]} c={WOOD} /><B s={[0.2, 1.2, 1.2]} p={[-0.9, 0.6, 3]} c={WOOD2} /><B s={[0.2, 1.2, 1.2]} p={[2.1, 0.6, 3]} c={WOOD2} />
      <Person p={[-2.4, 0, 3.2]} c={WHITE} f={f} act="tea" ry={0.5} s={1.15} /><Cyl r={0.2} r2={0.27} h={0.42} p={[1.3, 1.56, 3.3]} c={ORG} />
      {[0, 1, 2].map((s) => { const q = (f / 45 + s / 3) % 1; return <Ball key={s} r={0.1} p={[1.3 + Math.sin(q * 6 + s) * 0.12, 1.85 + q * 1.1, 3.3]} c={WHITE} o={{transparent: true, opacity: 0.75 * (1 - q)}} />; })}
    </group>
    {/* other businesses */}
    {k === 'cta' && ([[-9.5, 18], [0, 18], [9.5, 18], [-5, 25.5], [5, 25.5]] as [number, number][]).map(([x, z], j) => { const s = pop(lf, 8 + j * 6); return s > 0.02 ? <group key={j} position={[x, 0, z]} scale={s * 1.15}>
      <B s={[7, 0.5, 6]} p={[0, -0.26, 0]} c={WHITE} r={0.24} /><Pipe a={[0, 0.2, -3]} b={[-x * 0.2, 0.2, j > 2 ? -5 : -7]} t={ramp(lf, 14 + j * 6, 34 + j * 6)} c={TEAL} f={f} />
      {j === 0 && <><B s={[4.2, 3, 3]} p={[0, 1.5, -0.6]} c="#E8F3FD" /><B s={[0.5, 1.6, 0.2]} p={[0, 2, 1]} c="#E5383B" /><B s={[1.6, 0.5, 0.2]} p={[0, 2, 1]} c="#E5383B" /></>}
      {j === 1 && <><Cyl r={0.14} h={4.4} p={[0, 1.8, 0]} rot={[0, 0, Math.PI / 2]} c="#7F95AB" />{[-1.9, -1.45, 1.45, 1.9].map((d) => <Cyl key={d} r={Math.abs(d) > 1.6 ? 1 : 1.35} h={0.34} p={[d, 1.8, 0]} rot={[0, 0, Math.PI / 2]} c={NAVY} />)}</>}
      {j === 2 && <><B s={[4.4, 2.6, 2.6]} p={[0, 1.3, -0.6]} c="#FDEBD3" />{[0, 1, 2, 3, 4].map((q) => <B key={q} s={[0.94, 0.2, 1.5]} p={[-1.88 + q * 0.94, 2.75, 1.05]} rot={[0.35, 0, 0]} c={q % 2 ? WHITE : '#E5383B'} />)}</>}
      {j === 3 && <><B s={[4.6, 2.4, 2.4]} p={[0, 1.2, -0.4]} c="#FFE08A" /><B s={[1.6, 3.8, 1.6]} p={[0, 1.9, -0.4]} c={ORG} /><Cyl r={1.35} r2={0.02} h={1.3} p={[0, 4.4, -0.4]} c="#C23B31" /></>}
      {j === 4 && [0, 1, 2].map((q) => <B key={q} s={[1.6, 2.4 + q * 1.5, 1.8]} p={[-1.9 + q * 1.9, 1.2 + q * 0.75, 0]} c={['#BFD9F2', '#7FB2E5', '#3D7DD8'][q]} />)}
    </group> : null; })}
  </>;
};

/* ---------- 2D overlay ---------- */
const Cap: React.FC<{s: Sc; lf: number}> = ({s, lf}) => {
  const words = s.cap.split(' '); const tot = words.reduce((a, w) => a + w.length + 2, 0); const vd = (s.dur - (s.kind === 'cta' ? 1.6 : 0.42)) * FPS; let at = 4; const T = words.map((w) => { const d = ((w.length + 2) / tot) * vd; const r = [at, at + d]; at += d; return r; });
  let cur = T.findIndex(([a, b]) => lf >= a && lf < b); if (cur < 0) cur = lf < 4 ? 0 : words.length - 1;
  const g = Math.floor(cur / 4) * 4; const st = T[g][0];
  return <div style={{position: 'absolute', left: 50, right: 50, top: 1500, textAlign: 'center', fontFamily: 'Poppins', fontWeight: 800, fontSize: 64, lineHeight: 1.22, transform: `scale(${0.9 + 0.1 * Math.min(1, ramp(lf, st, st + 4))})`}}>
    {words.slice(g, g + 4).map((w, j) => { const bad = w.startsWith('~'), good = w.startsWith('*'); const on = g + j === cur; const c = bad ? RED : good ? GREEN : on ? '#0C9C8C' : NAVY; return <span key={j} style={{color: c, marginRight: 18, display: 'inline-block', WebkitTextStroke: '12px #fff', paintOrder: 'stroke fill', filter: 'drop-shadow(0 4px 8px rgba(11,42,74,.25))', transform: on ? 'translateY(-6px)' : undefined}}>{w.replace(/[~*]/g, '')}</span>; })}</div>;
};
const Tag: React.FC<{x: number; y: number; s: number; bg?: string; c?: string; z?: number; children: any}> = ({x, y, s, bg = WHITE, c = NAVY, z = 38, children}) => s < 0.02 ? null : <div style={{position: 'absolute', left: Math.min(W - 40, Math.max(40, x)), top: y, transform: `translate(${x > 780 ? '-85%' : x < 300 ? '-15%' : '-50%'},-100%) scale(${s})`, transformOrigin: 'bottom center', background: bg, color: c, fontFamily: 'Poppins', fontWeight: 800, fontSize: z, padding: '14px 28px', borderRadius: 24, whiteSpace: 'nowrap', boxShadow: '0 12px 30px rgba(11,42,74,.28)'}}>{children}</div>;

export const System3D: React.FC<S3Props> = ({scenes, brand = 'COUPER AI'}) => {
  const f = useCurrentFrame(); let a = 0, idx = 0; for (let i = 0; i < scenes.length; i++) { const n = scenes[i].dur * FPS; if (f < a + n || i === scenes.length - 1) { idx = i; break; } a += n; }
  const s = scenes[idx], lf = f - a, n = s.dur * FPS, t = Math.min(1, lf / n), k = s.kind; const order = scenes.map((q) => q.kind);
  const cam = React.useMemo(() => { const c = new THREE.PerspectiveCamera(34, W / H, 0.1, 400); (c as any).manual = true; return c; }, []);
  let C = camOf(k, t, f); if (idx > 0) { const b = ease(ramp(lf, 0, 20)); const P = camOf(scenes[idx - 1].kind, 1, f); if (b < 1) { const mid = Math.sin(b * Math.PI) * 5; C = {p: mix(P.p, C.p, b), t: mix(P.t, C.t, b)}; C.p = [C.p[0], C.p[1] + mid, C.p[2] + mid]; } }
  cam.position.set(...C.p); cam.lookAt(...C.t); cam.updateProjectionMatrix(); cam.updateMatrixWorld(true);
  const pj = (p: V3) => { const v = new THREE.Vector3(...p).project(cam); return {x: (0.5 + v.x / 2) * W, y: (0.5 - v.y / 2) * H}; };
  const L = (p: V3, sc: number, ch: any, o: any = {}) => { const q = pj(p); return <Tag x={q.x} y={q.y} s={sc} {...o}>{ch}</Tag>; };
  const bi = order.indexOf('build'); const day = idx < bi ? 0 : idx > bi ? 1 : ease(ramp(lf, 34, 62)); const dark = day < 0.5; const sky = lerpC('#101C36', '#BFDDF3', day); const INK = dark ? '#FFFFFF' : NAVY;
  const hs = idx === 0 ? 1 : Math.min(1.06, pop(lf, 5)); const settled = idx === 0 ? 1 : ramp(lf, 14, 20);
  const px = flowX(t); const st = px < -8.5 ? 0 : px < -2.5 ? 1 : px < 3.6 ? 2 : px < 9.6 ? 3 : 4; const names = ['Order', 'Cutting', 'Frame', 'Polish', 'Packing'];
  return <AbsoluteFill style={{background: '#101C36'}}>
    <ThreeCanvas width={W} height={H} camera={cam as any} flat shadows={{type: THREE.PCFSoftShadowMap} as any} gl={{antialias: false, alpha: false}}>
      <color attach="background" args={['#' + sky.getHexString()]} /><Post cam={cam} day={day} />
      <fog attach="fog" args={['#' + sky.getHexString(), (k === 'cta' ? 90 : 45) + 45 * day, (k === 'cta' ? 190 : 95) + 130 * day]} />
      <hemisphereLight args={['#ffffff', '#7E9BC0', 0.34 + 0.3 * day]} />
      <Sun day={day} t={C.t} wide={k === 'cta'} /><directionalLight position={[-20, 14, 20]} intensity={0.3 - 0.12 * day} color="#A9CBFF" />
      <Water f={f} day={day} cam={C.p} far={sky} /><Land day={day} f={f} /><World k={k} lf={lf} t={t} f={f} idx={idx} order={order} />
    </ThreeCanvas>
    {/* tags */}
    {k === 'hook' && ([['Mera sofa kahan hai? 😡', [4, 3.5, 6.2], 0], ['Lakdi khatam!', [-3.5, 3.6, 0], 18], ['Kiska order late hai?', [2.4, 4, -1], 34], ['Paisa aaya kya?', [9, 3.7, 0], 50], ['☎️ 50 call roz!', [12.2, 3.6, 6], 66]] as any[]).map(([x, p, d], i) => <React.Fragment key={i}>{L(p, i === 0 ? 1 : pop(lf, d), x, {bg: RED, c: WHITE, z: 34 + i * 2})}</React.Fragment>)}
    {k === 'problem' && <>{L([1.6, 11.9, 0], pop(lf, 14), '📒 Order diary mein')}{L([-1.7, 8.8, 0.4], pop(lf, 34), '💬 Design WhatsApp par')}{L([1.9, 5.9, 0.6], pop(lf, 54), '📊 Hisaab Excel mein')}</>}
    {k === 'build' && settled > 0 && (() => { const q = pj([0, 6.9, -7.5]); const z = pop(lf, 14); return <><div style={{position: 'absolute', left: q.x - 75, top: q.y - 75, width: 150, height: 150, borderRadius: 40, background: '#fff', transform: `scale(${z})`, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: '0 10px 30px rgba(11,42,74,.3)'}}><Img src={staticFile('couper_mark.png')} style={{width: 110, height: 110, objectFit: 'contain'}} /></div>{STX.map((x, i) => <React.Fragment key={i}>{L([x, 4.4, -3.9], pop(lf, 46 + i * 4), names[i], {z: 28, bg: TEAL, c: WHITE})}</React.Fragment>)}</>; })()}
    {k === 'flow' && settled > 0 && <>{L([px, 3.1, 0.6], 1, <>#1042 · {names[st]} <span style={{color: GREEN}}>✓</span></>, {z: 40})}
      <div style={{position: 'absolute', left: 60, right: 60, zIndex: 3, top: 425, display: 'flex', justifyContent: 'space-between', background: 'rgba(255,255,255,.94)', borderRadius: 32, padding: '20px 6px 14px', boxShadow: '0 12px 30px rgba(11,42,74,.18)'}}>{names.map((q, i) => <div key={i} style={{textAlign: 'center', fontFamily: 'Poppins', fontWeight: 700, fontSize: 28, color: i <= st ? GREEN : '#8CA2B8', width: 170}}><div style={{margin: '0 auto 8px', width: 62, height: 62, borderRadius: 31, background: i <= st ? GREEN : '#fff', border: `5px solid ${i <= st ? GREEN : '#C5D3E2'}`, color: '#fff', fontSize: 36, lineHeight: '54px', transform: `scale(${i === st ? 1.18 : 1})`}}>{i <= st ? '✓' : ''}</div>{q}</div>)}</div></>}
    {k === 'phone' && (() => { const z = pop(lf, Math.round(n * 0.44)); return z < 0.02 ? null : <div style={{position: 'absolute', left: 70, right: 70, top: 1165, background: '#fff', borderRadius: 36, padding: '26px 34px', fontFamily: 'Poppins', boxShadow: '0 20px 50px rgba(11,42,74,.35)', transform: `translateY(${(1 - z) * 260}px) scale(${0.8 + 0.2 * z})`, borderLeft: '16px solid #25D366'}}><div style={{fontWeight: 800, fontSize: 34, color: '#128C4A'}}>WhatsApp · Sharma ji ko gaya ✓✓</div><div style={{fontWeight: 600, fontSize: 40, color: NAVY, marginTop: 8, lineHeight: 1.3}}>Namaste! Aapke sofe ki polish ho gayi 🛋️ Delivery shukravar ko.</div></div>; })()}
    {k === 'stock' && settled > 0 && <>{t < 0.6 ? L([-9.8, 5.2, 5], t > 0.34 ? pop(lf, Math.round(n * 0.34)) : 0, '⚠️ Lakdi 2 din ki bachi', {bg: RED, c: WHITE, z: 44}) : L([-9.8, 5.2, 5], pop(lf, Math.round(n * 0.6)), '✅ Supplier ko order gaya', {bg: GREEN, c: WHITE, z: 44})}</>}
    {k === 'cta' && ([['Clinic', [-9.5, 4.6, 18]], ['Gym', [0, 4.6, 18]], ['Dukaan', [9.5, 4.6, 18]], ['School', [-5, 6.6, 25.5]], ['Real estate', [5, 7.4, 25.5]]] as any[]).map(([x, p], i) => <React.Fragment key={i}>{L(p, pop(lf, 16 + i * 6), x, {z: 30})}</React.Fragment>)}
    <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 470, background: dark ? 'linear-gradient(180deg,rgba(12,20,40,.94) 0%,rgba(12,20,40,.8) 62%,rgba(12,20,40,0) 100%)' : 'linear-gradient(180deg,rgba(247,251,255,.96) 0%,rgba(247,251,255,.88) 62%,rgba(247,251,255,0) 100%)'}} />
    {/* header */}
    <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 8, background: 'rgba(11,42,74,.1)'}}><div style={{height: 8, width: `${((idx + t) / scenes.length) * 100}%`, background: TEAL}} /></div>
    <div style={{position: 'absolute', left: 56, top: 70, display: 'flex', alignItems: 'center', gap: 14, fontFamily: 'Poppins', fontWeight: 800, fontSize: 32, color: INK, letterSpacing: 1}}><Img src={staticFile('couper_mark.png')} style={{width: 54, height: 54, objectFit: 'contain', background: dark ? '#fff' : undefined, borderRadius: 14, padding: dark ? 6 : 0}} />{brand}</div>
    <div style={{position: 'absolute', left: 56, right: 56, top: 150, transform: `translateY(${(1 - hs) * -40}px)`, opacity: Math.min(1, hs)}}>
      {s.k && <div style={{display: 'inline-block', background: s.tone === 'bad' ? RED : s.tone === 'good' ? GREEN : TEAL, color: '#fff', fontFamily: 'Poppins', fontWeight: 800, fontSize: 32, padding: '8px 24px', borderRadius: 16, marginBottom: 12}}>{s.k}</div>}
      <div style={{fontFamily: 'Poppins', fontWeight: 900, fontSize: Math.min(92, 1750 / Math.max(s.h1.length, (s.h2 || '').length)), lineHeight: 1.08, color: INK, WebkitTextStroke: dark ? '14px rgba(12,20,40,.9)' : '14px rgba(255,255,255,.9)', paintOrder: 'stroke fill'}}>{s.h1}{s.h2 && <><br /><span style={{color: s.tone === 'bad' ? (dark ? '#FF5C6E' : RED) : s.tone === 'good' ? (dark ? '#2EE59D' : GREEN) : '#0C9C8C'}}>{s.h2}</span></>}</div></div>
    {k === 'cta' ? <div style={{position: 'absolute', left: 60, right: 60, top: 1180, textAlign: 'center', fontFamily: 'Poppins'}}>
      <div style={{transform: `scale(${pop(lf, 26)})`, background: NAVY, borderRadius: 40, padding: '30px 30px', color: '#fff', boxShadow: '0 24px 60px rgba(11,42,74,.45)'}}><div style={{fontWeight: 700, fontSize: 40, color: '#A9D8FF'}}>DM karo</div><div style={{fontWeight: 900, fontSize: 72, lineHeight: 1.1, color: '#2FE3CF'}}>APNE BUSINESS<br />KA NAAM</div></div>
      <div style={{transform: `scale(${pop(lf, 44)})`, marginTop: 20, display: 'flex', justifyContent: 'center', gap: 16, fontWeight: 800, fontSize: 31, color: '#fff'}}><span style={{background: '#1FA855', borderRadius: 20, padding: '12px 22px'}}>WhatsApp 96755 47948</span><span style={{background: TEAL, borderRadius: 20, padding: '12px 22px'}}>couperai.in</span></div></div> : <Cap s={s} lf={lf} />}
    {k === 'cta' && <div style={{position: 'absolute', left: 0, right: 0, top: 1640, textAlign: 'center', fontFamily: 'Poppins', fontWeight: 800, fontSize: 40, color: NAVY, transform: `scale(${pop(lf, 60)})`}}>📌 Save · 🔁 Share · ➕ Follow</div>}
    {(k === 'owner' || k === 'phone' || k === 'flow') && <div style={{position: 'absolute', right: 40, top: 1800, fontFamily: 'Poppins', fontWeight: 600, fontSize: 24, color: '#5B748E'}}>Demo data</div>}
  </AbsoluteFill>;
};
const dayC = (d: number) => '#' + lerpC('#8FB2F0', '#FFF3DF', d).getHexString();
const Sun: React.FC<{t: V3; wide: boolean; day: number}> = ({t, wide, day}) => {
  const tg = React.useMemo(() => new THREE.Object3D(), []); tg.position.set(...t); tg.updateMatrixWorld(); const r = wide ? 42 : 22;
  return <><primitive object={tg} /><directionalLight key={String(wide)} position={[t[0] + 14, t[1] + 30, t[2] + 16]} target={tg} intensity={0.75 + 0.75 * day} color={dayC(day)} castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-r} shadow-camera-right={r} shadow-camera-top={r} shadow-camera-bottom={-r} shadow-camera-far={110} shadow-bias={-0.0006} shadow-normalBias={0.04} /></>;
};
