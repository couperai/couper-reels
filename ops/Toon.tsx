import React from 'react';
import {FreeScene, ArtOpt} from './FreeArt';
import {Host} from './Host';
import {AbsoluteFill, Sequence, Img, useCurrentFrame, useVideoConfig, spring, interpolate, Easing, staticFile} from 'remotion';

// "Toon Story" template: full-bleed cartoon scenes, punch-in cuts, karaoke captions, sticker headlines.
export type ToonScene = {img?: string; art?: string; opt?: ArtOpt; chips?: string[]; fx?: string[]; dur: number; cap: string; head?: string; headTone?: 'red' | 'green' | 'yel';
  move?: 'in' | 'out' | 'left' | 'right'; shake?: boolean; dark?: boolean;
  badge?: {t: string; tone: 'loss' | 'gain'; num?: number; suffix?: string; pre?: string; inr?: boolean};
  msgs?: {from: 'b' | 'c'; t: string}[]; cta?: {kw: string; contacts: {l: string; n: string}[]; q?: string; gift?: string; send?: string; opts?: string[]};
  pose?: string; side?: 'l' | 'r'; bubble?: string; amp?: number[]};
export type ToonProps = {brand?: string; scenes: ToonScene[]; theme?: string; capStyle?: 'karaoke' | 'box' | 'big'; presenter?: string; handle?: string; stages?: string[]};
export const THEMES: Record<string, {acc: string; bar: string; dot: string}> = {yellow: {acc: '#FFD600', bar: '#FFD600', dot: '#FFD600'}, cyan: {acc: '#00E5FF', bar: '#00E5FF', dot: '#00E5FF'}, pink: {acc: '#FF4FA3', bar: '#FF4FA3', dot: '#FF4FA3'}, lime: {acc: '#C6FF00', bar: '#C6FF00', dot: '#C6FF00'}, orange: {acc: '#FF9100', bar: '#FF9100', dot: '#FF9100'}};
const ThemeCtx = React.createContext<{acc: string; capStyle: string}>({acc: '#FFD600', capStyle: 'karaoke'});
export const toonFrames = (p: ToonProps) => p.scenes.reduce((a, s) => a + Math.round(s.dur * 30), 0);

const GREEN = '#12B76A', RED = '#B00020', YEL = '#FFD600', INK = '#111';
const S = "'Poppins', sans-serif";

const pop = (f: number, d: number, fps: number, damping = 10) => spring({frame: f - d, fps, config: {damping, stiffness: 200, mass: 0.6}});

const Captions: React.FC<{text: string; frames: number; host?: 'l' | 'r'}> = ({text, frames, host}) => {
  const f = useCurrentFrame(); const T = React.useContext(ThemeCtx);
  const raw = text.split(/\s+/).filter(Boolean);
  const tone = raw.map((w) => (w.startsWith('*') ? GREEN : w.startsWith('~') ? '#FF3B4E' : null));
  const words = raw.map((w) => w.replace(/^[*~]/, ''));
  const total = words.reduce((a, w) => a + w.length + 2, 0);
  let acc = 0;
  const times = words.map((w) => { const t = (acc / total) * frames * 0.96; acc += w.length + 2; return t; });
  let cur = 0; times.forEach((t, i) => { if (f >= t) cur = i; });
  const chunk = T.capStyle === 'big' ? 1 : 3; const start = Math.floor(cur / chunk) * chunk;
  const shown = words.slice(start, start + chunk);
  return <div style={{position: 'absolute', left: host === 'l' ? 400 : 40, right: host === 'r' ? 400 : 40, top: host ? 1380 : 1330, textAlign: 'center', lineHeight: 1.2}}>
    {shown.map((w, j) => {
      const i = start + j; const on = i === cur; const past = i < cur;
      const s = on ? interpolate(f - times[i], [0, 4], [1.25, 1.08], {extrapolateRight: 'clamp'}) : 1;
      return <span key={i} style={{display: 'inline-block', margin: host ? '0 12px' : '0 20px', transform: `scale(${s})`, fontFamily: S, fontWeight: 900,
        color: tone[i] || (on ? (T.capStyle === 'box' ? '#000' : T.acc) : (T.capStyle === 'box' ? '#333' : '#fff')), background: T.capStyle === 'box' ? (on ? T.acc : '#fff') : 'transparent', padding: T.capStyle === 'box' ? '2px 16px' : 0, borderRadius: 14, fontSize: (T.capStyle === 'big' ? 130 : 92) * (host ? 0.82 : 1), opacity: past || on ? 1 : 0.85,
        WebkitTextStroke: T.capStyle === 'box' ? '0px' : '10px #000', paintOrder: 'stroke fill', textShadow: T.capStyle === 'box' ? '0 8px 0 #000' : '0 8px 0 rgba(0,0,0,0.55)'}}>{w}</span>;
    })}
  </div>;
};

const SceneView: React.FC<{s: ToonScene; idx: number; host?: boolean}> = ({s, idx, host}) => {
  const hs: 'l' | 'r' | undefined = host ? (s.cta ? 'r' : (s.side || (idx % 2 ? 'l' : 'r'))) : undefined;
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const N = Math.round(s.dur * 30);
  const punch = interpolate(pop(f, 0, fps, 14), [0, 1], [1.35, 1]);
  const prog = interpolate(f, [0, N], [0, 1]);
  const mv = s.move || (['in', 'left', 'out', 'right'] as const)[idx % 4];
  const z = mv === 'in' ? 1.02 + prog * 0.18 : mv === 'out' ? 1.2 - prog * 0.18 : 1.11; // side margin must stay > pan + sway
  const x = mv === 'left' ? 45 - prog * 90 : mv === 'right' ? -45 + prog * 90 : 0;
  const sh = (s.shake && f < 24 ? Math.sin(f * 2.3) * (24 - f) * 0.9 : 0) + Math.sin(f / 23) * 6;
  const tr = idx % 4; const T2 = React.useContext(ThemeCtx);
  const flash = tr === 0 && idx > 0 ? interpolate(f, [0, 5], [0.9, 0], {extrapolateRight: 'clamp'}) : 0;
  const blur = tr === 0 && idx > 0 ? interpolate(f, [0, 5], [18, 0], {extrapolateRight: 'clamp'}) : 0;
  const wipe = interpolate(f, [0, 9], [0, 1], {extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)});
  const circ = interpolate(f, [0, 10], [14, 160], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const autoFx = s.fx || (s.badge?.tone === 'loss' ? ['💸', '😩'] : s.badge?.tone === 'gain' ? ['✨', '🎉', '💚'] : s.shake ? ['❗', '⚡'] : []);
  const hp = pop(f, 3, fps, 9);
  return <AbsoluteFill style={{background: '#000', overflow: 'hidden', clipPath: idx > 0 && tr === 2 ? `circle(${circ}% at 50% 45%)` : undefined}}>
    <AbsoluteFill style={{transform: `translate(${x + sh}px, ${sh * 0.6}px) scale(${punch * z})`, filter: `blur(${blur + (tr === 3 ? interpolate(f, [0, 7], [22, 0], {extrapolateRight: 'clamp'}) : 0)}px) ${s.dark ? 'brightness(0.45)' : ''}`, rotate: tr === 3 && idx > 0 ? `${interpolate(f, [0, 9], [-9, 0], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)})}deg` : undefined}}>
      {s.art ? <FreeScene kind={s.art} opt={s.opt} /> : <Img src={staticFile(s.img!)} style={{width: 1280, height: 1920, objectFit: 'cover', marginLeft: -100}} />}
    </AbsoluteFill>
    <AbsoluteFill style={{background: `linear-gradient(180deg, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0) 22%, rgba(0,0,0,0) 60%, rgba(0,0,0,${s.art === 'checklist' ? 0.12 : 0.7}) 100%)`}} />
    {s.head && f < 16 && <AbsoluteFill style={{background: '#000', opacity: interpolate(f, [0, 6, 16], [0.55, 0.55, 0], {extrapolateRight: 'clamp'})}} />}
    {s.head && <div style={{position: 'absolute', top: 175, left: 0, right: 0, textAlign: 'center', transform: `translateY(${interpolate(f, [0, 6, 16], [620, 620, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)})}px) scale(${interpolate(f, [0, 4, 6, 16], idx === 0 ? [1.45, 1.4, 1.4, 1] : [3.2, 2.2, 2.2, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}) rotate(${-3 + (idx % 2) * 6 + Math.sin(f / 9) * 1.5}deg)`}}>
      <span style={{display: 'inline-block', padding: '14px 40px', borderRadius: 26, background: s.headTone === 'red' ? RED : s.headTone === 'green' ? GREEN : YEL,
        color: s.headTone === 'yel' || !s.headTone ? INK : '#fff', fontFamily: S, fontWeight: 900, fontSize: 84, border: '7px solid #000', boxShadow: '0 12px 0 #000'}}>{s.head}</span>
    </div>}
    {s.badge && (() => { const b = pop(f, 14, fps, 8); const n = s.badge.num !== undefined ? Math.round(interpolate(f, [14, 44], [0, s.badge.num], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})) : null;
      const pulse = 1 + 0.12 * Math.max(0, 1 - Math.abs(f - 46) / 6);
      return <div style={{position: 'absolute', top: 330, right: 60, transform: `scale(${b * pulse}) rotate(4deg)`, background: s.badge.tone === 'gain' ? GREEN : RED, color: '#fff',
        border: '7px solid #000', borderRadius: 30, padding: '18px 34px', boxShadow: '0 12px 0 #000', fontFamily: S, fontWeight: 900, textAlign: 'center'}}>
        {n !== null && <div style={{fontSize: 120, lineHeight: 1}}>{s.badge.pre || ''}{s.badge.inr && n !== null ? n.toLocaleString('en-IN') : n}{s.badge.suffix || ''}</div>}
        <div style={{fontSize: 42}}>{s.badge.t}</div></div>; })()}
    {s.msgs && <div style={{position: 'absolute', top: 360, left: 50, width: 600, display: 'flex', flexDirection: 'column', gap: 18}}>
      {s.msgs.map((m, i) => { const p = pop(f, 10 + i * 14, fps, 10);
        return <div key={i} style={{alignSelf: m.from === 'b' ? 'flex-start' : 'flex-end', transform: `scale(${p})`, transformOrigin: m.from === 'b' ? 'left' : 'right',
          background: m.from === 'b' ? '#fff' : '#DCF8C6', border: '5px solid #000', borderRadius: 28, padding: '16px 26px', fontFamily: S, fontWeight: 800, fontSize: 44, color: INK, boxShadow: '0 8px 0 #000'}}>{m.t}</div>; })}
    </div>}
    {s.cta?.send && <div style={{position: 'absolute', top: 300, left: 50, right: 50, textAlign: 'center', fontFamily: S}}>
      <div style={{transform: `scale(${pop(f, 0, fps, 9)})`, background: '#fff', border: '8px solid #000', borderRadius: 38, padding: '34px 30px', boxShadow: '0 16px 0 #000', color: INK}}>
        <div style={{fontSize: 150, lineHeight: 1, transform: `translateX(${Math.sin(f / 7) * 24}px) rotate(${Math.sin(f / 7) * 5}deg)`}}>📤</div>
        <div style={{fontSize: 66, fontWeight: 900, lineHeight: 1.25, marginTop: 14}}>{s.cta.send}</div></div>
      <div style={{marginTop: 46, transform: `scale(${pop(f, 42, fps, 8)})`, background: YEL, border: '8px solid #000', borderRadius: 38, padding: '26px 24px', boxShadow: '0 16px 0 #000', color: INK}}>
        <div style={{fontSize: 54, fontWeight: 900, lineHeight: 1.25}}>💬 {s.cta.q}</div>
        <div style={{display: 'flex', justifyContent: 'center', gap: 26, marginTop: 24}}>{(s.cta.opts || []).map((o, i) => <div key={i} style={{transform: `scale(${pop(f, 58 + i * 10, fps, 7) * (1 + Math.sin(f / 7 + i * 3) * 0.03)})`, background: i ? RED : GREEN, color: '#fff', border: '6px solid #000', borderRadius: 26, padding: '14px 34px', fontSize: 58, fontWeight: 900, boxShadow: '0 10px 0 #000'}}>{o}</div>)}</div></div>
      <div style={{marginTop: 46, display: 'inline-block', transform: `scale(${pop(f, 80, fps, 8)})`, background: '#111', color: '#fff', border: `6px solid ${T2.acc}`, borderRadius: 999, padding: '16px 40px', fontSize: 48, fontWeight: 900}}>➕ Follow @couper_ai_in</div>
    </div>}
    {s.cta && !s.cta.send && <div style={{position: 'absolute', top: host ? 250 : 360, left: host ? 30 : 60, right: host ? 400 : 60, textAlign: 'center', fontFamily: S}}>
      <div style={{transform: `scale(${pop(f, 4, fps, 8)})`, display: 'inline-block', background: '#fff', border: '8px solid #000', borderRadius: 34, padding: '26px 50px', boxShadow: '0 14px 0 #000'}}>
        <div style={{fontSize: 56, fontWeight: 800, color: INK}}>Comment करो 👇</div>
        <div style={{fontSize: host ? 118 : 150, fontWeight: 900, color: GREEN, lineHeight: 1.05, WebkitTextStroke: '6px #000', paintOrder: 'stroke fill'}}>{s.cta.kw}</div>
        <div style={{fontSize: 52, fontWeight: 800, color: INK}}>+ अपना शहर</div></div>
      <div style={{marginTop: host ? 26 : 50, display: 'flex', flexDirection: 'column', gap: host ? 14 : 22, alignItems: 'center'}}>
        {s.cta.contacts.map((c, i) => <div key={i} style={{transform: `translateX(${interpolate(pop(f, 16 + i * 8, fps, 12), [0, 1], [1200, 0])}px)`,
          background: i === 0 ? '#25D366' : '#111', color: '#fff', border: '6px solid #000', borderRadius: 24, padding: host ? '10px 24px' : '16px 34px', fontSize: host ? 38 : 50, fontWeight: 800, boxShadow: '0 10px 0 #000'}}>{c.l}: {c.n}</div>)}
      </div>
      {s.cta.gift && <div style={{marginTop: 22, display: 'inline-block', transform: `scale(${pop(f, 26, fps, 7) * (1 + Math.sin(f / 6) * 0.025)})`, background: GREEN, color: '#fff', border: '6px solid #000', borderRadius: 24, padding: '12px 22px', fontSize: host ? 36 : 44, fontWeight: 900, lineHeight: 1.2, boxShadow: '0 10px 0 #000'}}>🎁 {s.cta.gift}</div>}
      <br />
      {s.cta.q && <div style={{marginTop: 24, display: 'inline-block', transform: `scale(${pop(f, 34, fps, 7)}) rotate(-2deg)`, background: YEL, color: INK, border: '6px solid #000', borderRadius: 26,
        padding: '14px 30px', fontSize: 46, fontWeight: 900, boxShadow: '0 10px 0 #000'}}>💬 {s.cta.q}</div>}
      </div>}
    {s.chips && <div style={{position: 'absolute', top: 320, left: 40, right: 40, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: 18}}>
      {s.chips.map((c, i) => { const p = pop(f, 18 + i * 9, fps, 8); return <div key={i} style={{transform: `scale(${p}) rotate(${(i % 2 ? 3 : -3)}deg)`, background: '#fff', color: INK, border: '6px solid #000',
        borderRadius: 40, padding: '10px 28px', fontFamily: S, fontWeight: 900, fontSize: 50, boxShadow: '0 8px 0 #000'}}>📍 {c}</div>; })}
    </div>}
    {autoFx.length > 0 && Array.from({length: 8}, (_, i) => { const st = 12 + i * 7; const t = (f - st) / 50; if (t < 0 || t > 1) return null;
      return <div key={i} style={{position: 'absolute', left: 80 + ((i * 197) % 900), top: 1250 - t * 700, fontSize: 70 + (i % 3) * 20, opacity: 1 - t, transform: `rotate(${Math.sin(i + t * 6) * 20}deg) scale(${0.6 + t * 0.6})`}}>{autoFx[i % autoFx.length]}</div>; })}
    {s.shake && <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0, opacity: interpolate(f, [0, 20, 40], [0.9, 0.6, 0], {extrapolateRight: 'clamp'})}}>
      {Array.from({length: 28}, (_, i) => { const a = (i / 28) * Math.PI * 2 + f * 0.05; const r1 = 380 + ((i * 53) % 120); return <line key={i} x1={540 + Math.cos(a) * r1} y1={900 + Math.sin(a) * r1} x2={540 + Math.cos(a) * 1500} y2={900 + Math.sin(a) * 1500} stroke="#fff" strokeWidth={6 + (i % 3) * 4} />; })}</svg>}
    {s.badge && <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}><ellipse cx={850} cy={430} rx={250} ry={150} fill="none" stroke={s.badge.tone === 'gain' ? GREEN : RED} strokeWidth={12} strokeLinecap="round"
      strokeDasharray={1300} strokeDashoffset={interpolate(f, [30, 48], [1300, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} transform="rotate(-6 850 430)" /></svg>}
    {s.cta && <div style={{position: 'absolute', top: host ? 1250 : 1560, left: host ? 30 : 0, right: host ? 400 : 0, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: 16}}>
      {['❤️ Like', '💬 Comment', '🔁 Share', '➕ Follow'].map((b, i) => { const p = pop(f, 40 + i * 8, fps, 7); const bob = Math.sin((f - i * 6) / 5) * 8;
        return <div key={i} style={{transform: `translateY(${bob}px) scale(${p})`, background: i === 3 ? T2.acc : '#fff', border: '5px solid #000', borderRadius: 999, padding: '12px 22px', fontFamily: S, fontWeight: 900, fontSize: 38, color: INK, boxShadow: '0 8px 0 #000'}}>{b}</div>; })}
    </div>}
    {hs && <Host pose={s.pose || 'happy'} side={hs} amp={s.amp} bubble={s.bubble} acc={T2.acc} />}
    {!s.cta && <Captions text={s.cap} frames={N} host={hs} />}
    <AbsoluteFill style={{background: '#fff', opacity: flash}} />
    {idx > 0 && tr === 1 && wipe < 1 && <AbsoluteFill style={{background: T2.acc, transform: `translateX(${wipe * 120}%) skewX(-12deg)`, borderLeft: '14px solid #000'}} />}
  </AbsoluteFill>;
};

export const Toon: React.FC<ToonProps> = (p) => {
  const f = useCurrentFrame(); const total = toonFrames(p); const th = THEMES[p.theme || 'yellow'] || THEMES.yellow;
  let at = 0;
  return <ThemeCtx.Provider value={{acc: th.acc, capStyle: p.capStyle || 'karaoke'}}><AbsoluteFill style={{background: th.acc}}>
    {p.scenes.map((s, i) => { const d = Math.round(s.dur * 30); const el = <Sequence key={i} from={at} durationInFrames={d}><SceneView s={s} idx={i} host={!!p.presenter} /></Sequence>; at += d; return el; })}
    <div style={{position: 'absolute', top: 0, left: 0, height: 14, width: `${(f / total) * 100}%`, background: th.bar}} />
    <div style={{position: 'absolute', top: p.presenter ? 112 : 40, ...(p.presenter ? {left: 0, right: 0, justifyContent: 'center'} : {right: 40}), display: 'flex', gap: 10}}>
      {(p.stages || ['समस्या', 'Twist', 'हल', 'नतीजा']).map((l, i) => { const nS = (p.stages || [1, 2, 3, 4]).length; const on = f / total >= i / nS; return <div key={i} style={{background: on ? th.acc : 'rgba(0,0,0,0.45)', color: on ? '#000' : '#fff', border: '3px solid #000', borderRadius: 999, padding: '6px 16px', fontFamily: S, fontWeight: 800, fontSize: 26, transform: `scale(${on && f / total < (i + 1) / nS ? 1.12 : 1})`}}>{l}</div>; })}
    </div>
    {p.presenter ? <div style={{position: 'absolute', top: 34, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}><div style={{display: 'flex', alignItems: 'center', gap: 12, background: 'rgba(0,0,0,0.72)', border: `3px solid ${th.acc}`, borderRadius: 999, padding: '6px 22px 6px 8px'}}>
      <div style={{width: 50, height: 50, borderRadius: 999, background: th.acc, color: '#000', fontFamily: S, fontWeight: 900, fontSize: 22, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `rotate(${Math.sin(f / 18) * 8}deg)`}}>CA</div>
      <div style={{fontFamily: S, fontWeight: 900, fontSize: 30, letterSpacing: 2, color: '#fff'}}>COUPER AI <span style={{color: th.acc}}>TECHNOLOGIES</span></div>
      <div style={{fontFamily: S, fontWeight: 700, fontSize: 24, color: '#ccc'}}>· {p.handle || 'couperai.in'}</div></div></div>
    : <div style={{position: 'absolute', top: 50, left: 50, fontFamily: S, fontWeight: 900, fontSize: 38, color: '#fff', letterSpacing: 2, textShadow: '0 3px 8px #000'}}>
      <span style={{color: th.dot}}>●</span> {p.brand || 'COUPER AI'}</div>}
  </AbsoluteFill></ThemeCtx.Provider>;
};
