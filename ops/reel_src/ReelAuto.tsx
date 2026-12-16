import React from 'react';
import {AbsoluteFill, Audio, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import * as THREE from 'three';

// ---------- types ----------
export type Msg = {from: 'c' | 'b'; t: string};
export type Scene = {
  type: 'hook' | 'phone' | 'call' | 'stat' | 'steps' | 'compare' | 'globe' | 'coins' | 'cta';
  dur: number; // frames
  cap: string; // Hindi karaoke caption (what the voice says)
  chap?: string; // chapter label
  big?: string; sub?: string; tag?: string; icon?: string;
  title?: string; msgs?: Msg[]; time?: string;
  name?: string; status?: string; count?: number;
  num?: number; prefix?: string; suffix?: string; label?: string;
  items?: string[];
  left?: {t: string; items: string[]}; right?: {t: string; items: string[]};
  from?: string; to?: string;
  kw?: string;
  person?: boolean; pill?: string;
};
export type ReelProps = {audio?: string; accent?: string; handle?: string; dark?: boolean; story?: boolean; scenes: Scene[]};

export const totalFrames = (p: ReelProps) => p.scenes.reduce((a, s) => a + s.dur, 0);

const INK = '#16120E', PAPER = '#F6EFE3', GRID = 'rgba(22,18,14,0.06)', GREEN = '#1FAA59', RED = '#E5383B';
const F = 'Poppins, sans-serif', A = 'Anton, Poppins, sans-serif';
const ease = (f: number, a: number, b: number) => interpolate(f, [a, b], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
const pop = (f: number, fps: number, d = 0) => spring({frame: f - d, fps, config: {damping: 13, stiffness: 160}});

export const Paper: React.FC<{dark?: boolean; accent?: string}> = ({dark, accent = '#F26B1D'}) => dark ? (
  <AbsoluteFill style={{background: `radial-gradient(circle at 50% 38%, ${accent}33 0%, #0B0F14 55%, #05070A 100%)`, backgroundImage: undefined}}>
    <AbsoluteFill style={{backgroundImage: 'linear-gradient(rgba(255,255,255,0.05) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,0.05) 2px,transparent 2px)', backgroundSize: '54px 54px'}} />
  </AbsoluteFill>
) : (
  <AbsoluteFill style={{background: PAPER, backgroundImage: `linear-gradient(${GRID} 2px,transparent 2px),linear-gradient(90deg,${GRID} 2px,transparent 2px)`, backgroundSize: '54px 54px'}} />
);

// ---------- karaoke caption ----------
const Caption: React.FC<{text: string; dur: number; accent: string}> = ({text, dur, accent}) => {
  const f = useCurrentFrame();
  const words = text.split(/\s+/).filter(Boolean);
  const per = (dur * 0.92) / Math.max(1, words.length);
  return (
    <div style={{position: 'absolute', left: 60, right: 60, bottom: 150, textAlign: 'center', fontFamily: F, fontWeight: 700, fontSize: 52, lineHeight: 1.35}}>
      <span style={{background: 'rgba(22,18,14,0.88)', padding: '10px 18px', borderRadius: 18, boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone'}}>
        {words.map((w, i) => {
          const on = f >= i * per;
          const cur = on && f < (i + 1) * per;
          return <span key={i} style={{color: cur ? accent : on ? '#fff' : 'rgba(255,255,255,0.45)'}}>{w} </span>;
        })}
      </span>
    </div>
  );
};

const Header: React.FC<{chap?: string; idx: number; total: number; accent: string; handle: string}> = ({chap, idx, total, accent, handle}) => (
  <div style={{position: 'absolute', top: 70, left: 60, right: 60, fontFamily: F}}>
    <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center'}}>
      <div style={{background: INK, color: '#fff', fontWeight: 700, fontSize: 30, padding: '8px 20px', borderRadius: 40}}>{chap || ' '}</div>
      <div style={{fontWeight: 700, fontSize: 28, opacity: 0.7}}>{handle}</div>
    </div>
    <div style={{display: 'flex', gap: 8, marginTop: 18}}>
      {Array.from({length: total}).map((_, i) => <div key={i} style={{flex: 1, height: 8, borderRadius: 4, background: i <= idx ? accent : 'rgba(128,128,128,0.35)'}} />)}
    </div>
  </div>
);

// ---------- 3D ----------
const Coins3D: React.FC<{accent: string}> = ({accent}) => {
  const f = useCurrentFrame();
  const {width, height} = useVideoConfig();
  const coins = Array.from({length: 10}).map((_, i) => ({x: ((i * 37) % 13) / 13 * 3 - 1.5, d: (i * 7) % 30, r: i * 0.7}));
  return (
    <ThreeCanvas width={width} height={height} camera={{position: [0, 0, 8], fov: 40}} style={{position: 'absolute', inset: 0}}>
      <ambientLight intensity={0.7} />
      <directionalLight position={[3, 5, 6]} intensity={1.6} />
      {coins.map((c, i) => {
        const t = Math.max(0, f - c.d) / 30;
        const y = 4 - t * 3.2;
        return (
          <mesh key={i} position={[c.x * 1.4, Math.max(y, -3.6 + (i % 4) * 0.12), -3]} rotation={[Math.PI / 2 + t * 3 + c.r, t * 2, 0]}>
            <cylinderGeometry args={[0.32, 0.32, 0.07, 40]} />
            <meshStandardMaterial color={'#F5C542'} emissive={'#B8860B'} emissiveIntensity={0.35} metalness={0.3} roughness={0.35} />
          </mesh>
        );
      })}
      <mesh position={[0, -0.2, -3]} rotation={[f / 40, f / 55, 0]}>
        <torusGeometry args={[1.5, 0.04, 16, 100]} />
        <meshStandardMaterial color={accent} emissive={accent} emissiveIntensity={0.6} />
      </mesh>
    </ThreeCanvas>
  );
};

const Globe3D: React.FC<{accent: string}> = ({accent}) => {
  const f = useCurrentFrame();
  const {width, height} = useVideoConfig();
  const pts = React.useMemo(() => {
    const a = new THREE.Vector3().setFromSphericalCoords(1.4, Math.PI / 2 - 0.4, 1.35); // ~India
    const b = new THREE.Vector3().setFromSphericalCoords(1.4, Math.PI / 2 - 0.7, -1.2); // ~USA/Europe
    const mid = a.clone().add(b).multiplyScalar(0.5).normalize().multiplyScalar(2.4);
    return new THREE.QuadraticBezierCurve3(a, mid, b).getPoints(60);
  }, []);
  const n = Math.floor(interpolate(f, [10, 50], [2, 60], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
  return (
    <ThreeCanvas width={width} height={height} camera={{position: [0, 0, 8], fov: 40}} style={{position: 'absolute', inset: 0}}>
      <ambientLight intensity={0.8} />
      <directionalLight position={[4, 3, 5]} intensity={1.4} />
      <group position={[0, 0.9, 0]} scale={0.72} rotation={[0.3, -0.3 + f / 300, 0]}>
        <mesh><sphereGeometry args={[1.4, 48, 48]} /><meshStandardMaterial color={'#2B6CB0'} roughness={0.6} /></mesh>
        <mesh><sphereGeometry args={[1.41, 24, 24]} /><meshBasicMaterial color={'#ffffff'} wireframe transparent opacity={0.18} /></mesh>
        {n > 2 && <mesh><tubeGeometry args={[new THREE.CatmullRomCurve3(pts.slice(0, n)), 64, 0.035, 8, false]} /><meshBasicMaterial color={accent} /></mesh>}
        <mesh position={pts[Math.max(0, n - 1)]}><sphereGeometry args={[0.08, 16, 16]} /><meshBasicMaterial color={accent} /></mesh>
      </group>
    </ThreeCanvas>
  );
};

// ---------- scene renderers ----------
const Card: React.FC<{style?: React.CSSProperties; children: React.ReactNode}> = ({style, children}) => (
  <div style={{background: '#fff', color: INK, borderRadius: 32, boxShadow: '0 18px 40px rgba(0,0,0,0.25)', border: `4px solid ${INK}`, ...style}}>{children}</div>
);

export const SceneBody: React.FC<{s: Scene; accent: string}> = ({s, accent}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const center: React.CSSProperties = {position: 'absolute', left: 60, right: 60, top: 260, bottom: 420, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', fontFamily: F, color: 'inherit'};
  switch (s.type) {
    case 'hook':
    case 'coins': {
      const p = 0.75 + 0.25 * pop(f, fps);
      return (
        <>
          {s.type === 'coins' && <Coins3D accent={accent} />}
          <div style={center}>
            {s.tag && <div style={{background: accent, color: '#fff', fontWeight: 700, fontSize: 40, padding: '10px 28px', borderRadius: 16, transform: `scale(${0.8 + 0.2 * pop(f, fps, 0)})`}}>{s.tag}</div>}
            {s.icon && <div style={{fontSize: 150, marginTop: 20, transform: `scale(${p}) rotate(${Math.sin(f / 6) * 6}deg)`}}>{s.icon}</div>}
            <div style={{fontFamily: A, fontSize: 190, lineHeight: 1, marginTop: 10, color: RED, transform: `scale(${0.8 + 0.2 * pop(f, fps, 2)})`, textShadow: '6px 6px 0 #16120E22', textAlign: 'center'}}>{s.big}</div>
            {s.sub && <div style={{fontWeight: 700, fontSize: 64, textAlign: 'center', marginTop: 14, opacity: 0.6 + 0.4 * ease(f, 4, 12)}}>{s.sub}</div>}
          </div>
        </>
      );
    }
    case 'phone': {
      const msgs = s.msgs || [];
      const step = Math.max(10, (s.dur - 20) / Math.max(1, msgs.length));
      return (
        <div style={center}>
          <div style={{width: 640, height: 1060, background: '#111', borderRadius: 70, padding: 22, transform: `translateY(${(1 - pop(f, fps)) * 300}px)`}}>
            <div style={{width: '100%', height: '100%', background: '#ECE5DD', borderRadius: 52, overflow: 'hidden', display: 'flex', flexDirection: 'column'}}>
              <div style={{background: '#128C7E', color: '#fff', padding: '34px 30px 22px', fontWeight: 700, fontSize: 34}}>{s.title || 'Customer'}<div style={{fontSize: 22, fontWeight: 500, opacity: 0.85}}>{s.time || 'online'}</div></div>
              <div style={{padding: 22, display: 'flex', flexDirection: 'column', gap: 16}}>
                {msgs.map((m, i) => {
                  const k = pop(f, fps, 8 + i * step);
                  return (
                    <div key={i} style={{alignSelf: m.from === 'b' ? 'flex-end' : 'flex-start', maxWidth: '82%', background: m.from === 'b' ? '#DCF8C6' : '#fff', borderRadius: 20, padding: '14px 18px', fontSize: 30, fontWeight: 500, color: '#111', transform: `scale(${k})`, transformOrigin: m.from === 'b' ? 'right' : 'left', opacity: k}}>
                      {m.from === 'b' && <div style={{fontSize: 20, fontWeight: 700, color: '#128C7E'}}>Couper Ai 🤖</div>}{m.t}
                    </div>
                  );
                })}
              </div>
            </div>
          </div>
        </div>
      );
    }
    case 'call': {
      const shake = Math.sin(f * 1.6) * 8;
      return (
        <div style={center}>
          <div style={{width: 600, height: 980, background: '#111', borderRadius: 70, padding: 22, transform: `rotate(${shake / 4}deg)`}}>
            <div style={{width: '100%', height: '100%', borderRadius: 52, background: 'linear-gradient(#2d3436,#000)', color: '#fff', display: 'flex', flexDirection: 'column', alignItems: 'center', paddingTop: 120}}>
              <div style={{fontSize: 34, opacity: 0.8}}>Incoming call</div>
              <div style={{fontSize: 56, fontWeight: 700, marginTop: 10}}>{s.name}</div>
              <div style={{fontSize: 120, marginTop: 60, transform: `scale(${1 + Math.sin(f / 3) * 0.08})`}}>📞</div>
              <div style={{marginTop: 80, background: RED, padding: '14px 30px', borderRadius: 40, fontSize: 40, fontWeight: 700, opacity: ease(f, 15, 25)}}>{s.status}</div>
            </div>
          </div>
        </div>
      );
    }
    case 'stat': {
      const v = Math.round((s.num || 0) * ease(f, 4, Math.min(40, s.dur - 5)));
      return (
        <div style={center}>
          <Card style={{padding: '60px 70px', textAlign: 'center', transform: `scale(${pop(f, fps)})`}}>
            <div style={{fontFamily: A, fontSize: 200, color: accent, lineHeight: 1}}>{s.prefix || ''}{v.toLocaleString('en-IN')}{s.suffix || ''}</div>
            <div style={{fontWeight: 700, fontSize: 54, marginTop: 10}}>{s.label}</div>
          </Card>
          {s.sub && <div style={{marginTop: 40, fontSize: 46, fontWeight: 700, color: RED, opacity: ease(f, 20, 30)}}>{s.sub}</div>}
        </div>
      );
    }
    case 'steps': {
      const items = s.items || [];
      const step = Math.max(8, (s.dur - 15) / Math.max(1, items.length));
      return (
        <div style={{...center, alignItems: 'stretch', gap: 26}}>
          {s.title && <div style={{fontFamily: A, fontSize: 84, textAlign: 'center'}}>{s.title}</div>}
          {items.map((t, i) => {
            const k = pop(f, fps, 5 + i * step);
            return (
              <Card key={i} style={{display: 'flex', alignItems: 'center', gap: 26, padding: '26px 30px', transform: `translateX(${(1 - k) * -700}px)`}}>
                <div style={{width: 84, height: 84, borderRadius: 42, background: accent, color: '#fff', fontFamily: A, fontSize: 52, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0}}>{i + 1}</div>
                <div style={{fontSize: 44, fontWeight: 700}}>{t}</div>
              </Card>
            );
          })}
        </div>
      );
    }
    case 'compare': {
      const col = (c: {t: string; items: string[]}, good: boolean, d: number) => (
        <Card style={{flex: 1, padding: 30, transform: `scale(${pop(f, fps, d)})`, background: good ? '#E9F9EF' : '#FDECEC'}}>
          <div style={{fontFamily: A, fontSize: 64, color: good ? GREEN : RED, textAlign: 'center'}}>{c.t}</div>
          {c.items.map((t, i) => <div key={i} style={{fontSize: 36, fontWeight: 700, marginTop: 20}}>{good ? '✅' : '❌'} {t}</div>)}
        </Card>
      );
      return <div style={{...center, flexDirection: 'row', gap: 26, alignItems: 'stretch'}}>{s.left && col(s.left, false, 0)}{s.right && col(s.right, true, 10)}</div>;
    }
    case 'globe':
      return (
        <>
          <Globe3D accent={accent} />
          <div style={{...center, justifyContent: 'flex-end'}}>
            <div style={{display: 'flex', gap: 20, alignItems: 'center', fontSize: 48, fontWeight: 700}}>
              <Card style={{padding: '14px 26px'}}>{s.from}</Card><span>➜</span><Card style={{padding: '14px 26px'}}>{s.to}</Card>
            </div>
            {s.label && <div style={{marginTop: 26, fontFamily: A, fontSize: 80, color: RED}}>{s.label}</div>}
          </div>
        </>
      );
    case 'cta': {
      const kw = s.kw || 'AI';
      const typed = kw.slice(0, Math.floor(interpolate(f, [8, 8 + kw.length * 3], [0, kw.length], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})));
      return (
        <div style={center}>
          <div style={{fontFamily: A, fontSize: 96, textAlign: 'center', lineHeight: 1.05, transform: `scale(${pop(f, fps)})`}}>{s.big || 'Aapke business mein bhi?'}</div>
          <Card style={{marginTop: 50, width: '100%', padding: 30}}>
            <div style={{fontSize: 30, opacity: 0.6}}>Add a comment…</div>
            <div style={{fontSize: 64, fontWeight: 700, color: accent, minHeight: 80}}>{typed}<span style={{opacity: f % 20 < 10 ? 1 : 0}}>|</span></div>
          </Card>
          <div style={{marginTop: 40, fontSize: 42, fontWeight: 700, textAlign: 'center'}}>{s.sub || 'Comment karo, poora setup DM karenge 📩'}</div>
          <div style={{marginTop: 30, background: INK, color: '#fff', padding: '14px 30px', borderRadius: 40, fontSize: 36, fontWeight: 700}}>Follow @couper_ai_in ➕</div>
        </div>
      );
    }
  }
  return null;
};

const Punch: React.FC<{dark: boolean; children: React.ReactNode}> = ({dark, children}) => {
  const f = useCurrentFrame();
  const z = interpolate(f, [0, 8], [1.12, 1], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)}) + f * 0.0006;
  const flash = interpolate(f, [0, 5], [0.5, 0], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{transform: `scale(${z})`, color: dark ? '#fff' : INK}} className={dark ? 'dark' : ''}>
      {children}
      <AbsoluteFill style={{background: '#fff', opacity: flash, pointerEvents: 'none'}} />
    </AbsoluteFill>
  );
};

const StoryHeader: React.FC<{s: Scene; idx: number; total: number; accent: string}> = ({s, idx, total, accent}) => {
  const f = useCurrentFrame();
  return (
    <div style={{position: 'absolute', top: 90, left: 56, right: 56, fontFamily: F, color: INK}}>
      <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontFamily: 'monospace', fontSize: 30, letterSpacing: 2}}>
        <div>{String(idx + 1).padStart(2, '0')} · {s.chap}</div>
        <div style={{display: 'flex', gap: 12, alignItems: 'center'}}>@COUPERAI<div style={{background: INK, color: accent, fontFamily: A, width: 46, height: 46, borderRadius: 10, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 30}}>C</div></div>
      </div>
      {s.pill && <div style={{display: 'flex', justifyContent: 'flex-end', marginTop: 16}}><div style={{background: '#fff', borderRadius: 30, padding: '6px 18px', fontSize: 26, fontWeight: 700, boxShadow: '0 4px 12px rgba(0,0,0,0.1)'}}><span style={{color: RED}}>●</span> {s.pill}</div></div>}
      <div style={{display: 'flex', gap: 5, marginTop: 14}}>
        {Array.from({length: 60}).map((_, i) => <div key={i} style={{flex: 1, height: 14, borderRadius: 3, background: i / 60 <= (idx + Math.min(1, f / s.dur)) / total ? accent : 'rgba(22,18,14,0.18)'}} />)}
      </div>
    </div>
  );
};

const StoryHeadline: React.FC<{text: string; dur: number; accent: string; tag?: string}> = ({text, dur, accent, tag}) => {
  const f = useCurrentFrame();
  const words = text.split(/\s+/).filter(Boolean);
  const per = (dur * 0.93) / Math.max(1, words.length);
  const cur = Math.min(words.length - 1, Math.floor(f / per));
  const W = 4; const start = Math.floor(cur / W) * W;
  const win = words.slice(start, start + W);
  return (
    <div style={{position: 'absolute', top: 290, left: 56, right: 56, fontFamily: F}}>
      <div style={{display: 'inline-block', background: accent, color: '#fff', fontWeight: 700, fontSize: 30, padding: '4px 16px', borderRadius: 8}}>{tag || 'कहानी'}</div>
      <div style={{fontSize: 86, fontWeight: 700, lineHeight: 1.15, marginTop: 10, minHeight: 200}}>
        {win.map((w, i) => { const k = start + i; return <span key={k} style={{color: k === cur ? accent : k < cur ? INK : 'rgba(22,18,14,0.25)'}}>{w} </span>; })}
      </div>
    </div>
  );
};

const Person: React.FC<{right?: boolean}> = ({right}) => {
  const f = useCurrentFrame();
  const bob = Math.sin(f / 8) * 6;
  return (
    <svg width={330} height={430} viewBox="0 0 330 430" style={{position: 'absolute', bottom: 0, [right ? 'right' : 'left']: 40, transform: `translateY(${bob}px)`} as any}>
      <path d="M40 430 Q45 300 165 290 Q285 300 290 430 Z" fill="#fff" stroke="#16120E" strokeWidth="5" />
      <path d="M150 292 L165 330 L180 292" fill="none" stroke="#16120E" strokeWidth="4" />
      <rect x="140" y="240" width="50" height="60" fill="#B9774E" stroke="#16120E" strokeWidth="5" />
      <ellipse cx="165" cy="170" rx="88" ry="98" fill="#C68457" stroke="#16120E" strokeWidth="5" />
      <path d="M80 150 Q90 60 165 62 Q240 60 250 150 Q235 105 165 100 Q95 105 80 150 Z" fill="#16120E" />
      <path d="M95 200 Q100 275 165 280 Q230 275 235 200 Q215 240 165 240 Q115 240 95 200 Z" fill="#16120E" />
      <circle cx="132" cy="170" r="9" fill="#16120E" /><circle cx="198" cy="170" r="9" fill="#16120E" />
      <path d="M140 222 Q165 232 190 222" stroke="#fff" strokeWidth="5" fill="none" />
      <g transform={`rotate(${-12 + Math.sin(f / 10) * 4} 270 330)`}><rect x="245" y="270" width="52" height="90" rx="10" fill="#16120E" /><rect x="252" y="280" width="38" height="66" rx="5" fill="#4DA3FF" /></g>
    </svg>
  );
};

export const ReelAuto: React.FC<ReelProps> = (p) => {
  const accent = p.accent || '#F26B1D';
  let from = 0;
  return (
    <AbsoluteFill>
      <Paper dark={p.dark && !p.story} accent={accent} />
      {p.scenes.map((s, i) => {
        const el = (
          <Sequence key={i} from={from} durationInFrames={s.dur}>
            {p.story ? (
              <>
                <div style={{position: 'absolute', inset: 0, transform: 'translateY(330px) scale(0.76)', transformOrigin: 'top center'}}><Punch dark={false}><SceneBody s={s} accent={accent} /></Punch></div>
                {(s.person ?? ['call', 'phone', 'coins', 'hook', 'stat'].includes(s.type)) && s.type !== 'cta' && <Person right={i % 2 === 1} />}
                <StoryHeader s={s} idx={i} total={p.scenes.length} accent={accent} />
                <StoryHeadline text={s.cap} dur={s.dur} accent={accent} tag={s.type === 'cta' ? 'आपकी बारी' : s.type === 'steps' || s.type === 'phone' && i > 2 ? 'Couper Ai' : 'कहानी'} />
              </>
            ) : (
              <>
                <Punch dark={!!p.dark}><SceneBody s={s} accent={accent} /></Punch>
                <div style={{color: p.dark ? '#fff' : INK}}><Header chap={s.chap} idx={i} total={p.scenes.length} accent={accent} handle={p.handle || 'Couper Ai'} /></div>
                <Caption text={s.cap} dur={s.dur} accent={accent} />
              </>
            )}
          </Sequence>
        );
        from += s.dur;
        return el;
      })}
      {p.audio && <Audio src={staticFile(p.audio)} />}
    </AbsoluteFill>
  );
};
