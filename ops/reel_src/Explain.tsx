import React from 'react';
import {AbsoluteFill, Sequence, Img, useCurrentFrame, useVideoConfig, spring, interpolate, Easing, staticFile} from 'remotion';
import {Person, LOOKS} from './FreeArt';

// "Explainer UI" template (inspired by tech-explainer reels): chapter tag, step counter, title with accent word,
// app-window diagram card, presenter sticker with speech bubble, product chip, caption pill. Original art only.
type Node = {t: string; ic?: string};
export type ExScene = {dur: number; cap: string; say?: string; dark?: boolean; chap: string; kicker?: string; title: string; hl?: string;
  win?: string; kind: 'calls' | 'stat' | 'flow' | 'bars' | 'big' | 'list' | 'cta';
  calls?: string[]; stat?: {n: number; pre?: string; suf?: string; label: string; tone: 'loss' | 'gain'}; nodes?: Node[]; badge?: string;
  bars?: {l: string; v: number; tone: 'loss' | 'gain'}[]; big?: string; list?: string[]; cta?: {kw: string; q?: string; gift?: string};
  pose?: string; bubble?: string; mode?: 'corner' | 'center' | 'left'; amp?: number[]};
export type ExProps = {scenes: ExScene[]; handle?: string; chip?: string; look?: string; accent?: string; presenter?: string};
export const exFrames = (p: ExProps) => p.scenes.reduce((a, s) => a + Math.round(s.dur * 30), 0);

const S = "'Poppins', sans-serif", M = "'DejaVu Sans Mono', monospace";
const GREEN = '#12B76A', RED = '#E5484D';
const sp = (f: number, d: number, fps: number, damping = 12) => spring({frame: f - d, fps, config: {damping, stiffness: 170, mass: 0.7}});

const Cap: React.FC<{text: string; frames: number; dark: boolean; acc: string}> = ({text, frames, dark, acc}) => {
  const f = useCurrentFrame(); const raw = text.split(/\s+/).filter(Boolean);
  const words = raw.map(w => w.replace(/^[*~]/, '')); const tone = raw.map(w => w.startsWith('*') ? GREEN : w.startsWith('~') ? RED : null);
  const tot = words.reduce((a, w) => a + w.length + 2, 0); let acc2 = 0; const tm = words.map(w => { const t = (acc2 / tot) * frames * 0.96; acc2 += w.length + 2; return t; });
  let cur = 0; tm.forEach((t, i) => { if (f >= t) cur = i; }); const st = Math.floor(cur / 5) * 5;
  return <div style={{position: 'absolute', left: 50, right: 50, bottom: 70, padding: '18px 26px', borderRadius: 26, background: dark ? 'rgba(20,20,22,0.92)' : 'rgba(255,255,255,0.95)',
    border: `3px solid ${dark ? '#333' : '#ddd'}`, textAlign: 'center', fontFamily: S, fontWeight: 800, fontSize: 52, lineHeight: 1.3}}>
    {words.slice(st, st + 5).map((w, j) => { const i = st + j; const on = i <= cur;
      return <span key={i} style={{margin: '0 9px', color: tone[i] && on ? tone[i]! : on ? (i === cur ? acc : (dark ? '#fff' : '#111')) : (dark ? '#666' : '#aaa')}}>{w}</span>; })}
  </div>;
};

const Win: React.FC<{title: string; dark: boolean; children: React.ReactNode; p: number}> = ({title, dark, children, p}) =>
  <div style={{position: 'absolute', left: 70, right: 70, top: 580, height: 500, borderRadius: 30, background: dark ? '#17191C' : '#fff', border: `3px solid ${dark ? '#2E3236' : '#E3DED6'}`,
    boxShadow: dark ? '0 0 80px rgba(255,120,40,0.18)' : '0 20px 60px rgba(0,0,0,0.12)', transform: `translateY(${(1 - p) * 120}px) scale(${0.9 + p * 0.1})`, opacity: p, overflow: 'hidden'}}>
    <div style={{height: 64, display: 'flex', alignItems: 'center', gap: 12, padding: '0 24px', borderBottom: `2px solid ${dark ? '#2E3236' : '#EEE'}`}}>
      <div style={{width: 18, height: 18, borderRadius: 9, background: '#FF5F57'}} /><div style={{width: 18, height: 18, borderRadius: 9, background: '#FEBC2E'}} /><div style={{width: 18, height: 18, borderRadius: 9, background: '#28C840'}} />
      <div style={{flex: 1, textAlign: 'center', fontFamily: M, fontSize: 26, color: dark ? '#9AA0A6' : '#777', letterSpacing: 2}}>{title}</div></div>
    <div style={{position: 'relative', height: 496}}>{children}</div></div>;

const Diagram: React.FC<{s: ExScene; acc: string}> = ({s, acc}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const dark = !!s.dark; const tc = dark ? '#fff' : '#111';
  if (s.kind === 'calls') return <>
    <div style={{position: 'absolute', left: 380, top: 190, width: 180, height: 180, borderRadius: 90, background: acc, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 90,
      transform: `rotate(${f % 30 < 15 ? Math.sin(f * 2) * 10 : 0}deg)`, boxShadow: `0 0 0 ${(f % 30) * 3}px ${acc}22`}}>📞</div>
    {(s.calls || []).map((c, i) => { const p = sp(f, 8 + i * 9, fps, 9); const a = (i / (s.calls!.length)) * Math.PI * 2 - 0.6; const x = 470 + Math.cos(a) * 330 - 130, y = 280 + Math.sin(a) * 200 - 30;
      return <div key={i} style={{position: 'absolute', left: x, top: y, transform: `scale(${p})`, background: dark ? '#23262A' : '#F4F4F4', border: `2px solid ${dark ? '#3A3F44' : '#DDD'}`, borderRadius: 20,
        padding: '10px 18px', fontFamily: S, fontWeight: 700, fontSize: 30, color: tc, whiteSpace: 'nowrap'}}>💬 {c}</div>; })}
    <div style={{position: 'absolute', right: 30, bottom: 24, fontFamily: M, fontSize: 30, color: RED}}>missed: {Math.min(99, Math.floor(f / 2))}</div></>;
  if (s.kind === 'stat' && s.stat) { const p = interpolate(f, [8, 40], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)}); const c = s.stat.tone === 'gain' ? GREEN : RED;
    return <div style={{position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center'}}>
      <div style={{fontFamily: S, fontWeight: 900, fontSize: 210, color: c, lineHeight: 1, transform: `scale(${1 + 0.1 * Math.max(0, 1 - Math.abs(f - 42) / 6)})`}}>{s.stat.pre || ''}{Math.round(s.stat.n * p).toLocaleString('en-IN')}{s.stat.suf || ''}</div>
      <div style={{fontFamily: S, fontWeight: 800, fontSize: 44, color: tc, marginTop: 10}}>{s.stat.label}</div>
      <div style={{width: 600, height: 18, borderRadius: 9, background: dark ? '#2A2D31' : '#EEE', marginTop: 34, overflow: 'hidden'}}><div style={{width: `${p * 100}%`, height: '100%', background: c}} /></div></div>; }
  if (s.kind === 'flow') { const n = s.nodes || []; const W = 940 / n.length;
    return <>{n.map((nd, i) => { const p = sp(f, 6 + i * 12, fps, 10); const x = i * W + W / 2;
      return <React.Fragment key={i}>
        {i < n.length - 1 && <svg style={{position: 'absolute', left: 0, top: 0}} width={940} height={556}><line x1={x + 95} y1={250} x2={x + W - 95} y2={250} stroke={acc} strokeWidth={8} strokeDasharray="18 14" strokeDashoffset={-f * 3} opacity={sp(f, 14 + i * 12, fps)} />
          <circle cx={x + 95 + ((f * 6 + i * 40) % (W - 190))} cy={250} r={12} fill={acc} /></svg>}
        <div style={{position: 'absolute', left: x - 95, top: 150, width: 190, height: 200, borderRadius: 28, background: i === Math.floor(n.length / 2) ? acc : (dark ? '#23262A' : '#F6F3EE'),
          border: `3px solid ${dark ? '#3A3F44' : '#E3DED6'}`, transform: `scale(${p})`, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 10}}>
          <div style={{fontSize: 74}}>{nd.ic || '⚙️'}</div><div style={{fontFamily: S, fontWeight: 800, fontSize: 28, color: i === Math.floor(n.length / 2) ? '#111' : tc, textAlign: 'center', padding: '0 8px'}}>{nd.t}</div></div>
      </React.Fragment>; })}
      {s.badge && <div style={{position: 'absolute', left: 0, right: 0, bottom: 40, textAlign: 'center'}}><span style={{display: 'inline-block', transform: `scale(${sp(f, 40, fps, 8)})`, background: GREEN, color: '#fff', borderRadius: 18, padding: '12px 26px', fontFamily: S, fontWeight: 800, fontSize: 34}}>{s.badge}</span></div>}</>; }
  if (s.kind === 'bars') { const b = s.bars || []; const mx = Math.max(...b.map(x => x.v));
    return <div style={{position: 'absolute', inset: '40px 60px', display: 'flex', alignItems: 'flex-end', justifyContent: 'space-around'}}>
      {b.map((x, i) => { const p = sp(f, 8 + i * 12, fps, 14); const c = x.tone === 'gain' ? GREEN : RED;
        return <div key={i} style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 12}}>
          <div style={{fontFamily: S, fontWeight: 900, fontSize: 60, color: c}}>{Math.round(x.v * p)}</div>
          <div style={{width: 200, height: (x.v / mx) * 340 * p, background: c, borderRadius: '18px 18px 0 0'}} />
          <div style={{fontFamily: S, fontWeight: 800, fontSize: 34, color: tc}}>{x.l}</div></div>; })}</div>; }
  if (s.kind === 'list') return <div style={{position: 'absolute', inset: '40px 60px', display: 'flex', flexDirection: 'column', gap: 26, justifyContent: 'center'}}>
    {(s.list || []).map((l, i) => { const p = sp(f, 8 + i * 12, fps, 11);
      return <div key={i} style={{display: 'flex', alignItems: 'center', gap: 20, transform: `translateX(${(1 - p) * -500}px)`, opacity: p}}>
        <div style={{width: 64, height: 64, borderRadius: 18, background: GREEN, color: '#fff', fontSize: 40, display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 900}}>✓</div>
        <div style={{fontFamily: S, fontWeight: 800, fontSize: 42, color: tc}}>{l}</div></div>; })}</div>;
  return null;
};

const Presenter: React.FC<{pose: string; bubble?: string; look: string; src?: string; mode?: string; amp?: number[]; dark?: boolean}> = ({pose, bubble, look, src, mode = 'corner', amp, dark}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const a = amp ? (amp[Math.min(amp.length - 1, f)] || 0) : 0.5 + 0.5 * Math.sin(f / 3);
  const a2 = amp ? (amp[Math.min(amp.length - 1, f + 2)] || 0) : a;
  const ent = spring({frame: f, fps, config: {damping: 11, stiffness: 140, mass: 0.8}});
  const squash = 1;
  // v2 21 Dec: presenter sits ABOVE caption + chip and BELOW the window card, so nothing ever covers him
  const geo = mode === 'center' ? {w: 700, h: 900, right: 190, bottom: 235} : mode === 'left' ? {w: 440, h: 600, right: 600, bottom: 235} : {w: 440, h: 600, right: 10, bottom: 235};
  const fromX = mode === 'left' ? -50 : 50;
  const talkY = -a * 2, talkS = 1 + a * 0.004, talkR = (a2 - a) * 1.2;
  const arms: Record<string, [number, number]> = {worry: [20, -20], shock: [-150, 150], point: [20, -165], happy: [30, -140], think: [20, -120], phone: [20, -120], celebrate: [-150, 150]};
  const [aL, aR] = arms[pose] || arms.happy;
  return <>
    <div style={{position: 'absolute', right: geo.right, bottom: geo.bottom, width: geo.w, height: geo.h, transformOrigin: 'bottom center',
      opacity: 1, transform: `translateX(${(1 - ent) * fromX}px) translateY(${talkY}px) scale(${talkS * squash}, ${talkS / squash}) rotate(${talkR}deg)`,
      filter: 'drop-shadow(0 24px 30px rgba(0,0,0,0.35))'}}>
      {src ? <Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'contain', objectPosition: 'bottom'}} />
        : <svg width={geo.w} height={geo.h} viewBox="0 0 520 760"><Person x={260} y={1000} s={1.0} mood={pose === 'point' ? 'happy' : pose} talk look={LOOKS[look] || LOOKS.young} armL={aL} armR={aR} /></svg>}
    </div>
    {bubble && <div style={{position: 'absolute', ...(mode === 'center' ? {left: 60, bottom: 1150} : mode === 'left' ? {left: 500, bottom: 640} : {right: 400, bottom: 640}), maxWidth: 620,
      transform: `scale(${spring({frame: f - 12, fps, config: {damping: 8}})}) rotate(-3deg)`, transformOrigin: mode === 'corner' || !mode ? 'bottom right' : 'bottom left',
      background: '#111', color: '#fff', border: '4px solid #FF7A1A', borderRadius: 22, padding: '14px 26px', fontFamily: S, fontWeight: 800, fontSize: 40, whiteSpace: 'nowrap', boxShadow: '0 10px 0 rgba(0,0,0,0.3)'}}>
      {bubble}
      <div style={{display: 'inline-flex', gap: 5, marginLeft: 14, alignItems: 'center', height: 30, verticalAlign: 'middle'}}>{[0, 1, 2, 3].map(k => {
        const v = amp ? (amp[Math.min(amp.length - 1, Math.max(0, f - k * 2))] || 0) : 0.5; return <div key={k} style={{width: 6, height: 6 + v * 24, borderRadius: 3, background: '#FF7A1A'}} />; })}</div>
    </div>}</>;
};

const Scene: React.FC<{s: ExScene; i: number; n: number; p: ExProps}> = ({s, i, n, p}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const N = Math.round(s.dur * 30); const dark = !!s.dark; const acc = p.accent || '#FF7A1A';
  const tIn = i === 0 ? 1 : sp(f, 0, fps, 14); // scene 1: hook text fully on screen from frame 0 (skip-rate fix)
  const wp = sp(f, 6, fps, 13);
  const title = s.hl ? s.title.split(s.hl) : [s.title];
  return <AbsoluteFill style={{background: dark ? '#0F1012' : '#F3EEE6', overflow: 'hidden'}}>
    <AbsoluteFill style={{backgroundImage: `linear-gradient(${dark ? '#1A1C1F' : '#E6DFD4'} 2px, transparent 2px), linear-gradient(90deg, ${dark ? '#1A1C1F' : '#E6DFD4'} 2px, transparent 2px)`, backgroundSize: '60px 60px', opacity: 0.8,
      transform: `translateY(${-(f % 60)}px)`}} />
    <AbsoluteFill style={{background: `radial-gradient(circle at 50% 45%, ${dark ? 'rgba(255,122,26,0.22)' : 'rgba(255,122,26,0.12)'} 0%, transparent 55%)`}} />
    <div style={{position: 'absolute', left: 0, right: 0, top: 40, display: 'flex', justifyContent: 'center'}}><div style={{display: 'flex', alignItems: 'center', gap: 14, background: dark ? 'rgba(23,25,28,0.92)' : 'rgba(255,255,255,0.95)', border: `2px solid ${acc}`, borderRadius: 999, padding: '8px 24px 8px 10px'}}>
      <div style={{width: 52, height: 52, borderRadius: 999, background: acc, color: '#111', fontFamily: S, fontWeight: 900, fontSize: 24, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `rotate(${Math.sin(f / 20) * 6}deg)`}}>CA</div>
      <div style={{fontFamily: S, fontWeight: 900, fontSize: 32, letterSpacing: 2, color: dark ? '#fff' : '#111'}}>COUPER AI <span style={{color: acc}}>TECHNOLOGIES</span></div>
      <div style={{fontFamily: M, fontSize: 24, color: dark ? '#9AA0A6' : '#666'}}>· couperai.in</div></div></div>
    <div style={{position: 'absolute', left: 60, top: 150, transform: `translateX(${(1 - tIn) * -400}px)`, fontFamily: M, fontSize: 30, color: dark ? '#C9CDD2' : '#444', border: `2px solid ${dark ? '#3A3F44' : '#CFC8BD'}`, borderRadius: 10, padding: '8px 16px', background: dark ? '#17191C' : '#fff'}}>// {String(i + 1).padStart(2, '0')} - {s.chap}</div>
    <div style={{position: 'absolute', right: 60, top: 150, fontFamily: M, fontSize: 28, color: acc, border: `2px solid ${acc}`, borderRadius: 999, padding: '8px 18px'}}>● {p.handle || '@couper_ai_in'} · {String(i + 1).padStart(2, '0')}/{String(n).padStart(2, '0')}</div>
    {s.kicker && <div style={{position: 'absolute', left: 0, right: 0, top: 255, textAlign: 'center', fontFamily: S, fontWeight: 800, fontSize: 28, letterSpacing: 6, color: acc, opacity: tIn}}>{s.kicker}</div>}
    <div style={{position: 'absolute', left: 50, right: 50, top: 300, textAlign: 'center', fontFamily: S, fontWeight: 900, fontSize: s.kind === 'big' ? 120 : 92, lineHeight: 1.1, color: dark ? '#fff' : '#111',
      transform: `scale(${interpolate(tIn, [0, 1], [1.4, 1])})`, opacity: tIn}}>{title[0]}{s.hl && <span style={{color: acc}}>{s.hl}</span>}{title[1] || ''}</div>
    {s.kind !== 'big' && s.kind !== 'cta' && s.mode !== 'center' && <Win title={s.win || s.chap.toUpperCase()} dark={dark} p={wp}><Diagram s={s} acc={acc} /></Win>}
    {s.kind === 'big' && <div style={{position: 'absolute', left: 60, right: 60, top: 640, textAlign: 'center', fontFamily: S, fontWeight: 900, fontSize: 82, color: acc, transform: `scale(${sp(f, 12, fps, 7)})`}}>{s.big}</div>}
    {s.kind === 'cta' && s.cta && <div style={{position: 'absolute', left: 40, right: 470, top: 540, textAlign: 'center'}}>
      <div style={{display: 'inline-block', transform: `scale(${sp(f, 6, fps, 8)})`, background: dark ? '#17191C' : '#fff', border: `4px solid ${acc}`, borderRadius: 32, padding: '22px 40px'}}>
        <div style={{fontFamily: S, fontWeight: 800, fontSize: 50, color: dark ? '#fff' : '#111'}}>Comment करो 👇</div>
        <div style={{fontFamily: S, fontWeight: 900, fontSize: 130, color: acc, lineHeight: 1.05}}>{s.cta.kw}</div>
        <div style={{fontFamily: S, fontWeight: 800, fontSize: 44, color: dark ? '#fff' : '#111'}}>+ अपना शहर</div></div>
      <div style={{marginTop: 30, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: 16}}>{['❤️ Like', '💬 Comment', '🔁 Share', '➕ Follow'].map((b, k) =>
        <div key={k} style={{transform: `translateY(${Math.sin((f - k * 6) / 5) * 8}px) scale(${sp(f, 20 + k * 7, fps, 7)})`, background: k === 3 ? acc : (dark ? '#23262A' : '#fff'), color: k === 3 ? '#111' : (dark ? '#fff' : '#111'),
          border: `3px solid ${dark ? '#3A3F44' : '#ddd'}`, borderRadius: 999, padding: '10px 20px', fontFamily: S, fontWeight: 800, fontSize: 32}}>{b}</div>)}</div>
      {<div style={{marginTop: 24, display: 'inline-block', transform: `scale(${sp(f, 34, fps, 7) * (1 + Math.sin(f / 6) * 0.02)})`, background: GREEN, color: '#fff', borderRadius: 22, padding: '14px 22px', fontFamily: S, fontWeight: 900, fontSize: 36, lineHeight: 1.2, boxShadow: '0 8px 0 rgba(0,0,0,0.25)'}}>🎁 {s.cta.gift || 'Follow करो + DM "AUDIT" → FREE AI Business Audit'}</div>}
      {s.cta.q && <div style={{marginTop: 22, fontFamily: S, fontWeight: 800, fontSize: 40, color: acc, transform: `scale(${sp(f, 46, fps, 7)})`}}>💬 {s.cta.q}</div>}</div>}
    <Presenter pose={s.pose || 'happy'} bubble={s.bubble} look={p.look || 'young'} src={p.presenter ? `${p.presenter}/${s.pose || 'happy'}.png` : undefined} mode={s.mode} amp={s.amp} dark={dark} />
    {s.mode !== 'center' && <div style={{position: 'absolute', ...(s.mode === 'left' ? {right: 50} : {left: 50}), bottom: 230, display: 'flex', alignItems: 'center', gap: 12, background: dark ? '#17191C' : '#fff', border: `2px solid ${acc}`, borderRadius: 16, padding: '10px 18px'}}>
      <div style={{width: 46, height: 46, borderRadius: 10, background: acc, color: '#fff', fontFamily: S, fontWeight: 900, fontSize: 22, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>CA</div>
      <div><div style={{fontFamily: M, fontSize: 24, color: dark ? '#fff' : '#111'}}>{p.chip || 'couper-ai'}</div><div style={{fontFamily: M, fontSize: 18, color: GREEN}}>● AI EMPLOYEE LIVE</div></div></div>}
    <Cap text={s.cap} frames={N} dark={dark} acc={acc} />
    {i > 0 && f < 8 && <AbsoluteFill style={{background: acc, transform: `translateX(${interpolate(f, [0, 8], [0, 110])}%)`}} />}
  </AbsoluteFill>;
};

export const Explain: React.FC<ExProps> = (p) => {
  const f = useCurrentFrame(); const total = exFrames(p); let at = 0;
  return <AbsoluteFill>
    {p.scenes.map((s, i) => { const d = Math.round(s.dur * 30); const el = <Sequence key={i} from={at} durationInFrames={d}><Scene s={s} i={i} n={p.scenes.length} p={p} /></Sequence>; at += d; return el; })}
    <div style={{position: 'absolute', top: 0, left: 0, height: 12, width: `${(f / total) * 100}%`, background: p.accent || '#FF7A1A'}} />
  </AbsoluteFill>;
};
