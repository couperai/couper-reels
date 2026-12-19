import React from 'react';
import {AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig, spring, interpolate, Easing, staticFile, delayRender, continueRender} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import * as THREE from 'three';

// "Bold Paper" template: neo-brutalist paper look, sticker headlines, hard shadows, outline marquee.
export type BoldProps = {brand?: string; tag?: string; marquee?: string; scenes: any[]};
export const boldFrames = (p: BoldProps) => p.scenes.reduce((a, s) => a + (s.dur || 75), 0);

const GREEN = '#0FA958', RED = '#E4002B', YEL = '#FFD600', INK = '#111111', PAPER = '#F4F1EA', DARK = '#1E1F24';
const H = "'Bitter', 'Poppins', serif";
const S = "'Poppins', sans-serif";

const usePop = (delay: number, damping = 11) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  return spring({frame: f - delay, fps, config: {damping, stiffness: 190, mass: 0.7}});
};

const Pop: React.FC<{d?: number; rot?: number; from?: 'up' | 'left' | 'right' | 'scale'; style?: React.CSSProperties; children: React.ReactNode}> = ({d = 0, rot = 0, from = 'scale', style, children}) => {
  const p = usePop(d);
  const o = interpolate(p, [0, 0.4], [0, 1], {extrapolateRight: 'clamp'});
  let t = '';
  if (from === 'scale') t = `scale(${interpolate(p, [0, 1], [0.4, 1])})`;
  if (from === 'up') t = `translateY(${interpolate(p, [0, 1], [90, 0])}px)`;
  if (from === 'left') t = `translateX(${interpolate(p, [0, 1], [-260, 0])}px)`;
  if (from === 'right') t = `translateX(${interpolate(p, [0, 1], [260, 0])}px)`;
  return <div style={{opacity: o, transform: `${t} rotate(${rot}deg)`, ...style}}>{children}</div>;
};

/* ---------------- icons ---------------- */
const Ic: React.FC<{n: string; s?: number; c?: string; a?: string}> = ({n, s = 120, c = '#fff', a = YEL}) => {
  const p = {fill: 'none', stroke: c, strokeWidth: 7, strokeLinecap: 'round' as const, strokeLinejoin: 'round' as const};
  const g: Record<string, React.ReactNode> = {
    school: <><path d="M20 55 L60 25 L100 55" {...p} /><path d="M30 50 V100 H90 V50" {...p} /><rect x="50" y="72" width="20" height="28" {...p} /><path d="M60 25 V8 L78 13 L60 18" {...p} fill={a} /><rect x="36" y="60" width="9" height="9" fill={a} /><rect x="75" y="60" width="9" height="9" fill={a} /></>,
    hotel: <><rect x="32" y="15" width="56" height="88" {...p} /><path d="M18 103 H102" {...p} />{[0, 1, 2].map(r => [0, 1, 2].map(k => <rect key={`${r}${k}`} x={42 + k * 14} y={27 + r * 18} width="9" height="9" fill={a} />))}<rect x="52" y="82" width="16" height="21" {...p} /></>,
    food: <><path d="M20 80 Q20 38 60 38 Q100 38 100 80 Z" {...p} /><path d="M12 92 H108" {...p} /><circle cx="60" cy="30" r="7" fill={RED} stroke={c} strokeWidth={4} /><path d="M38 70 Q42 52 58 48" stroke={RED} strokeWidth={7} fill="none" strokeLinecap="round" /></>,
    clinic: <><rect x="18" y="18" width="84" height="84" rx="16" {...p} /><path d="M60 38 V82 M38 60 H82" {...p} stroke={a === YEL || a === '#fff' ? (c === '#fff' ? YEL : RED) : a} strokeWidth={12} /></>,
    user: <><circle cx="60" cy="42" r="17" {...p} /><path d="M27 98 Q27 68 60 68 Q93 68 93 98" {...p} /></>,
    grad: <><path d="M10 48 L60 26 L110 48 L60 70 Z" {...p} /><path d="M30 58 V82 Q60 100 90 82 V58" {...p} /><path d="M104 50 V80" {...p} /><circle cx="104" cy="84" r="5" fill={a} /></>,
    chart: <><path d="M18 100 H104" {...p} /><rect x="26" y="66" width="16" height="30" fill={a} /><rect x="52" y="50" width="16" height="46" fill={a} /><rect x="78" y="34" width="16" height="62" fill={a} /><path d="M24 54 L50 36 L68 44 L98 18 M84 18 H98 V32" {...p} /></>,
    talk: <><path d="M14 22 H74 V62 H38 L22 76 V62 H14 Z" {...p} /><path d="M84 40 H106 V80 H98 V92 L84 80 H52 V70" {...p} /><circle cx="32" cy="42" r="4" fill={a} /><circle cx="46" cy="42" r="4" fill={a} /><circle cx="60" cy="42" r="4" fill={a} /></>,
    bolt: <path d="M66 10 L30 66 H58 L50 110 L90 50 H62 Z" fill={a} stroke={c} strokeWidth={5} strokeLinejoin="round" />,
    bag: <><rect x="14" y="38" width="92" height="62" rx="10" {...p} /><path d="M42 38 V26 H78 V38" {...p} /><path d="M14 62 H106" {...p} /><rect x="52" y="56" width="16" height="14" fill={a} /></>,
    wa: <><path d="M60 14 A46 46 0 1 1 22 86 L14 106 L36 98 A46 46 0 0 0 60 106" {...p} /><path d="M44 44 Q46 72 76 78 L82 68 L70 62 L64 68 Q54 62 52 52 L58 46 L52 34 Z" fill={a} /></>,
    phone: <path d="M34 14 L50 14 L58 38 L46 48 Q56 70 72 76 L82 64 L106 72 L106 88 Q104 104 86 104 Q22 96 16 32 Q16 14 34 14 Z" {...p} />,
  };
  return <svg width={s} height={s} viewBox="0 0 120 120">{g[n] || g.user}</svg>;
};

/* ---------------- background ---------------- */
const Bg: React.FC<{v: string}> = ({v}) => {
  const f = useCurrentFrame();
  if (v === 'red') return <AbsoluteFill style={{background: RED, overflow: 'hidden'}}>
    <div style={{position: 'absolute', left: -900, top: -500, width: 2880, height: 2880, transform: `rotate(${f * 0.35}deg)`,
      background: 'repeating-conic-gradient(from 0deg at 50% 50%, rgba(0,0,0,0.10) 0deg 9deg, transparent 9deg 22deg)'}} />
    <div style={{position: 'absolute', inset: 0, backgroundImage: 'linear-gradient(rgba(255,255,255,0.06) 2px, transparent 2px), linear-gradient(90deg, rgba(255,255,255,0.06) 2px, transparent 2px)', backgroundSize: '56px 56px'}} />
    <div style={{position: 'absolute', right: -60, top: 260, width: 90, height: 700, background: YEL, transform: 'rotate(-28deg)', boxShadow: '-26px 0 0 #111'}} />
  </AbsoluteFill>;
  const dark = v === 'dark';
  return <AbsoluteFill style={{background: dark ? DARK : PAPER, overflow: 'hidden'}}>
    <div style={{position: 'absolute', inset: 0, backgroundImage: `linear-gradient(${dark ? 'rgba(255,255,255,0.05)' : 'rgba(0,0,0,0.045)'} 2px, transparent 2px), linear-gradient(90deg, ${dark ? 'rgba(255,255,255,0.05)' : 'rgba(0,0,0,0.045)'} 2px, transparent 2px)`, backgroundSize: '56px 56px'}} />
    {!dark && <div style={{position: 'absolute', right: -300, top: -200, width: 800, height: 1100, background: 'rgba(228,0,43,0.07)', transform: 'rotate(32deg)'}} />}
    {!dark && <div style={{position: 'absolute', left: -380, bottom: -200, width: 800, height: 900, background: 'rgba(228,0,43,0.07)', transform: 'rotate(38deg)'}} />}
    <div style={{position: 'absolute', right: 0, top: 120, width: 520, height: 520, backgroundImage: `radial-gradient(${dark ? 'rgba(255,255,255,0.16)' : 'rgba(0,0,0,0.13)'} 5px, transparent 6px)`, backgroundSize: '26px 26px', WebkitMaskImage: 'radial-gradient(circle at 100% 0%, #000 10%, transparent 70%)'}} />
    <div style={{position: 'absolute', left: 0, bottom: 260, width: 560, height: 560, backgroundImage: `radial-gradient(${dark ? 'rgba(255,255,255,0.14)' : 'rgba(0,0,0,0.12)'} 5px, transparent 6px)`, backgroundSize: '26px 26px', WebkitMaskImage: 'radial-gradient(circle at 0% 100%, #000 10%, transparent 70%)'}} />
  </AbsoluteFill>;
};

const Marquee: React.FC<{text: string; v: string}> = ({text, v}) => {
  const f = useCurrentFrame();
  const col = v === 'paper' ? 'rgba(0,0,0,0.13)' : 'rgba(255,255,255,0.18)';
  const row = (y: number, dir: number, fill: boolean) => <div style={{position: 'absolute', top: y, left: 0, whiteSpace: 'nowrap', fontFamily: H, fontWeight: 900, fontSize: 170, letterSpacing: 4,
    color: fill ? col : 'transparent', WebkitTextStroke: fill ? undefined : `3px ${col}`, transform: `translateX(${(dir > 0 ? -1400 : 0) + dir * f * 3.2}px)`}}>{(text + '  ').repeat(6)}</div>;
  return <>{row(1560, 1, false)}{row(1745, -1, true)}</>;
};

const Header: React.FC<{brand: string; tag: string; v: string}> = ({brand, tag, v}) => {
  const light = v !== 'paper';
  return <div style={{position: 'absolute', top: 110, left: 60, right: 60}}>
    <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center'}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 18}}>
        <div style={{width: 26, height: 26, background: v === 'red' ? YEL : RED, transform: 'rotate(45deg)'}} />
        <div style={{fontFamily: H, fontWeight: 800, fontSize: 36, letterSpacing: 7, color: light ? '#fff' : INK}}>{brand}</div>
      </div>
      <div style={{fontFamily: S, fontWeight: 600, fontSize: 25, letterSpacing: 3, color: light ? 'rgba(255,255,255,0.75)' : '#666'}}>{tag}</div>
    </div>
    <div style={{height: 3, background: light ? 'rgba(255,255,255,0.3)' : 'rgba(0,0,0,0.18)', marginTop: 26}} />
  </div>;
};

/* ---------------- text line styles ---------------- */
const Line: React.FC<{l: any; v: string; size?: number; d: number; align?: string}> = ({l, v, size = 120, d, align = 'left'}) => {
  const light = v !== 'paper';
  const k = l.k || 'plain'; const sz = l.size || size;
  const base: React.CSSProperties = {fontFamily: H, fontWeight: 800, fontSize: sz, lineHeight: 1.12, display: 'inline-block'};
  let el: React.ReactNode;
  if (k === 'plain') el = <span style={{...base, color: light ? '#fff' : INK, textShadow: v === 'red' ? '6px 6px 0 #111' : undefined}}>{l.t}</span>;
  else if (k === 'red') el = <span style={{...base, color: v === 'red' ? YEL : v === 'dark' ? '#FF3355' : RED, textShadow: v === 'red' ? '6px 6px 0 #111' : undefined}}>{l.t}</span>;
  else if (k === 'green') el = <span style={{...base, color: v === 'paper' ? GREEN : '#3DDC84', textShadow: v === 'red' ? '6px 6px 0 #111' : undefined}}>{l.t}</span>;
  else if (k === 'yellow') el = <span style={{...base, color: INK, background: YEL, padding: '4px 28px', border: `6px solid ${INK}`, boxShadow: `12px 12px 0 ${RED}`, transform: 'rotate(-2deg)'}}>{l.t}</span>;
  else if (k === 'hl') el = <span style={{...base, color: RED, backgroundImage: `linear-gradient(transparent 55%, ${YEL} 55%, ${YEL} 92%, transparent 92%)`, padding: '0 14px'}}>{l.t}</span>;
  else if (k === 'sticker') el = <span style={{...base, color: INK, background: '#fff', padding: '2px 26px', border: `6px solid ${INK}`, boxShadow: `10px 10px 0 ${INK}`, transform: 'rotate(-3deg)'}}>{l.t}</span>;
  else if (k === 'chip') el = <span style={{...base, fontFamily: S, fontSize: sz * 0.55, color: '#fff', background: INK, padding: '6px 26px', borderRadius: 14, boxShadow: `6px 6px 0 ${YEL}`, transform: 'rotate(-2deg)'}}>{l.t}</span>;
  return <Pop d={d} from={l.from || (k === 'plain' || k === 'red' || k === 'green' ? 'up' : 'scale')} style={{textAlign: align as any, margin: '10px 0'}}>{el}</Pop>;
};
const Lines: React.FC<{lines: any[]; v: string; size?: number; d?: number; gap?: number; align?: string}> = ({lines, v, size, d = 2, gap = 6, align}) =>
  <div style={{display: 'flex', flexDirection: 'column', alignItems: align === 'center' ? 'center' : 'flex-start'}}>{lines.map((l, i) => <Line key={i} l={l} v={v} size={size} d={d + i * gap} align={align} />)}</div>;

const Circle: React.FC<{n: string; bg: string; d: number; s?: number; label?: string; v: string}> = ({n, bg, d, s = 220, label, v}) =>
  <Pop d={d} style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 18}}>
    <div style={{width: s, height: s, borderRadius: '50%', background: bg, border: `7px solid ${INK}`, boxShadow: `0 14px 28px rgba(0,0,0,0.18)`, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
      <Ic n={n} s={s * 0.55} c={bg === '#fff' ? INK : '#fff'} a={bg === YEL ? RED : bg === '#fff' ? RED : YEL} /></div>
    {label && <div style={{fontFamily: S, fontWeight: 700, fontSize: 38, color: v === 'paper' ? INK : '#fff', textAlign: 'center', maxWidth: s + 60, lineHeight: 1.15}}>{label}</div>}
  </Pop>;

/* ---------------- 3D model (Sculta GLB) ---------------- */
const Model3D: React.FC<{src: string}> = ({src}) => {
  const f = useCurrentFrame();
  const [scene, setScene] = React.useState<THREE.Group | null>(null);
  const [h] = React.useState(() => delayRender('glb'));
  React.useEffect(() => { new GLTFLoader().load(staticFile(src), (g) => { setScene(g.scene); continueRender(h); }, undefined, () => continueRender(h)); }, [src, h]);
  const intro = spring({frame: f, fps: 30, config: {damping: 12}});
  return <ThreeCanvas width={1080} height={1100} camera={{position: [0, 0.6, 3.2], fov: 40}}>
    <ambientLight intensity={0.9} />
    <directionalLight position={[2, 3, 4]} intensity={2.2} />
    <directionalLight position={[-3, 1, -2]} intensity={0.8} color={'#FFD600'} />
    {scene && <group rotation={[0.1, interpolate(f, [0, 150], [-0.7, 0.7]), 0]} scale={interpolate(intro, [0, 1], [0.3, 0.95])} position={[-0.15, Math.sin(f / 18) * 0.05, 0]}>
      <primitive object={scene} />
    </group>}
  </ThreeCanvas>;
};


/* ---------------- Isometric shop (Sculta GLBs) ---------------- */
const useGLB = (src: string) => {
  const [g, setG] = React.useState<THREE.Group | null>(null);
  const [h] = React.useState(() => delayRender('glb ' + src));
  React.useEffect(() => { new GLTFLoader().load(staticFile(src), (x) => { setG(x.scene); continueRender(h); }, undefined, () => continueRender(h)); }, [src, h]);
  return g;
};
const CamRig: React.FC<{zoom: number; tx: number; ty: number}> = ({zoom, tx, ty}) => {
  const {camera} = useThree();
  camera.position.set(6 + tx, 5.2 + ty, 6 + tx);
  (camera as any).zoom = zoom; camera.lookAt(tx, 0.9 + ty, tx); camera.updateProjectionMatrix();
  return null;
};
const IsoShop: React.FC<{s: any}> = ({s}) => {
  const f = useCurrentFrame();
  const shop = useGLB('models/shop.glb'), shutter = useGLB('models/shutter.glb'), person = useGLB('models/person.glb');
  const people = React.useMemo(() => person ? Array.from({length: 6}, () => person.clone(true)) : [], [person]);
  const z = s.zoom || [95, 120];
  const zoom = interpolate(f, [0, (s.dur || 90)], z, {extrapolateRight: 'clamp', easing: Easing.inOut(Easing.quad)});
  const open = s.shutter === 'open' ? interpolate(f, [4, 30], [0, 2.6], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)}) : s.shutter === 'up' ? 2.6 : s.shutter === 'close' ? interpolate(f, [4, 30], [2.6, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 0;
  const n = s.people || 0; const night = !!s.night;
  const spots: [number, number][] = [[-0.9, 1.0], [-0.2, 1.3], [0.6, 1.1], [1.2, 1.5], [-1.3, 1.6], [0.1, 1.8]];
  return <ThreeCanvas orthographic width={1080} height={1020} camera={{position: [6, 5.2, 6], zoom: z[0], near: 0.1, far: 100}} style={{background: 'transparent'}}>
    <CamRig zoom={zoom} tx={s.tx || 0} ty={0} />
    <ambientLight intensity={night ? 0.35 : 1.0} />
    <directionalLight position={[4, 8, 5]} intensity={night ? 0.6 : 2.0} />
    <directionalLight position={[-4, 3, 2]} intensity={0.6} color={night ? '#6688ff' : '#FFD600'} />
    {night && <pointLight position={[0.2, 2.2, 0.5]} intensity={6} distance={5} color={'#FFE08A'} />}
    {shop && <primitive object={shop} />}
    {shutter && s.shutter !== 'up' && open < 2.55 && <group position={[0, open, 0]}><primitive object={shutter} /></group>}
    {people.slice(0, n).map((p, i) => { const sp = spring({frame: f - 8 - i * 5, fps: 30, config: {damping: 10}}); const walk = s.walkOut ? interpolate(f, [20 + i * 4, 50 + i * 4], [0, 3], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 0;
      return <group key={i} position={[spots[i][0] + walk, (1 - sp) * 1.2 + Math.abs(Math.sin((f + i * 7) / 4)) * 0.04, spots[i][1] + walk]} scale={sp}><primitive object={p} /></group>; })}
  </ThreeCanvas>;
};

/* ---------------- scenes ---------------- */
const Body: React.FC<{s: any}> = ({s}) => {
  const f = useCurrentFrame(); const v = s.bg || 'paper';
  const T = 270; // content top
  if (s.type === 'hook') return <div style={{position: 'absolute', top: T, left: 60, right: 60}}>
    <Lines lines={s.lines} v={v} />
    {s.icons && <div style={{display: 'flex', justifyContent: 'space-between', marginTop: 70}}>{s.icons.map((n: string, i: number) => <Circle key={i} n={n} v={v} bg={['#fff', RED, INK, YEL, '#fff'][i % 5]} s={170} d={12 + i * 4} label={s.labels?.[i]} />)}</div>}
  </div>;

  if (s.type === 'door') {
    const open = interpolate(f, [16, 40], [0, -84], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
    const glow = interpolate(f, [18, 40], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
    return <>
      <div style={{position: 'absolute', top: T, left: 60, right: 60}}><Lines lines={s.lines} v={v} align="center" size={130} /></div>
      <div style={{position: 'absolute', left: 290, top: 880, width: 500, height: 640, perspective: 1600}}>
        <div style={{position: 'absolute', left: -170, right: -170, top: 640, height: 260, background: `linear-gradient(${YEL}, transparent)`, clipPath: 'polygon(30% 0, 70% 0, 100% 100%, 0 100%)', opacity: glow * 0.85}} />
        <div style={{position: 'absolute', inset: 0, background: YEL, border: `14px solid ${INK}`, display: 'flex', alignItems: 'center', justifyContent: 'center', flexDirection: 'column'}}>
          <div style={{opacity: glow, transform: `scale(${0.6 + glow * 0.4})`, textAlign: 'center'}}>
            {s.inside ? <div style={{fontFamily: H, fontWeight: 900, fontSize: s.inside.length > 7 ? 78 : 120, color: RED, lineHeight: 1.1, paddingLeft: 40, paddingRight: 20}}>{s.inside}</div> : <Ic n={s.icon || 'chart'} s={220} c={INK} a={RED} />}
            {s.insideSub && <div style={{fontFamily: S, fontWeight: 800, fontSize: 44, color: INK}}>{s.insideSub}</div>}
          </div>
        </div>
        <div style={{position: 'absolute', inset: 0, background: '#151515', border: '8px solid #fff', transformOrigin: 'left center', transform: `rotateY(${open}deg)`}}>
          <div style={{position: 'absolute', left: 50, right: 50, top: 50, height: 230, border: '6px solid #444'}} />
          <div style={{position: 'absolute', left: 50, right: 50, top: 330, height: 230, border: '6px solid #444'}} />
          <div style={{position: 'absolute', right: 40, top: 300, width: 30, height: 30, borderRadius: 15, background: YEL}} />
        </div>
      </div>
    </>;
  }

  if (s.type === 'circles') {
    const line = interpolate(f, [10, 34], [0, 100], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
    return <div style={{position: 'absolute', top: T, left: 60, right: 60}}>
      <Lines lines={s.lines} v={v} />
      <div style={{position: 'relative', marginTop: 90, display: 'flex', justifyContent: 'space-between'}}>
        <div style={{position: 'absolute', left: 120, top: 125, width: `${line * 0.72}%`, borderTop: `7px dotted ${v === 'paper' ? INK : '#fff'}`}} />
        {s.items.map((it: any, i: number) => <Circle key={i} v={v} n={it.icon} label={it.t} bg={i === 1 ? RED : i === 2 ? INK : '#fff'} s={250} d={10 + i * 8} />)}
      </div>
      {s.foot && <div style={{marginTop: 80}}><Lines lines={s.foot} v={v} d={36} size={84} /></div>}
    </div>;
  }

  if (s.type === 'cards') {
    const cols = [[RED, '#fff'], [INK, '#fff'], [YEL, INK], ['#fff', INK]];
    return <div style={{position: 'absolute', top: T, left: 60, right: 60}}>
      <Lines lines={s.lines} v={v} size={100} />
      <div style={{display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 34, marginTop: 50}}>
        {s.items.map((it: any, i: number) => <Pop key={i} d={10 + i * 5} rot={[-2, 1.5, 2, -1.5][i]}>
          <div style={{height: 400, background: cols[i][0], border: `7px solid ${INK}`, borderRadius: 26, boxShadow: `14px 14px 0 ${i === 1 ? RED : INK}`, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 22}}>
            <Ic n={it.icon} s={180} c={cols[i][1]} a={cols[i][0] === YEL ? RED : YEL} />
            <div style={{fontFamily: H, fontWeight: 800, fontSize: 60, color: cols[i][1]}}>{it.t}</div>
          </div></Pop>)}
      </div>
    </div>;
  }

  if (s.type === 'stairs') {
    const n = s.steps.length; const W = 960 / (n + 1), Hs = 190; const x0 = 60, y0 = 1500;
    const pts: number[][] = [[0, y0]]; for (let i = 0; i <= n; i++) { pts.push([x0 + i * W, y0 - i * Hs]); pts.push([x0 + (i + 1) * W, y0 - i * Hs]); }
    const draw = interpolate(f, [2, 22], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
    const pos = interpolate(f, [20, 20 + n * 18], [0, n], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.quad)});
    const si = Math.min(Math.floor(pos), n), fr = pos - si;
    const px = x0 + si * W + W * 0.45 + fr * W, py = y0 - si * Hs - (fr > 0.5 ? Hs : 0) - 70 - Math.sin(fr * Math.PI) * 60;
    return <>
      <div style={{position: 'absolute', top: T, left: 60, right: 60}}><Lines lines={s.lines} v={v} size={110} /></div>
      <svg style={{position: 'absolute', left: 0, top: 0}} width={1080} height={1920}>
        <polygon points={`${pts.map(p => p.join(',')).join(' ')} 1080,${y0 - n * Hs} 1080,1920 0,1920`} fill="#26272D" />
        <polyline points={pts.map(p => p.join(',')).join(' ')} fill="none" stroke="#fff" strokeWidth={8} strokeDasharray={4000} strokeDashoffset={4000 * (1 - draw)} />
        {s.steps.map((_: any, i: number) => <line key={i} x1={x0 + (i + 1) * W} y1={y0 - (i + 1) * Hs} x2={x0 + (i + 2) * W} y2={y0 - (i + 1) * Hs} stroke={pos >= i + 1 ? RED : 'transparent'} strokeWidth={14} />)}
      </svg>
      {s.steps.map((t: string, i: number) => <div key={i} style={{position: 'absolute', left: x0 + (i + 1) * W + 10, top: y0 - (i + 1) * Hs + 24, width: W - 10, opacity: pos >= i + 0.6 ? 1 : 0.25, fontFamily: S, fontWeight: 800, fontSize: 40, color: pos >= i + 0.6 ? YEL : '#888', lineHeight: 1.1}}>{t}</div>)}
      <div style={{position: 'absolute', left: px - 60, top: py - 60, width: 120, height: 120, borderRadius: 60, background: RED, border: '7px solid #fff', boxShadow: `0 0 40px ${RED}`, display: 'flex', alignItems: 'center', justifyContent: 'center'}}><Ic n="user" s={80} /></div>
    </>;
  }

  if (s.type === 'reveal') {
    const shim = interpolate(f, [8, 30], [-300, 1000], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
    const rv = usePop(30, 9);
    return <div style={{position: 'absolute', top: T, left: 60, right: 60}}>
      <div style={{display: 'flex', gap: 18, flexWrap: 'wrap'}}>{s.chips.map((c: string, i: number) => <Pop key={i} d={2 + i * 4}><div style={{fontFamily: S, fontWeight: 700, fontSize: 38, padding: '10px 28px', borderRadius: 40, border: `5px solid ${INK}`, background: [INK, RED, YEL][i % 3], color: i % 3 === 2 ? INK : '#fff'}}>{c}</div></Pop>)}</div>
      <div style={{marginTop: 40}}><Lines lines={s.lines} v={v} size={96} d={8} /></div>
      <Pop d={14} from="up" style={{marginTop: 40}}>
        <div style={{border: `7px solid ${INK}`, borderRadius: 30, background: '#fff', boxShadow: `16px 16px 0 ${RED}`, overflow: 'hidden'}}>
          <div style={{background: INK, padding: '22px 34px', display: 'flex', alignItems: 'center', gap: 20, fontFamily: S, fontWeight: 800, fontSize: 52, color: '#fff'}}>📅 {s.top}</div>
          <div style={{position: 'relative', height: 300, padding: '30px 34px'}}>
            {f < 34 && [0, 1].map(k => <div key={k} style={{height: 100, margin: '16px 0', border: `5px dashed ${RED}`, borderRadius: 20, background: '#FDEFF2', position: 'relative', overflow: 'hidden'}}>
              <div style={{position: 'absolute', left: shim, top: 0, width: 140, height: '100%', background: 'linear-gradient(90deg, transparent, rgba(228,0,43,0.25), transparent)', transform: 'skewX(-20deg)'}} /></div>)}
            {f >= 30 && <div style={{transform: `scale(${interpolate(rv, [0, 1], [0.5, 1])})`, opacity: rv, transformOrigin: 'left center'}}>
              <div style={{fontFamily: H, fontWeight: 900, fontSize: 170, color: s.tone === 'loss' ? RED : GREEN, lineHeight: 1.05}}>{s.big}</div>
              <div style={{fontFamily: S, fontWeight: 800, fontSize: 56, color: INK}}>{s.sub}</div></div>}
          </div>
          <div style={{height: 60, backgroundImage: `repeating-linear-gradient(-45deg, ${YEL} 0 28px, #FFF3A6 28px 56px)`, backgroundPosition: `${f * 3}px 0`, borderTop: `6px solid ${INK}`}} />
        </div>
      </Pop>
      {s.note && <Pop d={40} from="up" style={{marginTop: 46}}><div style={{display: 'flex', alignItems: 'center', gap: 26, background: '#fff', border: `5px solid ${INK}`, borderRadius: 26, padding: '22px 30px'}}>
        <div style={{minWidth: 76, height: 76, borderRadius: 38, background: RED, color: '#fff', fontFamily: H, fontWeight: 900, fontSize: 56, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>!</div>
        <div style={{fontFamily: S, fontWeight: 700, fontSize: 40, color: INK, lineHeight: 1.25}}>{s.note}</div></div></Pop>}
    </div>;
  }

  if (s.type === 'cta') {
    const kw = s.kw || 'JOB'; const typed = Math.max(0, Math.min(kw.length, Math.floor((f - 12) / 5)));
    const bob = Math.sin(f / 5) * 16;
    return <div style={{position: 'absolute', top: T, left: 60, right: 60}}>
      <Lines lines={s.lines} v={v} size={120} />
      <Pop d={8} from="up" style={{marginTop: 40}}>
        <div style={{border: `7px solid ${INK}`, borderRadius: 28, background: '#fff', boxShadow: `14px 14px 0 ${INK}`, overflow: 'hidden'}}>
          <div style={{background: RED, padding: '18px 30px', display: 'flex', alignItems: 'center', gap: 20}}>
            <div style={{width: 50, height: 50, background: '#fff', borderRadius: 10, display: 'flex', alignItems: 'center', justifyContent: 'center', color: RED, fontWeight: 900, fontSize: 40}}>✓</div>
            <div style={{height: 22, width: 360, background: '#fff', borderRadius: 11}} /><div style={{height: 22, width: 120, background: 'rgba(255,255,255,0.5)', borderRadius: 11}} /></div>
          <div style={{padding: '34px 34px', display: 'flex', alignItems: 'center', gap: 24}}>
            <div style={{fontFamily: S, fontWeight: 600, fontSize: 40, color: '#888'}}>Comment:</div>
            <div style={{flex: 1, border: `5px solid ${RED}`, background: '#FFF8DA', borderRadius: 18, padding: '10px 26px', fontFamily: H, fontWeight: 900, fontSize: 96, color: RED, minHeight: 120}}>
              {kw.slice(0, typed)}{(s.kw2 && typed >= kw.length) ? <span style={{color: INK, fontSize: 56}}> {s.kw2}</span> : null}<span style={{opacity: f % 20 < 10 ? 1 : 0, color: INK}}>|</span></div>
          </div>
        </div>
      </Pop>
      <div style={{display: 'flex', alignItems: 'center', gap: 40, marginTop: 50}}>
        <div style={{flex: 1, display: 'flex', flexDirection: 'column', gap: 22}}>
          {(s.contacts || []).map((c: any, i: number) => <Pop key={i} d={26 + i * 6} from="left"><div style={{display: 'flex', alignItems: 'center', gap: 20, background: i ? INK : '#25D366', color: '#fff', border: `5px solid ${INK}`, borderRadius: 22, padding: '14px 24px', boxShadow: `8px 8px 0 ${i ? RED : INK}`}}>
            <Ic n={c.icon} s={70} c="#fff" a={i ? YEL : '#fff'} /><div><div style={{fontFamily: S, fontWeight: 600, fontSize: 30, opacity: 0.85}}>{c.l}</div><div style={{fontFamily: S, fontWeight: 800, fontSize: 46}}>{c.n}</div></div></div></Pop>)}
        </div>
        <Pop d={18}><div style={{transform: `translateY(${bob}px)`}}><svg width="200" height="260" viewBox="0 0 200 260"><path d="M60 10 H140 V140 H190 L100 250 L10 140 H60 Z" fill="#111" transform="translate(12,12)" /><path d="M60 10 H140 V140 H190 L100 250 L10 140 H60 Z" fill={RED} stroke="#111" strokeWidth={8} strokeLinejoin="round" /></svg></div></Pop>
      </div>
    </div>;
  }
  if (s.type === 'iso') return <>
    <div style={{position: 'absolute', top: T, left: 60, right: 60, zIndex: 2}}><Lines lines={s.lines} v={v} size={100} /></div>
    <div style={{position: 'absolute', top: 560, left: 0}}><IsoShop s={s} /></div>
    {s.chip && <Pop d={26} rot={-3} style={{position: 'absolute', top: 1380, left: 0, right: 0, textAlign: 'center', zIndex: 3}}><span style={{display: 'inline-block', background: s.chipTone === 'gain' ? '#0FA958' : s.chipTone === 'loss' ? RED : YEL, color: s.chipTone ? '#fff' : INK, border: `6px solid ${INK}`, padding: '12px 30px', fontFamily: S, fontWeight: 800, fontSize: 48, boxShadow: `10px 10px 0 ${INK}`}}>{s.chip}</span></Pop>}
    {s.msgs && <div style={{position: 'absolute', right: 50, top: 800, width: 520, zIndex: 3, display: 'flex', flexDirection: 'column', gap: 16}}>
      {s.msgs.map((m: any, i: number) => <Pop key={i} d={18 + i * 12} from={m.from === 'b' ? 'right' : 'left'} style={{alignSelf: m.from === 'b' ? 'flex-end' : 'flex-start'}}>
        <div style={{background: m.from === 'b' ? '#DCF8C6' : '#fff', border: `4px solid ${INK}`, borderRadius: 22, padding: '14px 22px', fontFamily: S, fontWeight: 700, fontSize: 38, color: INK, boxShadow: `6px 6px 0 ${m.from === 'b' ? '#0FA958' : INK}`}}>{m.t}</div></Pop>)}
    </div>}
  </>;

  if (s.type === 'model3d') return <>
    <div style={{position: 'absolute', top: T, left: 60, right: 60, zIndex: 2}}><Lines lines={s.lines} v={v} size={100} /></div>
    <div style={{position: 'absolute', top: 560, left: 0}}><Model3D src={s.model} /></div>
    {s.badge && <Pop d={30} rot={-3} style={{position: 'absolute', bottom: 470, left: 0, right: 0, textAlign: 'center'}}><span style={{display: 'inline-block', background: '#0FA958', color: '#fff', border: `6px solid ${INK}`, padding: '12px 30px', fontFamily: S, fontWeight: 800, fontSize: 48, boxShadow: `10px 10px 0 ${INK}`}}>{s.badge}</span></Pop>}
  </>;

  if (s.type === 'call') {
    const ring = (f % 30) / 30;
    return <div style={{position: 'absolute', top: T, left: 60, right: 60}}>
      <Lines lines={s.lines} v={v} size={104} />
      <Pop d={8} from="up" style={{margin: '50px auto 0', width: 620}}>
        <div style={{position: 'relative', background: '#16171B', border: `8px solid ${INK}`, borderRadius: 60, height: 760, boxShadow: `18px 18px 0 ${RED}`, display: 'flex', flexDirection: 'column', alignItems: 'center', paddingTop: 90}}>
          <div style={{fontFamily: S, fontSize: 36, color: '#aaa'}}>Incoming call</div>
          <div style={{fontFamily: H, fontWeight: 800, fontSize: 70, color: '#fff', marginTop: 10}}>{s.name}</div>
          <div style={{position: 'relative', width: 220, height: 220, marginTop: 70, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
            {[0, 0.5].map(o => { const r = (ring + o) % 1; return <div key={o} style={{position: 'absolute', width: 220 * (0.6 + r), height: 220 * (0.6 + r), borderRadius: '50%', border: `6px solid ${YEL}`, opacity: 1 - r}} />; })}
            <div style={{width: 150, height: 150, borderRadius: 75, background: '#25D366', display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `rotate(${Math.sin(f / 2) * 12}deg)`}}><Ic n="phone" s={90} /></div>
          </div>
          <Pop d={22} rot={-3} style={{marginTop: 80}}><div style={{background: RED, color: '#fff', fontFamily: S, fontWeight: 800, fontSize: 40, padding: '14px 30px', border: `5px solid ${INK}`, borderRadius: 18, boxShadow: `8px 8px 0 ${YEL}`}}>{s.status}</div></Pop>
        </div>
      </Pop>
    </div>;
  }

  if (s.type === 'phone') return <div style={{position: 'absolute', top: T, left: 60, right: 60}}>
    <Lines lines={s.lines} v={v} size={100} />
    <Pop d={6} from="up" style={{marginTop: 46}}>
      <div style={{border: `8px solid ${INK}`, borderRadius: 40, background: '#EFE7DC', boxShadow: `18px 18px 0 ${INK}`, overflow: 'hidden'}}>
        <div style={{background: '#075E54', padding: '24px 34px', display: 'flex', alignItems: 'center', gap: 22}}>
          <div style={{width: 76, height: 76, borderRadius: 38, background: YEL, border: `4px solid ${INK}`, display: 'flex', alignItems: 'center', justifyContent: 'center'}}><Ic n="user" s={56} c={INK} /></div>
          <div><div style={{fontFamily: S, fontWeight: 800, fontSize: 44, color: '#fff'}}>{s.title}</div><div style={{fontFamily: S, fontSize: 28, color: '#cfe'}}>{s.time || 'online'}</div></div></div>
        <div style={{padding: '30px 28px', minHeight: 640, display: 'flex', flexDirection: 'column', gap: 22}}>
          {s.msgs.map((m: any, i: number) => <Pop key={i} d={14 + i * 12} from={m.from === 'b' ? 'right' : 'left'} style={{alignSelf: m.from === 'b' ? 'flex-end' : 'flex-start', maxWidth: '82%'}}>
            <div style={{background: m.from === 'b' ? '#DCF8C6' : '#fff', border: `4px solid ${INK}`, borderRadius: 24, padding: '18px 26px', fontFamily: S, fontWeight: 600, fontSize: 42, color: INK, boxShadow: `6px 6px 0 ${m.from === 'b' ? RED : INK}`}}>{m.t}</div></Pop>)}
        </div>
      </div>
    </Pop>
  </div>;

  if (s.type === 'stat') {
    const n = Math.round(interpolate(f, [8, 34], [0, s.num], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)}));
    return <div style={{position: 'absolute', top: T, left: 60, right: 60}}>
      <Lines lines={s.lines} v={v} size={104} />
      <Pop d={6} style={{marginTop: 80, textAlign: 'center'}}>
        <div style={{display: 'inline-block', background: '#fff', border: `8px solid ${INK}`, borderRadius: 36, padding: '40px 60px', boxShadow: `18px 18px 0 ${s.tone === 'gain' ? GREEN : RED}`, transform: 'rotate(-2deg)'}}>
          <div style={{fontFamily: H, fontWeight: 900, fontSize: 230, color: s.tone === 'gain' ? GREEN : RED, lineHeight: 1}}>{s.prefix || ''}{n.toLocaleString('en-IN')}<span style={{fontSize: (s.suffix || '').length > 3 ? 90 : 230}}>{s.suffix || ''}</span></div>
          <div style={{fontFamily: S, fontWeight: 800, fontSize: 54, color: INK, marginTop: 10}}>{s.label}</div>
        </div>
      </Pop>
      {s.sub && <Pop d={30} rot={2} style={{marginTop: 70, textAlign: 'center'}}><span style={{display: 'inline-block', background: YEL, border: `6px solid ${INK}`, padding: '12px 30px', fontFamily: S, fontWeight: 800, fontSize: 46, color: INK, boxShadow: `10px 10px 0 ${INK}`}}>{s.sub}</span></Pop>}
    </div>;
  }

  if (s.type === 'compare') {
    const card = (side: any, good: boolean, d: number) => <Pop d={d} from={good ? 'right' : 'left'} rot={good ? 2 : -2} style={{flex: 1}}>
      <div style={{background: good ? INK : '#fff', border: `7px solid ${INK}`, borderRadius: 30, padding: '34px 28px', minHeight: 640, boxShadow: `14px 14px 0 ${good ? YEL : RED}`}}>
        <div style={{fontFamily: H, fontWeight: 900, fontSize: 64, color: good ? YEL : RED, marginBottom: 30}}>{side.t}</div>
        {side.items.map((t: string, i: number) => <Pop key={i} d={d + 8 + i * 6} from="up"><div style={{display: 'flex', gap: 16, alignItems: 'flex-start', margin: '0 0 30px', fontFamily: S, fontWeight: 700, fontSize: 42, color: good ? '#fff' : INK, lineHeight: 1.2}}>
          <span style={{minWidth: 54, height: 54, borderRadius: 27, background: good ? '#25D366' : RED, color: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 34, fontWeight: 900}}>{good ? '✓' : '✗'}</span>{t}</div></Pop>)}
      </div></Pop>;
    return <div style={{position: 'absolute', top: T, left: 60, right: 60}}>
      <Lines lines={s.lines} v={v} size={104} />
      <div style={{display: 'flex', gap: 34, marginTop: 50}}>{card(s.left, !!s.neutral, 6)}{card(s.right, true, 14)}</div>
    </div>;
  }
  return null;
};

const Scene: React.FC<{s: any; brand: string; tag: string; marquee: string}> = ({s, brand, tag, marquee}) => {
  const v = s.bg || 'paper'; const f = useCurrentFrame();
  const punch = interpolate(f, [0, 6], [1.06, 1], {extrapolateRight: 'clamp', easing: Easing.out(Easing.quad)});
  return <AbsoluteFill style={{transform: `scale(${punch})`}}>
    <Bg v={v} />
    <Marquee text={s.marquee || marquee} v={v} />
    <Header brand={brand} tag={tag} v={v} />
    <Body s={s} />
  </AbsoluteFill>;
};

export const HireBold: React.FC<BoldProps> = (p) => {
  const f = useCurrentFrame(); const total = boldFrames(p);
  let t = 0;
  return <AbsoluteFill style={{background: PAPER}}>
    {p.scenes.map((s, i) => { const from = t; t += s.dur || 75; return <Sequence key={i} from={from} durationInFrames={s.dur || 75}><Scene s={s} brand={p.brand || 'COUPER AI'} tag={p.tag || 'SALES PARTNER HIRING'} marquee={p.marquee || 'SALES · PARTNER · ₹30K · JOB ·'} /></Sequence>; })}
    <div style={{position: 'absolute', top: 0, left: 0, height: 14, width: `${(f / total) * 100}%`, background: INK}}><div style={{position: 'absolute', right: 0, top: 0, width: 22, height: 14, background: YEL}} /></div>
  </AbsoluteFill>;
};
