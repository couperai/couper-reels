// Kit for "refined plate projection": loaders, projection material, plate depth pre-pass, planar reflection,
// particles (rain / splashes / smoke / dust), light cones, 3D type. All deterministic in t.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { FontLoader } from 'three/addons/loaders/FontLoader.js';
import { TextGeometry } from 'three/addons/geometries/TextGeometry.js';
export { THREE };
export const lerp = (a, b, x) => a + (b - a) * x;
export const sat = (x) => Math.min(1, Math.max(0, x));
export const smooth = (a, b, x) => { const t = sat((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const easeOut = (x) => 1 - Math.pow(1 - sat(x), 3);
export const easeIn = (x) => Math.pow(sat(x), 3);
export const easeInOut = (x) => { x = sat(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
export function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
/** Blender (Z up) -> three (Y up) */
export const B = (x, y, z) => new THREE.Vector3(x, z, -y);

// ---------------------------------------------------------------- loading
const _img = {}, _glb = {}; export const fonts = {};
export function loadImage(url) { return _img[url] || (_img[url] = new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = () => rej(new Error('img ' + url)); i.src = url; })); }
export async function loadTex(url, o = {}) {
  const img = await loadImage(url); const t = new THREE.Texture(img); t.colorSpace = o.linear ? THREE.NoColorSpace : THREE.SRGBColorSpace;
  t.minFilter = o.mip ? THREE.LinearMipmapLinearFilter : THREE.LinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = !!o.mip; t.anisotropy = o.aniso || 1;
  t.wrapS = t.wrapT = o.repeat ? THREE.RepeatWrapping : THREE.ClampToEdgeWrapping; t.flipY = o.flipY === undefined ? true : o.flipY; t.needsUpdate = true; return t;
}
/** small blurred copy of a plate (fallback for surfaces the plate camera could not see) */
export async function blurTex(url, k = 24) {
  const img = await loadImage(url); const c = document.createElement('canvas'); c.width = Math.round(img.width / k); c.height = Math.round(img.height / k);
  const x = c.getContext('2d'); x.filter = 'blur(1px)'; x.drawImage(img, 0, 0, c.width, c.height);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.minFilter = t.magFilter = THREE.LinearFilter; t.generateMipmaps = false; return t;
}
export async function loadGLB(url) { if (!_glb[url]) _glb[url] = new GLTFLoader().loadAsync(url); const g = await _glb[url]; const s = g.scene.clone(true); s.updateMatrixWorld(true); return s; }
export async function loadJSON(url) { return (await fetch(url)).json(); }
export async function loadFonts() { const L = new FontLoader(); for (const n of ['anton', 'cardo']) if (!fonts[n]) fonts[n] = await L.loadAsync(`/film/fonts/${n}.json`); return fonts; }
/** camera exported from Blender: {pos, quat, fov} in three space */
export function camOf(root, name) {
  let o = root.getObjectByName(name); if (!o) throw new Error('no camera ' + name); let c = o.isCamera ? o : null; if (!c) o.traverse(k => { if (k.isCamera) c = k; });
  c.updateWorldMatrix(true, false); const pos = new THREE.Vector3(), quat = new THREE.Quaternion(), s = new THREE.Vector3(); c.matrixWorld.decompose(pos, quat, s); return { pos, quat, fov: c.fov };
}
export function setCam(cam, a, b, k, fovMul = 1) { cam.position.lerpVectors(a.pos, b.pos, k); cam.quaternion.slerpQuaternions(a.quat, b.quat, k); cam.fov = lerp(a.fov, b.fov, k) * fovMul; cam.updateProjectionMatrix(); cam.updateMatrixWorld(true); }
export function byPrefix(root, ...pre) { const out = []; root.traverse(o => { if (pre.some(p => o.name.startsWith(p))) out.push(o); }); return out; }
export function meshesUnder(o) { const out = []; o.traverse(k => { if (k.isMesh) out.push(k); }); return out; }

// ---------------------------------------------------------------- plate projection
const TONE = /* glsl */`
vec3 aces(vec3 x){ return clamp((x*(2.51*x+0.03))/(x*(2.43*x+0.59)+0.14),0.0,1.0); }
vec3 invAces(vec3 y){ y=clamp(y,0.0,0.985); vec3 a=2.43*y-2.51, b=0.59*y-0.03, c=0.14*y; return (-b-sqrt(max(b*b-4.0*a*c,0.0)))/(2.0*a); }
`;
const NOISE = /* glsl */`
float h21(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float vn(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y); }
float fbm(vec2 p){ float a=.5,s=0.; for(int i=0;i<4;i++){ s+=a*vn(p); p=p*2.03+17.1; a*=.5; } return s; }
`;
export const GLSL = { TONE, NOISE };
const NL = 4;
const PV = /* glsl */`
uniform mat4 uVPA, uObj; uniform float uUseObj;
varying vec4 vPA; varying vec3 vW, vN; varying float vVz;
void main(){
  vec4 wp = modelMatrix*vec4(position,1.0);
  vec4 pp = uUseObj>0.5 ? uObj*vec4(position,1.0) : wp;
  vPA = uVPA*pp; vW = wp.xyz; vN = normalize(mat3(modelMatrix)*normal);
  vec4 mv = viewMatrix*wp; vVz = -mv.z; gl_Position = projectionMatrix*mv;
}`;
const PF = /* glsl */`
precision highp float;
uniform sampler2D tA, tB, tBlur, tDA, tRefl; uniform vec2 uNF; uniform float uHasB, uOcc, uGain, uTime, uWet, uReflK, uRipple, uLive, uAlpha, uSpecK, uFallK, uEmit;
uniform vec3 uTint, uFogCol, uCamPos; uniform float uFogDen, uFogH; uniform mat4 uReflVP;
uniform vec3 uLPos[${NL}], uLCol[${NL}], uLDir[${NL}]; uniform vec4 uLPar[${NL}]; // cosOuter, cosInner, range, ambient-ish wrap
uniform vec4 uBlob[6]; uniform vec4 uBlobB[6]; uniform float uRipS;
varying vec4 vPA; varying vec3 vW, vN; varying float vVz;
${TONE}${NOISE}
float lin(float d){ float z=d*2.0-1.0; return 2.0*uNF.x*uNF.y/(uNF.y+uNF.x-z*(uNF.y-uNF.x)); }
void main(){
  vec3 ndc = vPA.xyz/vPA.w; vec2 uv = ndc.xy*0.5+0.5; vec2 uvc = clamp(uv,0.002,0.998);
  vec3 c = texture2D(tA, uvc).rgb;
  if(uHasB>0.5) c = texture2D(tB, uvc).rgb;
  if(uOcc>0.5){
    float zf = lin(ndc.z*0.5+0.5), v=0.0; vec2 px = vec2(1.0/1024.0, 1.0/1820.0);
    for(int i=0;i<4;i++){ vec2 o = vec2(float(i/2)-0.5, float(i-2*(i/2))-0.5)*1.5*px; v += step(zf, lin(texture2D(tDA, uvc+o).r)*1.035+0.03); }
    v*=0.25; if(vPA.w<0.0) v=0.0;
    c = mix(texture2D(tBlur, uvc).rgb*uFallK, c, v);
  }
  float eb = smoothstep(0.0,0.035,min(min(uv.x,1.0-uv.x),min(uv.y,1.0-uv.y))); if(vPA.w<0.0) eb = 0.0;
  c = mix(texture2D(tBlur, uvc).rgb, c, eb);
  c = invAces(c)*uGain*uTint;
  vec3 N = normalize(vN); vec3 V = normalize(uCamPos-vW); float shd = 1.0;
#ifdef WET
  // rain ripples + puddle mask -> perturbed normal, planar reflection of the live layer, blob shadows
  vec2 gp = vW.xz; vec2 gq = gp*uRipS; float pud = smoothstep(0.42,0.62,fbm(gq*0.35+3.7));
  vec2 rp = vec2(0.0);
  for(int k=0;k<3;k++){ float sc = 1.3+float(k)*0.9; vec2 cell = floor(gq*sc), f = fract(gq*sc)-0.5; float h = h21(cell+float(k)*7.3); float ph = fract(uTime*(0.9+h*0.6)+h*10.0); vec2 o = (vec2(h21(cell+1.7),h21(cell+9.1))-0.5)*0.6; vec2 d = f-o; float r = length(d); float w = sin((r-ph*0.45)*60.0)*(1.0-smoothstep(0.0,0.06,abs(r-ph*0.45)))*(1.0-ph); rp += normalize(d+1e-4)*w; }
  N = normalize(N + vec3(rp.x,0.0,rp.y)*uRipple*0.35);
  for(int k=0;k<6;k++){ if(uBlob[k].w>0.0){ vec2 d = gp-uBlob[k].xy; float cs=cos(uBlobB[k].z), sn=sin(uBlobB[k].z); d = vec2(cs*d.x+sn*d.y,-sn*d.x+cs*d.y); vec2 q = abs(d)/uBlobB[k].xy; float s = smoothstep(1.25,0.55,max(q.x,q.y)); float s2 = smoothstep(1.0,0.2,length(q)); shd *= 1.0-uBlob[k].w*mix(s,s2,0.5); } }
  c *= shd;
  vec4 rc = uReflVP*vec4(vW,1.0); vec2 ruv = rc.xy/rc.w*0.5+0.5 + rp*uRipple*0.012 + (vec2(vn(gp*9.0),vn(gp*9.0+5.0))-0.5)*0.006;
  float F = 0.04+0.96*pow(1.0-max(dot(V,vec3(0,1,0)),0.0),4.0);
  vec4 rf = texture2D(tRefl, clamp(ruv,0.001,0.999)); rf += texture2D(tRefl, clamp(ruv+vec2(0.0,0.006),0.001,0.999)); rf += texture2D(tRefl, clamp(ruv-vec2(0.0,0.008),0.001,0.999)); rf*=0.3333;
  float wet = uWet*(0.55+0.45*pud);
  c = mix(c, rf.rgb, clamp(rf.a*F*wet*uReflK,0.0,0.92)); c += rf.rgb*(1.0-rf.a)*F*wet*uReflK;
#endif
  if(uLive>0.0){
    vec3 alb = c*1.6+0.012; vec3 acc = vec3(0.0);
    for(int i=0;i<${NL};i++){
      vec3 L = uLPos[i]-vW; float d = length(L); L/=d; float sp = smoothstep(uLPar[i].x,uLPar[i].y,dot(-L,uLDir[i])); float at = 1.0/(1.0+d*d/(uLPar[i].z*uLPar[i].z));
      float nl = max(dot(N,L)*(1.0-uLPar[i].w)+uLPar[i].w,0.0); acc += uLCol[i]*sp*at*nl*alb;
#ifdef WET
      vec3 H = normalize(L+V); acc += uLCol[i]*sp*at*pow(max(dot(N,H),0.0),180.0)*uSpecK*(0.3+0.7*pud);
#endif
    }
    c += acc*uLive*shd;
  }
  c += c*uEmit;
  float fd = 1.0-exp(-vVz*uFogDen*exp(-max(vW.y,0.0)*uFogH)); c = mix(c, uFogCol, fd);
  gl_FragColor = vec4(c, uAlpha);
}`;
/** shared uniform block for one shot's projected surfaces */
export function projShared() {
  const z3 = () => new THREE.Vector3();
  return {
    uTime: { value: 0 }, uCamPos: { value: z3() }, uFogCol: { value: new THREE.Vector3(.02, .05, .055) }, uFogDen: { value: 0 }, uFogH: { value: 0 },
    uLPos: { value: [z3(), z3(), z3(), z3()] }, uLCol: { value: [z3(), z3(), z3(), z3()] }, uLDir: { value: [new THREE.Vector3(0, -1, 0), new THREE.Vector3(0, -1, 0), new THREE.Vector3(0, -1, 0), new THREE.Vector3(0, -1, 0)] },
    uLPar: { value: [new THREE.Vector4(-2, -1.5, 5, .2), new THREE.Vector4(-2, -1.5, 5, .2), new THREE.Vector4(-2, -1.5, 5, .2), new THREE.Vector4(-2, -1.5, 5, .2)] },
    uReflVP: { value: new THREE.Matrix4() }, tRefl: { value: null }, uRipS: { value: 1 }, uBlob: { value: [0, 1, 2, 3, 4, 5].map(() => new THREE.Vector4(0, 0, 0, 0)) }, uBlobB: { value: [0, 1, 2, 3, 4, 5].map(() => new THREE.Vector4(1, 1, 0, 0)) },
  };
}
export function projMat(sh, o) {
  const u = {
    ...sh, tA: { value: o.plate }, tB: { value: o.plateB || o.plate }, tBlur: { value: o.blur || o.plate }, tDA: { value: o.depth || null }, uNF: { value: new THREE.Vector2(o.near || .05, o.far || 600) },
    uVPA: { value: o.vp }, uObj: { value: o.obj || new THREE.Matrix4() }, uUseObj: { value: o.obj ? 1 : 0 }, uHasB: { value: o.plateB ? 1 : 0 }, uOcc: { value: o.depth ? 1 : 0 },
    uGain: { value: o.gain === undefined ? 1 : o.gain }, uTint: { value: new THREE.Vector3(1, 1, 1) }, uWet: { value: o.wet === undefined ? 1 : o.wet }, uReflK: { value: o.reflK === undefined ? 1 : o.reflK }, uRipple: { value: o.ripple === undefined ? 1 : o.ripple },
    uLive: { value: o.live === undefined ? 1 : o.live }, uAlpha: { value: 1 }, uSpecK: { value: o.spec === undefined ? 1.5 : o.spec }, uFallK: { value: o.fall === undefined ? .75 : o.fall }, uEmit: { value: 0 },
  };
  const m = new THREE.ShaderMaterial({ vertexShader: PV, fragmentShader: PF, uniforms: u, defines: o.wetGround ? { WET: 1 } : {}, side: o.side === undefined ? THREE.DoubleSide : o.side, transparent: !!o.transparent, depthWrite: o.depthWrite !== false, blending: o.blending || THREE.NormalBlending });
  m.userData.proj = true; return m;
}
/** view-projection matrix of a plate camera ({pos,quat,fov}) at the given aspect */
export function plateVP(pc, aspect, near = .05, far = 600) {
  const c = new THREE.PerspectiveCamera(pc.fov, aspect, near, far); c.position.copy(pc.pos); c.quaternion.copy(pc.quat); c.updateMatrixWorld(true); c.updateProjectionMatrix();
  return { vp: new THREE.Matrix4().multiplyMatrices(c.projectionMatrix, c.matrixWorldInverse), cam: c };
}
const _depthMat = new THREE.MeshBasicMaterial({ colorWrite: true, color: 0, side: THREE.DoubleSide });
/** depth map of the scene as the plate camera saw it (for the visibility test) */
export function plateDepth(renderer, scene, cam, hide = []) {
  const rt = new THREE.WebGLRenderTarget(1024, 1820, { depthBuffer: true, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
  rt.depthTexture = new THREE.DepthTexture(1024, 1820); rt.depthTexture.type = THREE.UnsignedIntType; rt.depthTexture.minFilter = rt.depthTexture.magFilter = THREE.NearestFilter;
  const vis = hide.map(o => o.visible); hide.forEach(o => o.visible = false);
  const om = scene.overrideMaterial; scene.overrideMaterial = _depthMat; renderer.setRenderTarget(rt); renderer.setClearColor(0, 1); renderer.clear(); renderer.render(scene, cam); scene.overrideMaterial = om;
  hide.forEach((o, i) => o.visible = vis[i]); renderer.setRenderTarget(null); return rt.depthTexture;
}

// ---------------------------------------------------------------- planar reflection (y = h plane) of selected layers
export class Mirror {
  constructor(renderer, w, h, y = 0) { this.r = renderer; this.y = y; this.rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, depthBuffer: true, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }); this.cam = new THREE.PerspectiveCamera(); this.vp = new THREE.Matrix4(); this.plane = new THREE.Plane(new THREE.Vector3(0, 1, 0), -y); }
  render(scene, cam, layer) {
    const c = this.cam; c.fov = cam.fov; c.aspect = cam.aspect; c.near = cam.near; c.far = cam.far; c.updateProjectionMatrix();
    const m = new THREE.Matrix4().set(1, 0, 0, 0, 0, -1, 0, 2 * this.y, 0, 0, 1, 0, 0, 0, 0, 1);
    c.matrixAutoUpdate = false; c.matrix.multiplyMatrices(m, cam.matrixWorld); c.updateMatrixWorld(true); c.matrixWorldInverse.copy(c.matrixWorld).invert();
    this.vp.multiplyMatrices(c.projectionMatrix, c.matrixWorldInverse);
    const r = this.r; c.layers.set(layer);
    r.setRenderTarget(this.rt); r.setClearColor(0, 0); r.clear(); r.render(scene, c); r.setClearColor(0, 1);
  }
}

// ---------------------------------------------------------------- particles
const quad = () => { const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0]), 3)); g.setIndex([0, 1, 2, 0, 2, 3]); return g; };
/** rain streaks in a box that follows the camera; lit by a base colour + up to 2 lights */
export function rain(n, o = {}) {
  const g = quad(); const s = new Float32Array(n * 4); const r = rng(o.seed || 3); for (let i = 0; i < n * 4; i++) s[i] = r(); g.setAttribute('aS', new THREE.InstancedBufferAttribute(s, 4)); g.instanceCount = n;
  const u = { uTime: { value: 0 }, uBox: { value: new THREE.Vector3(...(o.box || [14, 9, 14])) }, uCen: { value: new THREE.Vector3() }, uVel: { value: new THREE.Vector3(...(o.vel || [-1.2, -11, .5])) }, uLen: { value: o.len || .5 }, uW: { value: o.w || .006 }, uCol: { value: new THREE.Vector3(...(o.col || [.25, .32, .34])) }, uA: { value: o.a === undefined ? 1 : o.a },
    uLP: { value: [new THREE.Vector3(), new THREE.Vector3()] }, uLC: { value: [new THREE.Vector3(), new THREE.Vector3()] }, uLR: { value: new THREE.Vector2(6, 6) } };
  const m = new THREE.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, vertexShader: `
attribute vec4 aS; uniform float uTime,uLen,uW; uniform vec3 uBox,uCen,uVel; uniform vec3 uLP[2],uLC[2]; uniform vec2 uLR; varying vec2 vUv; varying vec3 vC; uniform vec3 uCol;
void main(){ vec3 p0 = aS.xyz*uBox; float sp = 0.75+0.5*aS.w; vec3 p = p0 + uVel*sp*uTime; p = mod(p-(uCen-uBox*0.5), uBox)+(uCen-uBox*0.5);
  vec3 dir = normalize(uVel); vec4 mv = viewMatrix*vec4(p,1.0); vec3 dv = normalize((viewMatrix*vec4(dir,0.0)).xyz); vec2 d2 = normalize(dv.xy+vec2(1e-5)); vec2 n2 = vec2(-d2.y,d2.x);
  float w = uW*(0.6+0.8*aS.w); mv.xy += n2*position.x*w + d2*position.y*uLen*sp*0.5; gl_Position = projectionMatrix*mv; vUv = position.xy;
  vec3 c = uCol; for(int i=0;i<2;i++){ float d = distance(p,uLP[i]); c += uLC[i]/(1.0+d*d/(uLR[i]*uLR[i])); } vC = c*smoothstep(0.15,0.6,-mv.z); }`,
    fragmentShader: `varying vec2 vUv; varying vec3 vC; uniform float uA; void main(){ float a = (1.0-abs(vUv.x))*(1.0-vUv.y*vUv.y); gl_FragColor = vec4(vC*a*uA, 1.0); }` });
  const mesh = new THREE.Mesh(g, m); mesh.frustumCulled = false; mesh.renderOrder = 50; mesh.userData.u = u; return mesh;
}
/** soft sprites: smoke, steam, dust, splashes, glows. spawn(i, r) -> {p:[x,y,z], v:[..], size, life, phase, col:[r,g,b], seed} */
export function sprites(n, spawn, o = {}) {
  const g = quad(); const P = new Float32Array(n * 3), V = new Float32Array(n * 3), C = new Float32Array(n * 3), A = new Float32Array(n * 4); const r = rng(o.seed || 11);
  for (let i = 0; i < n; i++) { const s = spawn(i, r); P.set(s.p, i * 3); V.set(s.v || [0, 0, 0], i * 3); C.set(s.col || [1, 1, 1], i * 3); A.set([s.size || 1, s.phase === undefined ? r() : s.phase, s.life || 3, s.seed === undefined ? r() : s.seed], i * 4); }
  g.setAttribute('aP', new THREE.InstancedBufferAttribute(P, 3)); g.setAttribute('aV', new THREE.InstancedBufferAttribute(V, 3)); g.setAttribute('aC', new THREE.InstancedBufferAttribute(C, 3)); g.setAttribute('aA', new THREE.InstancedBufferAttribute(A, 4)); g.instanceCount = n;
  const u = { uTime: { value: 0 }, uGrow: { value: o.grow === undefined ? 2 : o.grow }, uA: { value: o.a === undefined ? 1 : o.a }, uTurb: { value: o.turb || 0 }, uFade: { value: new THREE.Vector2(...(o.fade || [.15, .5])) }, uFlat: { value: o.flat ? 1 : 0 }, uMode: { value: o.mode || 0 }, uGrav: { value: new THREE.Vector3(...(o.grav || [0, 0, 0])) }, uLoop: { value: o.loop === false ? 0 : 1 }, uNear: { value: o.near || .3 }, uTwinkle: { value: o.twinkle || 0 },
    uLP: { value: new THREE.Vector3() }, uLD: { value: new THREE.Vector3(0, -1, 0) }, uLC: { value: new THREE.Vector3() }, uLCone: { value: new THREE.Vector2(-2, -1.5) } };
  const m = new THREE.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, blending: o.add === false ? THREE.NormalBlending : THREE.AdditiveBlending, vertexShader: `
attribute vec3 aP,aV,aC; attribute vec4 aA; uniform float uTime,uGrow,uTurb,uFlat,uLoop,uNear,uTwinkle; uniform vec2 uFade; uniform vec3 uGrav,uLP,uLD,uLC; uniform vec2 uLCone; varying vec2 vUv; varying vec3 vC; varying float vA,vS;
void main(){ float q = uTime/aA.z + aA.y; float k = uLoop>0.5 ? fract(q) : clamp(q,0.0,1.0); float age = k*aA.z; float cyc = floor(q);
  vec3 p = aP + aV*age + 0.5*uGrav*age*age; float s = aA.w*40.0+cyc*3.1; p += uTurb*k*vec3(sin(age*1.3+s),0.4*sin(age*0.9+s*1.7),cos(age*1.1+s*2.3));
  float size = aA.x*mix(1.0,uGrow,k); vec4 mv;
  if(uFlat>0.5){ vec4 wp = modelMatrix*vec4(p+vec3(position.x,0.0,position.y)*size,1.0); mv = viewMatrix*wp; } else { mv = modelViewMatrix*vec4(p,1.0); mv.xy += position.xy*size; }
  gl_Position = projectionMatrix*mv; vUv = position.xy; vS = aA.w;
  vA = smoothstep(0.0,uFade.x,k)*(1.0-smoothstep(uFade.y,1.0,k))*smoothstep(uNear*0.4,uNear,-mv.z);
  if(uLoop<0.5 && (q<0.0)) vA = 0.0;
  if(uTwinkle>0.0) vA *= 1.0-uTwinkle*(0.5+0.5*sin(uTime*(3.0+7.0*aA.w)+aA.w*50.0));
  vec3 c = aC; vec3 wp2 = (modelMatrix*vec4(p,1.0)).xyz; vec3 L = wp2-uLP; float d = length(L); float sp = smoothstep(uLCone.x,uLCone.y,dot(L/d,uLD)); c += uLC*sp/(1.0+d*d*0.08); vC = c; }`,
    fragmentShader: `varying vec2 vUv; varying vec3 vC; varying float vA,vS; uniform float uA,uMode; ${NOISE}
void main(){ float r = length(vUv); if(r>1.0) discard; float a;
  if(uMode<0.5) a = pow(1.0-r,1.6);                                             // soft blob
  else if(uMode<1.5) a = pow(1.0-r,1.3)*(0.35+0.9*fbm(vUv*1.7+vS*31.0));          // smoke puff
  else if(uMode<2.5) a = smoothstep(0.12,0.0,abs(r-0.8))*0.9;                    // ring (splash)
  else a = smoothstep(1.0,0.2,r);                                                // hard dot (dust)
  gl_FragColor = vec4(vC*a*vA*uA, a*vA*uA); }` });
  const mesh = new THREE.Mesh(g, m); mesh.frustumCulled = false; mesh.renderOrder = o.order || 40; mesh.userData.u = u; return mesh;
}
/** additive volumetric cone (headlight / torch / shaft). Apex at origin, axis -Z (three), length L, end radius R */
export function cone(L, R, col, o = {}) {
  const g = new THREE.ConeGeometry(R, L, 40, 1, true); g.translate(0, -L / 2, 0); g.rotateX(Math.PI / 2); // apex at origin, opening toward -Z
  const u = { uCol: { value: new THREE.Vector3(...col) }, uL: { value: L }, uK: { value: o.k === undefined ? 1 : o.k }, uTime: { value: 0 }, uP: { value: o.p || 2.2 }, uNoise: { value: o.noise === undefined ? .5 : o.noise }, uR0: { value: o.r0 || 0 } };
  const m = new THREE.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, vertexShader: `varying vec3 vP,vN,vV,vW; void main(){ vP = position; vec4 wp = modelMatrix*vec4(position,1.0); vW = wp.xyz; vN = normalize(mat3(modelMatrix)*normal); vV = normalize(cameraPosition-wp.xyz); gl_Position = projectionMatrix*viewMatrix*wp; }`,
    fragmentShader: `uniform vec3 uCol; uniform float uL,uK,uTime,uP,uNoise; varying vec3 vP,vN,vV,vW; ${NOISE}
void main(){ float k = clamp(-vP.z/uL,0.0,1.0); float f = pow(abs(dot(normalize(vN),normalize(vV))),uP); float fall = (1.0-k)*(1.0-k)*smoothstep(0.0,0.06,k)+0.15*(1.0-k); float nz = 1.0-uNoise+uNoise*fbm(vW.xz*1.3+vec2(uTime*0.25,vW.y*1.1-uTime*0.1))*1.6; gl_FragColor = vec4(uCol*f*fall*nz*uK*0.5, 1.0); }` });
  const mesh = new THREE.Mesh(g, m); mesh.renderOrder = 45; mesh.userData.u = u; return mesh;
}
/** camera-facing glow disc (lamp halo / lens flare core) */
let _gt; export function glowTex() { if (_gt) return _gt; const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); const g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.12, 'rgba(255,255,255,.75)'); g.addColorStop(.35, 'rgba(255,255,255,.22)'); g.addColorStop(.7, 'rgba(255,255,255,.05)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); _gt = new THREE.CanvasTexture(c); return _gt; }
export function glow(size, col, k = 1) { const m = new THREE.SpriteMaterial({ map: glowTex(), color: new THREE.Color(col[0] * k, col[1] * k, col[2] * k), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, toneMapped: false }); const s = new THREE.Sprite(m); s.scale.set(size, size, 1); s.renderOrder = 60; return s; }

// ---------------------------------------------------------------- type
export function textGeo(str, o = {}) {
  const g = new TextGeometry(str, { font: fonts[o.font || 'anton'], size: o.size || 1, depth: o.depth === undefined ? .1 : o.depth, curveSegments: o.seg || 5, bevelEnabled: !!o.bevel, bevelThickness: o.bevel || 0, bevelSize: (o.bevel || 0) * .6, bevelSegments: 2 });
  g.computeBoundingBox(); const b = g.boundingBox; const ax = o.align === 'left' ? -b.min.x : o.align === 'right' ? -b.max.x : -(b.min.x + b.max.x) / 2; g.translate(ax, o.base ? -b.min.y : -(b.min.y + b.max.y) / 2, 0); g.computeBoundingBox(); return g;
}
/** emissive 3D lettering (HDR face so it blooms; darker sides give depth) */
export function type3d(str, o = {}) {
  const g = textGeo(str, o); const col = o.col || [1, 1, 1]; const k = o.k === undefined ? 1.6 : o.k; const sk = o.sideK === undefined ? .18 : o.sideK;
  const face = new THREE.MeshBasicMaterial({ color: new THREE.Color(col[0] * k, col[1] * k, col[2] * k), transparent: true, toneMapped: false, fog: false });
  const side = new THREE.MeshBasicMaterial({ color: new THREE.Color(col[0] * k * sk, col[1] * k * sk, col[2] * k * sk), transparent: true, toneMapped: false, fog: false });
  const m = new THREE.Mesh(g, [face, side]); m.userData.type = true; m.userData.str = str; m.userData.base = [col[0] * k, col[1] * k, col[2] * k]; m.userData.sk = sk;
  m.setA = (a, gain = 1) => { face.opacity = a; side.opacity = a; m.visible = a > .004; const b = m.userData.base; face.color.setRGB(b[0] * gain, b[1] * gain, b[2] * gain); side.color.setRGB(b[0] * gain * sk, b[1] * gain * sk, b[2] * gain * sk); };
  return m;
}
/** thin line as a camera-independent box between two points */
export function bar(a, b, w, col, k = 1.5) { const d = new THREE.Vector3().subVectors(b, a); const g = new THREE.BoxGeometry(w, w, d.length()); const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: new THREE.Color(col[0] * k, col[1] * k, col[2] * k), transparent: true, toneMapped: false })); m.position.copy(a).addScaledVector(d, .5); m.lookAt(b); return m; }
export function setLight(sh, i, pos, col, dir, o = {}) {
  sh.uLPos.value[i].copy(pos); sh.uLCol.value[i].set(col[0], col[1], col[2]); if (dir) sh.uLDir.value[i].copy(dir).normalize();
  sh.uLPar.value[i].set(o.cone === undefined ? -2 : Math.cos(o.cone * Math.PI / 180), o.cone === undefined ? -1.5 : Math.cos((o.cone * (o.inner === undefined ? .6 : o.inner)) * Math.PI / 180), o.range || 6, o.wrap === undefined ? .25 : o.wrap);
}

// ---------------------------------------------------------------- fast route: one call builds a projected set
/** o: {glb, cam, plate, plateB?, mov:[node names], near, far, pre(root), fall, live} -> scene with projection materials assigned.
 *  static meshes use plate B (if given) else A; meshes under `mov` roots use plate A in object space; `live_*` nodes are left for live shading. */
export async function projSet(ctx, o) {
  const root = await loadGLB(o.glb); const scene = new THREE.Scene(); scene.add(root); if (o.pre) o.pre(root); root.updateMatrixWorld(true);
  const near = o.near || .05, far = o.far || 600; const pc = camOf(root, o.cam + '_plate'); const { vp, cam: pcam } = plateVP(pc, 9 / 16, near, far);
  const tA = await loadTex(o.plate), tB = o.plateB ? await loadTex(o.plateB) : null, tBl = await blurTex(o.plateB || o.plate);
  const movRoots = (o.mov || []).map(n => root.getObjectByName(n)); const liveRoots = byPrefix(root, 'live_').concat((o.liveNames || []).map(n => root.getObjectByName(n)).filter(Boolean));
  const dB = plateDepth(ctx.renderer, scene, pcam, [...movRoots, ...liveRoots]); const dA = movRoots.length ? plateDepth(ctx.renderer, scene, pcam, liveRoots) : dB;
  const sh = projShared(); const base = { vp, blur: tBl, near, far };
  const mS = projMat(sh, { ...base, plate: tB || tA, depth: dB, live: o.live === undefined ? 1 : o.live, fall: o.fall === undefined ? .6 : o.fall });
  const mG = projMat(sh, { ...base, plate: tB || tA, depth: dB, wetGround: true, live: 1, spec: o.spec === undefined ? 1.6 : o.spec, reflK: o.reflK === undefined ? .8 : o.reflK, ripple: o.ripple === undefined ? .8 : o.ripple, fall: .6 });
  const movSet = new Set(), liveSet = new Set(); movRoots.forEach(r => r.traverse(k => movSet.add(k))); liveRoots.forEach(r => r.traverse(k => liveSet.add(k))); const movMats = [];
  root.traverse(m => { if (!m.isMesh || liveSet.has(m)) return; if (movSet.has(m)) { m.material = projMat(sh, { ...base, plate: tA, obj: m.matrixWorld.clone(), depth: o.movOcc === false ? null : dA, live: o.movLive || 0, fall: o.movFall === undefined ? .1 : o.movFall }); movMats.push(m.material); } else m.material = m.name.startsWith('gnd_') ? mG : mS; });
  return { root, scene, sh, pc, pcam, vp, tA, tB, mS, mG, movRoots, movMats, liveRoots, ca: camOf(root, o.cam + '_a'), cb: camOf(root, o.cam + '_b') };
}
/** dark live material with fresnel rim + one directional key (silhouettes, iron bars) */
export function rimMat(o = {}) {
  const u = { uBase: { value: new THREE.Vector3(...(o.base || [.004, .005, .006])) }, uRim: { value: new THREE.Vector3(...(o.rim || [.2, .5, .55])) }, uKey: { value: new THREE.Vector3(...(o.key || [1, .7, .4])) }, uKeyDir: { value: new THREE.Vector3(...(o.keyDir || [0, 1, 0])).normalize() }, uP: { value: o.p || 3 }, uK: { value: 1 } };
  const m = new THREE.ShaderMaterial({ uniforms: u, side: THREE.DoubleSide, vertexShader: `varying vec3 vN,vV; void main(){ vec4 wp = modelMatrix*vec4(position,1.0); vN = normalize(mat3(modelMatrix)*normal); vV = normalize(cameraPosition-wp.xyz); gl_Position = projectionMatrix*viewMatrix*wp; }`,
    fragmentShader: `uniform vec3 uBase,uRim,uKey,uKeyDir; uniform float uP,uK; varying vec3 vN,vV; void main(){ vec3 N = normalize(vN); float nv = abs(dot(N,normalize(vV))); float f = pow(1.0-nv,uP); float kd = max(dot(N,uKeyDir),0.0); if(dot(N,vV)<0.0) kd = max(dot(-N,uKeyDir),0.0); gl_FragColor = vec4(uBase + uRim*f*uK + uKey*kd*kd*f*uK, 1.0); }` });
  m.userData.u = u; return m;
}
/** soft canvas texture helper */
export function canvasTex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }
