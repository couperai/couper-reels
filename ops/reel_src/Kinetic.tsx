import React from 'react';
import AR from './avatar_ar.json';
import {AbsoluteFill, Sequence, Img, useCurrentFrame, useVideoConfig, spring, interpolate, Easing, staticFile} from 'remotion';

// "Kinetic Host" (22 Dec): ONE character only = Ankit's avatar exactly as drawn (waist-up, no additions),
// standing at the bottom edge like a presenter. Top half = bold kinetic motion graphics; side column = stacked karaoke words.
export type KScene = {dur: number; cap: string; say?: string; kicker?: string; title: string; hl?: string;
  kind: 'words' | 'chat' | 'icons' | 'stat' | 'compare' | 'steps' | 'cta';
  words?: string[]; chat?: {from: 'c' | 'b'; t: string}[]; icons?: {e: string; t: string}[];
  stat?: {n: number; pre?: string; suf?: string; label: string; tone: 'loss' | 'gain'};
  compare?: {l: string; v: number; tone: 'loss' | 'gain'}[]; steps?: string[];
  cta?: {kw: string; q?: string; gift?: string}; pose?: string; side?: 'l' | 'r'; twist?: boolean; amp?: number[]; say_icons?: Record<string, string>};
export type KProps = {scenes: KScene[]; palette?: number; handle?: string; presenter?: string};
export const kFrames = (p: KProps) => p.scenes.reduce((a, s) => a + Math.round(s.dur * 30), 0);

const S = "'Poppins', sans-serif";
const GREEN = '#12B76A', RED = '#B00020';
// 22 Dec user: white + light navy backgrounds
const INK = '#143A64', NAVY = '#143A64';
// 22 Dec 00:35 user: background theme = Couper AI logo (white, navy #143A64, teal #2AB2A8, light grey rings)
const TEAL = '#2AB2A8';
const PAL = [
  {a: '#FFFFFF', b: '#F2F6FA', acc: '#143A64'}, {a: '#FFFFFF', b: '#EEF7F7', acc: TEAL}, {a: '#FFFFFF', b: '#F2F6FA', acc: '#143A64'},
  {a: '#FFFFFF', b: '#EEF7F7', acc: '#1F9E95'}, {a: '#FFFFFF', b: '#F2F6FA', acc: '#143A64'}, {a: '#FFFFFF', b: '#EEF7F7', acc: TEAL}];
const pop = (f: number, d: number, fps: number, damping = 10) => spring({frame: f - d, fps, config: {damping, stiffness: 190, mass: 0.6}});
const ease = (f: number, a: number, b: number) => interpolate(f, [a, b], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});

const Bg: React.FC<{pal: typeof PAL[0]; side: 'l' | 'r'}> = ({pal, side}) => {
  const f = useCurrentFrame();
  const hx = side === 'r' ? 760 : 320;
  return <AbsoluteFill style={{background: `linear-gradient(160deg, ${pal.a} 0%, ${pal.b} 100%)`, overflow: 'hidden'}}>
    {/* drifting blobs */}
    {[0, 1, 2].map(i => <div key={i} style={{position: 'absolute', width: 620, height: 620, borderRadius: '50%', background: i === 1 ? TEAL : NAVY, opacity: i === 1 ? 0.07 : 0.035, filter: 'blur(60px)',
      left: 540 + Math.cos(f / 40 + i * 2.1) * 380 - 310, top: 700 + Math.sin(f / 33 + i * 1.7) * 520 - 310}} />)}
    {/* diagonal moving stripes */}
    <div style={{position: 'absolute', inset: -400, backgroundImage: 'repeating-linear-gradient(-30deg, rgba(20,58,100,0.025) 0 40px, transparent 40px 120px)', transform: `translateX(${(f * 2) % 139}px)`}} />
    {/* spotlight rings behind presenter */}
    <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
      {[0, 1, 2].map(i => <circle key={i} cx={hx} cy={1480} r={260 + i * 90 + Math.sin(f / 15 + i) * 8} fill="none" stroke={i === 0 ? TEAL : '#C9D4E0'} strokeOpacity={i === 0 ? 0.45 : 0.9} strokeWidth={i === 0 ? 8 : 4}
        strokeDasharray={i === 1 ? '18 22' : undefined} transform={`rotate(${f * (i % 2 ? -0.8 : 0.6)} ${hx} 1480)`} />)}
    </svg>
    {/* floating particles */}
    {Array.from({length: 14}, (_, i) => { const y = (1920 - ((f * (1.5 + (i % 4) * 0.6) + i * 160) % 2100)); return <div key={i} style={{position: 'absolute', left: (i * 211) % 1040, top: y, width: 10 + (i % 3) * 6, height: 10 + (i % 3) * 6, borderRadius: i % 2 ? 3 : '50%', background: i % 3 ? '#C9D4E0' : TEAL, opacity: 0.5, transform: `rotate(${f * 2 + i * 30}deg)`}} />; })}
  </AbsoluteFill>;
};

// avatar exactly as provided (from his character sheets, green screen removed) — nothing drawn on it.
// presenter: 'ankit' (old sheet) or a pack av_orange_full / av_orange_half / av_black_full / av_black_half.
const ALIAS: Record<string, string[]> = {happy: ['thumbs', 'neutral'], point: ['point', 'explain'], phone: ['phone', 'explain', 'point'], laptop: ['laptop', 'explain'],
  shock: ['shock', 'shrug'], sad: ['sad', 'shrug'], worry: ['sad', 'shrug'], celebrate: ['celebrate', 'thumbs'], think: ['think'], angry: ['angry'], shrug: ['shrug'], explain: ['explain'], thumbs: ['thumbs'], neutral: ['neutral']};
export const resolvePose = (pack: string, pose: string) => {
  if (!pack.startsWith('av_')) return `${pack}/${pose}`;
  const ar = AR as Record<string, number>;
  for (const c of (ALIAS[pose] || [pose, 'neutral'])) if (ar[`${pack}/${c}`]) return `${pack}/${c}`;
  return `${pack}/neutral`;
};
const Presenter: React.FC<{pose: string; side: 'l' | 'r'; amp?: number[]; pack: string}> = ({pose, side, amp, pack}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const a = amp ? (amp[Math.min(amp.length - 1, f)] || 0) : 0;
  const ent = spring({frame: f, fps, config: {damping: 14, stiffness: 140}});
  const src = resolvePose(pack, pose); const full = pack.includes('full');
  const ar = (AR as Record<string, number>)[src] || 1.58;
  if (full) {
    const h = Math.min(820, 400 * ar); const w = h / ar;
    return <>
      <div style={{position: 'absolute', bottom: 22, ...(side === 'r' ? {right: 16} : {left: 40 + Math.max(0, (420 - w) / 2)}), width: w * 0.8, height: 34, borderRadius: '50%', background: 'rgba(0,0,0,0.38)', filter: 'blur(7px)', marginLeft: w * 0.1, transform: `translateX(${side === 'r' ? -w * 0.1 : w * 0.1}px)`}} />
      <Img src={staticFile(`${src}.png`)} style={{position: 'absolute', bottom: 34, ...(side === 'r' ? {right: 16} : {left: 40 + Math.max(0, (420 - w) / 2)}), width: w, height: h,
        transform: `translateY(${(1 - ent) * 80 - a * 2}px)`, filter: 'drop-shadow(0 16px 24px rgba(0,0,0,0.4))'}} />
    </>;
  }
  const w = 640;
  return <div style={{position: 'absolute', bottom: -14, ...(side === 'r' ? {right: -50} : {left: -50}), width: w, height: 1020, display: 'flex', alignItems: 'flex-end',
    transform: `translateY(${(1 - ent) * 90 - a * 2}px)`, filter: 'drop-shadow(0 20px 30px rgba(0,0,0,0.45))'}}>
    <Img src={staticFile(`${src}.png`)} style={{width: w, height: 'auto', maxHeight: 1020, objectFit: 'contain', objectPosition: 'bottom'}} />
  </div>;
};

// stacked karaoke words in the free column beside the presenter
// 22 Dec user: show an icon for what is being said. Spec can add scene "say_icons": {"word": "emoji"}.
const KW: [RegExp, string][] = [[/call|कॉल|फ़ोन|फोन|phone|ringing|बज/i, '📞'], [/whatsapp|व्हाट्स|message|मैसेज|msg|chat/i, '💬'], [/रात|night|12|सो\s?ग|नींद|sleep/i, '🌙'],
  [/₹|rent|रेंट|पैसा|पैसे|payment|पेमेंट|fees|फ़ीस|कमाई|commission|लाख|हज़ार|price|रेट|rate/i, '💰'], [/book|बुक|visit|विज़िट|appointment|slot|date/i, '📅'],
  [/student|स्टूडेंट|बच्च|parents|पैरेंट/i, '🎓'], [/photo|फ़ोटो|फोटो/i, '📸'], [/location|लोकेशन|address|map/i, '📍'], [/time|टाइम|मिनट|minute|घंटे|second|सेकंड|देर|late/i, '⏰'],
  [/customer|ग्राहक|client|क्लाइंट|लोग|party|पार्टी|dealer|डीलर/i, '🧑‍🤝‍🧑'], [/order|ऑर्डर|stock|स्टॉक|maal|माल/i, '📦'], [/bill|बिल|invoice|receipt/i, '🧾'], [/school|स्कूल|class|क्लास|teacher|टीचर/i, '🏫'],
  [/hotel|होटल|room|रूम|pg|पीजी|hostel/i, '🏠'], [/doctor|clinic|क्लिनिक|patient|मरीज़/i, '🩺'], [/reminder|रिमाइंडर|याद/i, '🔔'], [/गया|गई|lost|खो|दूसरे|competitor/i, '💨'],
  [/couper|कूपर|ai|एआई|system|सिस्टम|automatic|अपने\s?आप/i, '🤖'], [/report|list|लिस्ट|summary|dashboard/i, '📊'], [/follow|फ़ॉलो|share|शेयर|comment|कमेंट/i, '❤️'], [/job|जॉब|sales|सेल्स|salary|सैलरी/i, '💼'], [/audit|ऑडिट|free|फ़्री/i, '🎁']];
export const iconFor = (w: string, extra?: Record<string, string>) => { if (extra) for (const k of Object.keys(extra)) if (w.toLowerCase().includes(k.toLowerCase())) return extra[k]; for (const [r, e] of KW) if (r.test(w)) return e; return null; };
const SideCap: React.FC<{text: string; frames: number; side: 'l' | 'r'; acc: string; icons?: Record<string, string>}> = ({text, frames, side, acc, icons}) => {
  const f = useCurrentFrame();
  const raw = text.split(/\s+/).filter(Boolean);
  const tone = raw.map(w => (w.startsWith('*') ? GREEN : w.startsWith('~') ? '#FF4D5E' : null));
  const words = raw.map(w => w.replace(/^[*~]/, ''));
  const total = words.reduce((a, w) => a + w.length + 2, 0); let acc2 = 0;
  const times = words.map(w => { const t = (acc2 / total) * frames * 0.95; acc2 += w.length + 2; return t; });
  let cur = 0; times.forEach((t, i) => { if (f >= t) cur = i; });
  const start = Math.floor(cur / 3) * 3; const shown = words.slice(start, start + 3);
  // latest spoken word that has an icon (stays up until the next one)
  let ic: string | null = null, icAt = 0; for (let k = 0; k <= cur; k++) { const e = iconFor(words[k], icons); if (e) { ic = e; icAt = times[k]; } }
  const ip = ic ? spring({frame: f - icAt, fps: 30, config: {damping: 8, stiffness: 180}}) : 0;
  return <>
  {ic && <div style={{position: 'absolute', top: 1010, ...(side === 'r' ? {left: 60} : {right: 60}), width: 150, height: 150, borderRadius: '50%', background: '#fff', border: `6px solid ${TEAL}`,
    boxShadow: '0 12px 30px rgba(20,58,100,0.22)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 88,
    transform: `scale(${ip}) rotate(${(1 - ip) * -30 + Math.sin(f / 9) * 4}deg) translateY(${Math.sin(f / 12) * 6}px)`}}>{ic}</div>}
  <div style={{position: 'absolute', top: 1180, ...(side === 'r' ? {left: 40} : {right: 40}), width: 470, display: 'flex', flexDirection: 'column', alignItems: side === 'r' ? 'flex-start' : 'flex-end', gap: 10}}>
    {shown.map((w, j) => { const i = start + j; const on = i === cur; const vis = i <= cur; const p = ease(f, times[i], times[i] + 5);
      return <div key={i} style={{fontFamily: S, fontWeight: 900, fontSize: 82, lineHeight: 1.05, color: tone[i] ? '#fff' : on ? '#fff' : INK, opacity: vis ? 1 : 0,
        background: tone[i] ? tone[i]! : on ? acc : 'rgba(255,255,255,0.92)', padding: '4px 22px', borderRadius: 18, transform: `translateX(${(1 - p) * (side === 'r' ? 40 : -40)}px) scale(${on ? 1.06 : 1}) rotate(${on ? (side === 'r' ? -2 : 2) : 0}deg)`,
        boxShadow: on ? '0 8px 0 rgba(11,31,58,0.25)' : '0 4px 14px rgba(11,31,58,0.12)', maxWidth: 470, wordBreak: 'break-word'}}>{w}</div>; })}
  </div></>;
};

const Graphic: React.FC<{s: KScene; acc: string; first?: boolean}> = ({s, acc, first}) => {
  const f = useCurrentFrame() + (first ? 45 : 0); // scene 1: graphic fully built on frame 0 (hook, skip-rate fix)
  const {fps} = useVideoConfig();
  const box: React.CSSProperties = {position: 'absolute', left: 50, right: 50, top: 505, height: 415};
  if (s.kind === 'words') return <div style={{...box, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', alignContent: 'center', gap: '14px 22px'}}>
    {(s.words || []).map((w, i) => { const p = pop(f, 6 + i * 6, fps, 9); return <div key={i} style={{fontFamily: S, fontWeight: 900, fontSize: 96, color: i % 2 ? acc : INK,
      transform: `translateY(${(1 - p) * 140}px) scale(${0.4 + p * 0.6}) rotate(${(1 - p) * (i % 2 ? 12 : -12)}deg)`, opacity: Math.min(1, p * 2), textShadow: '0 6px 0 rgba(17,54,96,0.15)'}}>{w}</div>; })}</div>;
  if (s.kind === 'chat') return <div style={{...box, display: 'flex', justifyContent: 'center'}}>
    <div style={{width: 560, height: 415, borderRadius: 50, background: '#ECE5DD', border: '14px solid #111', overflow: 'hidden', transform: `translateY(${(1 - pop(f, 2, fps, 12)) * 300}px) rotate(${-3 + Math.sin(f / 30) * 1}deg)`, boxShadow: '0 30px 60px rgba(0,0,0,0.4)'}}>
      <div style={{background: '#075E54', color: '#fff', fontFamily: S, fontWeight: 800, fontSize: 30, padding: '16px 26px'}}>💬 WhatsApp</div>
      <div style={{padding: 20, display: 'flex', flexDirection: 'column', gap: 14}}>
        {(s.chat || []).map((m, i) => { const p = pop(f, 10 + i * 14, fps, 9); return <div key={i} style={{alignSelf: m.from === 'c' ? 'flex-start' : 'flex-end', maxWidth: 420, transform: `scale(${p})`, transformOrigin: m.from === 'c' ? 'left' : 'right',
          background: m.from === 'c' ? '#fff' : '#DCF8C6', borderRadius: 22, padding: '12px 20px', fontFamily: S, fontWeight: 700, fontSize: 32, color: '#111', boxShadow: '0 4px 0 rgba(0,0,0,0.12)'}}>{m.t}</div>; })}
      </div></div></div>;
  if (s.kind === 'icons') { const ic = s.icons || []; return <div style={{...box, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 26, flexWrap: 'wrap'}}>
    {ic.map((x, i) => { const p = pop(f, 6 + i * 9, fps, 8); return <div key={i} style={{width: 280, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 12, transform: `scale(${p}) translateY(${Math.sin((f - i * 8) / 10) * 6}px)`}}>
      <div style={{width: 190, height: 190, borderRadius: 52, background: '#fff', border: '3px solid #D5DEEC', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 110, boxShadow: `0 12px 0 ${acc}`, transform: `rotate(${(i % 2 ? 6 : -6)}deg)`}}>{x.e}</div>
      <div style={{fontFamily: S, fontWeight: 900, fontSize: 36, color: INK, textAlign: 'center', lineHeight: 1.1}}>{x.t}</div></div>; })}</div>; }
  if (s.kind === 'stat' && s.stat) { const st = s.stat; const p = ease(f, 8, 40); const c = st.tone === 'gain' ? GREEN : RED; const n = Math.round(st.n * p);
    const R = 210, C = 2 * Math.PI * R;
    return <div style={{...box, display: 'flex', justifyContent: 'center', alignItems: 'center'}}>
      <svg width={520} height={520} style={{position: 'absolute', transform: 'scale(0.8)'}}><circle cx={260} cy={260} r={R} fill="rgba(255,255,255,0.85)" stroke="rgba(17,54,96,0.12)" strokeWidth={26} />
        <circle cx={260} cy={260} r={R} fill="none" stroke={c} strokeWidth={26} strokeLinecap="round" strokeDasharray={C} strokeDashoffset={C * (1 - p)} transform="rotate(-90 260 260)" /></svg>
      <div style={{textAlign: 'center', transform: `scale(${pop(f, 4, fps, 8) * (1 + 0.08 * Math.max(0, 1 - Math.abs(f - 42) / 6))})`}}>
        <div style={{fontFamily: S, fontWeight: 900, fontSize: 78, color: INK, lineHeight: 1}}>{st.pre || ''}{n.toLocaleString('en-IN')}<span style={{color: c}}>{st.suf || ''}</span></div>
        <div style={{fontFamily: S, fontWeight: 800, fontSize: 30, color: INK, maxWidth: 300, margin: '8px auto 0'}}>{st.label}</div></div></div>; }
  if (s.kind === 'compare') { const b = s.compare || []; const mx = Math.max(...b.map(x => x.v));
    return <div style={{...box, display: 'flex', alignItems: 'flex-end', justifyContent: 'center', gap: 90, paddingBottom: 10}}>
      {b.map((x, i) => { const p = ease(f, 8 + i * 14, 30 + i * 14); const c = x.tone === 'gain' ? GREEN : RED;
        return <div key={i} style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10}}>
          <div style={{fontFamily: S, fontWeight: 900, fontSize: 80, color: x.tone === 'gain' ? GREEN : RED}}>{Math.round(x.v * p)}</div>
          <div style={{width: 210, height: 30 + (x.v / mx) * 170 * p, background: c, borderRadius: '24px 24px 6px 6px', border: '6px solid #fff', boxShadow: '0 10px 24px rgba(11,31,58,0.18)'}} />
          <div style={{fontFamily: S, fontWeight: 900, fontSize: 40, color: INK}}>{x.l}</div></div>; })}</div>; }
  if (s.kind === 'steps') { const st = s.steps || [];
    return <div style={{...box, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 22}}>
      {st.map((t, i) => { const p = pop(f, 6 + i * 12, fps, 11); return <div key={i} style={{display: 'flex', alignItems: 'center', gap: 22, transform: `translateX(${(1 - p) * (i % 2 ? 700 : -700)}px)`}}>
        <div style={{width: 92, height: 92, borderRadius: '50%', background: acc, color: '#fff', fontFamily: S, fontWeight: 900, fontSize: 50, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0}}>{i + 1}</div>
        <div style={{flex: 1, background: '#fff', border: '3px solid #D5DEEC', boxShadow: '0 6px 16px rgba(11,31,58,0.1)', borderRadius: 26, padding: '18px 28px', fontFamily: S, fontWeight: 800, fontSize: 42, color: INK}}>{t}</div></div>; })}</div>; }
  return null;
};

const Scene: React.FC<{s: KScene; i: number; n: number; p: KProps}> = ({s, i, n, p}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const N = Math.round(s.dur * 30);
  const pal = PAL[((p.palette || 0) + i) % PAL.length]; const acc = pal.acc;
  const side: 'l' | 'r' = 'r'; // 23 Dec: avatar always bottom-right corner
  const tIn = i === 0 ? 1 : pop(f, 0, fps, 12);
  const title = s.hl ? s.title.split(s.hl) : [s.title];
  const tr = i % 3;
  const shk = (s.twist && f < 14) || (i === 0 && f < 9) ? Math.sin(f * 2.7) * (14 - Math.min(f, 13)) * 1.4 : 0;
  return <AbsoluteFill style={{transform: `translate(${shk}px, ${shk * -0.6}px) rotate(${shk * 0.04}deg)`}}>
    <Bg pal={pal} side={side} />
    {s.kicker && <div style={{position: 'absolute', top: 250, left: 0, right: 0, textAlign: 'center'}}><span style={{display: 'inline-block', background: acc, color: '#fff', fontFamily: S, fontWeight: 900, fontSize: 32, letterSpacing: 4, padding: '6px 22px', borderRadius: 10,
      transform: `scaleX(${i === 0 ? 1 : ease(f, 2, 10)})`}}>{s.kicker}</span></div>}
    <div style={{position: 'absolute', top: 320, left: 40, right: 40, textAlign: 'center', fontFamily: S, fontWeight: 900, fontSize: 80, lineHeight: 1.05, color: INK, textShadow: '0 6px 0 rgba(17,54,96,0.12)',
      transform: `translateY(${(1 - tIn) * -120}px) scale(${0.7 + tIn * 0.3})`, opacity: tIn}}>{title[0]}{s.hl && <span style={{color: TEAL}}>{s.hl}</span>}{title[1] || ''}</div>
    {s.kind !== 'cta' && <Graphic s={s} acc={acc} first={i === 0} />}
    {s.kind === 'cta' && s.cta && <div style={{position: 'absolute', top: 520, left: 30, right: 470, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 20}}>
      <div style={{transform: `scale(${pop(f, 4, fps, 8)}) rotate(-2deg)`, background: '#fff', border: '4px solid #D5DEEC', borderRadius: 34, padding: '20px 40px', textAlign: 'center', boxShadow: `0 14px 0 ${acc}`}}>
        <div style={{fontFamily: S, fontWeight: 800, fontSize: 44, color: '#111'}}>Comment करो 👇</div>
        <div style={{fontFamily: S, fontWeight: 900, fontSize: Math.min(120, Math.floor(540 / (s.cta.kw.length * 0.66))), color: GREEN, lineHeight: 1.05}}>{s.cta.kw}</div>
        <div style={{fontFamily: S, fontWeight: 800, fontSize: 38, color: '#111'}}>+ अपना शहर</div></div>
      <div style={{display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: 12}}>{['❤️ Like', '💬 Comment', '🔁 Share', '➕ Follow'].map((b, k) =>
        <div key={k} style={{transform: `scale(${pop(f, 18 + k * 7, fps, 7)}) translateY(${Math.sin((f - k * 6) / 5) * 6}px)`, background: k === 3 ? acc : '#fff', color: k === 3 ? '#fff' : INK, border: '3px solid #D5DEEC', borderRadius: 999, padding: '10px 22px', fontFamily: S, fontWeight: 900, fontSize: 34}}>{b}</div>)}</div>
      {s.cta.gift && <div style={{transform: `scale(${pop(f, 40, fps, 7) * (1 + Math.sin(f / 6) * 0.025)})`, background: GREEN, color: '#fff', borderRadius: 24, padding: '14px 24px', fontFamily: S, fontWeight: 900, fontSize: 36, textAlign: 'center', lineHeight: 1.2, border: '4px solid #fff'}}>🎁 {s.cta.gift}</div>}
      {s.cta.q && <div style={{transform: `scale(${pop(f, 52, fps, 7)})`, fontFamily: S, fontWeight: 900, fontSize: 40, color: NAVY, textAlign: 'center'}}>💬 {s.cta.q}</div>}
    </div>}
    <Presenter pose={s.pose || 'happy'} side={side} amp={s.amp} pack={p.presenter || 'ankit'} />
    {s.kind !== 'cta' && <SideCap text={s.cap} frames={N} side={side} acc={acc} icons={s.say_icons} />}
    {s.twist && f < 40 && <div style={{position: 'absolute', top: 190, left: 0, right: 0, textAlign: 'center', zIndex: 5}}><span style={{display: 'inline-block', background: '#E63946', color: '#fff', fontFamily: S, fontWeight: 900, fontSize: 64, padding: '8px 34px', borderRadius: 16, border: '6px solid #fff',
      transform: `scale(${pop(f, 0, fps, 6) * (f > 30 ? interpolate(f, [30, 40], [1, 0], {extrapolateRight: 'clamp'}) : 1)}) rotate(-6deg)`, boxShadow: '0 10px 0 #9B1C24'}}>😳 TWIST!</span></div>}
    {s.twist && f < 6 && <AbsoluteFill style={{background: '#fff', opacity: interpolate(f, [0, 6], [0.7, 0])}} />}
    {/* transitions: circle-from-presenter / diagonal bars / punch flash */}
    {i > 0 && tr === 0 && f < 10 && <AbsoluteFill style={{background: acc, clipPath: `circle(${interpolate(f, [0, 10], [150, 0])}% at ${side === 'r' ? 70 : 30}% 78%)`}} />}
    {i > 0 && tr === 1 && f < 12 && [0, 1, 2, 3].map(k => <div key={k} style={{position: 'absolute', left: -200, right: -200, top: k * 520 - 200, height: 520, background: k % 2 ? acc : NAVY, transform: `skewY(-12deg) translateX(${interpolate(f, [k, 10 + k], [0, k % 2 ? 140 : -140], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}%)`}} />)}
    {i > 0 && tr === 2 && f < 6 && <AbsoluteFill style={{background: NAVY, opacity: interpolate(f, [0, 6], [0.9, 0])}} />}
  </AbsoluteFill>;
};

export const Kinetic: React.FC<KProps> = (p) => {
  const f = useCurrentFrame(); const total = kFrames(p); let at = 0;
  const acc = PAL[(p.palette || 0) % PAL.length].acc;
  return <AbsoluteFill style={{background: '#000'}}>
    {p.scenes.map((s, i) => { const d = Math.round(s.dur * 30); const el = <Sequence key={i} from={at} durationInFrames={d}><Scene s={s} i={i} n={p.scenes.length} p={p} /></Sequence>; at += d; return el; })}
    <div style={{position: 'absolute', top: 0, left: 0, height: 12, width: `${(f / total) * 100}%`, background: acc}} />
    <div style={{position: 'absolute', top: 40, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}><div style={{display: 'flex', alignItems: 'center', gap: 12, background: '#fff', border: '3px solid #113660', borderRadius: 999, boxShadow: '0 6px 18px rgba(11,31,58,0.15)', padding: '6px 24px 6px 8px'}}>
      <Img src={staticFile('couper_mark.png')} style={{height: 54, width: 'auto'}} />
      <div style={{fontFamily: S, fontWeight: 900, fontSize: 30, letterSpacing: 2, color: NAVY}}>COUPER <span style={{color: TEAL}}>AI</span> TECHNOLOGIES</div>
      <div style={{fontFamily: S, fontWeight: 700, fontSize: 24, color: '#5B6B82'}}>· {p.handle || '@couper_ai_in'}</div></div></div>
  </AbsoluteFill>;
};

// 22 Dec: designed reel cover (thumbnail). Key content kept inside the 4:5 grid crop (y 285–1635).
export type KThumbProps = {presenter?: string; pose?: string; l1: string; l2?: string; badge?: string; tone?: 'loss' | 'gain'; emoji?: string};
export const KThumb: React.FC<KThumbProps> = (p) => {
  const pack = p.presenter || 'av_orange_full'; const src = resolvePose(pack, p.pose || 'shock');
  const ar = (AR as Record<string, number>)[src] || 1.58; const full = pack.includes('full');
  const w = full ? Math.min(820 / ar, 500) : Math.min(860 / ar, 560); const h = w * ar;
  const bc = p.tone === 'gain' ? GREEN : RED;
  return <AbsoluteFill style={{background: 'linear-gradient(180deg, #FFFFFF 0%, #EEF4FA 100%)', overflow: 'hidden'}}>
    <svg width={1080} height={1920} style={{position: 'absolute'}}>
      {[0, 1, 2].map(i => <circle key={i} cx={800} cy={1250} r={300 + i * 110} fill="none" stroke={i === 0 ? TEAL : '#C9D4E0'} strokeWidth={i === 0 ? 10 : 5} strokeDasharray={i === 1 ? '20 22' : undefined} opacity={i === 0 ? 0.55 : 0.9} />)}
      <path d="M-40 1700 Q 540 1560 1120 1720 L1120 1960 L-40 1960 Z" fill="#143A64" opacity={0.06} />
    </svg>
    <div style={{position: 'absolute', top: 300, left: 50, display: 'flex', alignItems: 'center', gap: 12, background: '#fff', border: '3px solid #143A64', borderRadius: 999, padding: '6px 22px 6px 12px', boxShadow: '0 6px 18px rgba(11,31,58,0.15)'}}>
      <Img src={staticFile('couper_mark.png')} style={{height: 50, width: 'auto'}} />
      <div style={{fontFamily: S, fontWeight: 900, fontSize: 28, letterSpacing: 2, color: NAVY}}>COUPER <span style={{color: TEAL}}>AI</span></div></div>
    <div style={{position: 'absolute', top: 400, left: 50, right: 50, fontFamily: S, fontWeight: 900, lineHeight: 1.02}}>
      <div style={{fontSize: 122, color: NAVY, textShadow: '0 8px 0 rgba(20,58,100,0.12)'}}>{p.l1}</div>
      {p.l2 && <div style={{display: 'inline-block', marginTop: 14, fontSize: 118, color: '#fff', background: TEAL, padding: '4px 26px', borderRadius: 22, transform: 'rotate(-2deg)', boxShadow: '0 10px 0 #143A64'}}>{p.l2}</div>}
    </div>
    {p.badge && <div style={{position: 'absolute', top: 960, left: 40, maxWidth: 400, background: bc, color: '#fff', fontFamily: S, fontWeight: 900, fontSize: 64, lineHeight: 1.1, padding: '16px 30px', borderRadius: 26, transform: 'rotate(-3deg)', border: '6px solid #fff', boxShadow: '0 14px 30px rgba(0,0,0,0.25)'}}>{p.badge}</div>}
    {p.emoji && <div style={{position: 'absolute', top: 1220, left: 110, width: 210, height: 210, borderRadius: '50%', background: '#fff', border: `8px solid ${TEAL}`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 130, boxShadow: '0 16px 36px rgba(20,58,100,0.22)'}}>{p.emoji}</div>}
    <Img src={staticFile(`${src}.png`)} style={{position: 'absolute', bottom: full ? 280 : 285, right: full ? 30 : -40, width: w, height: h, filter: 'drop-shadow(0 22px 34px rgba(0,0,0,0.35))'}} />
  </AbsoluteFill>;
};
