import React from 'react';
import AR from './avatar_ar.json';
import {AbsoluteFill, Sequence, Img, useCurrentFrame, useVideoConfig, spring, interpolate, Easing, staticFile, continueRender, delayRender} from 'remotion';

// "Desk" (23 Dec 15:32, Ankit): same format as the Ayush explainer — deep navy, Anton headings, app-like panels,
// Roman Hinglish captions with the spoken word in teal. Avatar ONLY in the opening scene.
type Row = {t: string; s?: string; tag?: string; tone?: 'gain' | 'loss' | 'warm' | 'info'; e?: string};
export type DScene = {dur: number; kind: 'hook' | 'chat' | 'call' | 'slots' | 'rows' | 'pay' | 'review' | 'dash' | 'hub' | 'big' | 'end'; sub?: string; extra?: string; cap: string; amp?: number[]; twist?: boolean;
  h1?: string; h2?: string; clock?: string; badge?: string; pose?: string; stamp?: string; chips?: Row[];
  who?: string; msgs?: {from: 'c' | 'b'; t: string}[]; rows?: Row[]; slots?: string[]; taken?: number[]; pick?: number; ok?: string;
  amt?: string; note?: string; tiles?: {l: string; n: number; pre?: string; tone?: string}[]; bars?: number[]; kw?: string; foot?: string};
export type DProps = {scenes: DScene[]; presenter?: string};
export const dFrames = (p: DProps) => Math.max(1, p.scenes.reduce((a, s) => a + Math.round(s.dur * 30), 0));

const P = "'Poppins', sans-serif", A = "'AntonD', 'Poppins', sans-serif";
const TEAL = '#5EEAD4', BLUE = '#4AA8FF', GREEN = '#16A34A', RED = '#B91C1C', AMB = '#F59E0B', PANEL = '#0D1B3D', LINE = '#2A4685';
if (typeof document !== 'undefined') { const h = delayRender('anton'); const ff = new FontFace('AntonD', `url(${staticFile('fonts/anton.woff2')})`);
  const fx = new FontFace('AntonD', `url(${staticFile('fonts/anton-ext.woff2')})`, {unicodeRange: 'U+20A0-20C0'}); fx.load().then(x => (document.fonts as any).add(x)).catch(() => {});
  ff.load().then(x => { (document.fonts as any).add(x); continueRender(h); }).catch(() => continueRender(h)); }
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const pop = (f: number, d: number, damping = 12) => spring({frame: f - d, fps: 30, config: {damping, stiffness: 180, mass: 0.6}});
const ease = (f: number, a: number, b: number) => interpolate(f, [a, b], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
const tone = (t?: string) => t === 'gain' ? GREEN : t === 'loss' ? RED : t === 'warm' ? '#C2410C' : '#2563EB';

const Bg: React.FC = () => { const f = useCurrentFrame();
  return <AbsoluteFill style={{background: 'linear-gradient(170deg, #071538 0%, #040C22 55%, #050F2B 100%)', overflow: 'hidden'}}>
    <div style={{position: 'absolute', width: 1200, height: 1200, borderRadius: '50%', left: -60 + Math.sin(f / 60) * 260, top: 420 + Math.cos(f / 75) * 220, background: 'radial-gradient(circle, rgba(37,99,235,.42), transparent 65%)'}} />
    <svg width={1080} height={1920} style={{position: 'absolute'}}>{[...Array(7)].map((_, i) => { const x = ((i * 260 + f * 1.3) % 1820) - 420; return <polygon key={i} points={`${x + 700},0 ${x + 700 + (i % 2 ? 26 : 96)},0 ${x + (i % 2 ? 26 : 96)},1920 ${x},1920`} fill={i % 2 ? '#14B8A6' : '#3B82F6'} opacity={i % 2 ? 0.1 : 0.12} />; })}
      {[...Array(34)].map((_, i) => <circle key={`d${i}`} cx={(i * 197) % 1080} cy={1920 - ((i * 331 + f * (0.8 + (i % 5) * 0.35)) % 1960)} r={2 + (i % 3)} fill="#7CC4FF" opacity={0.25 + 0.25 * Math.sin(f / 12 + i)} />)}</svg>
  </AbsoluteFill>; };

const Head: React.FC<{s: DScene; f: number}> = ({s, f}) => <>
  {s.clock && <div style={{position: 'absolute', top: 215, right: 60, fontFamily: A, fontSize: 92, color: AMB, opacity: ease(f, 0, 6), transform: `translateX(${(1 - pop(f, 0)) * 120}px)`}}>{s.clock}</div>}
  <div style={{position: 'absolute', top: 215, left: 60, right: 60, fontFamily: A, textTransform: 'uppercase', lineHeight: 1.16}}>
    <div style={{fontSize: 92, color: '#fff', opacity: ease(f, 0, 5), transform: `translateX(${(1 - ease(f, 0, 9)) * -90}px)`}}>{s.h1}</div>
    <div style={{fontSize: 108, color: BLUE, whiteSpace: 'nowrap', opacity: ease(f, 5, 11), transform: `translateX(${(1 - ease(f, 5, 15)) * -90}px)`}}>{s.h2}</div>
  </div></>;
const Panel: React.FC<{f: number; top?: number; h?: number; title?: string; right?: React.ReactNode; children?: React.ReactNode}> = ({f, top = 500, h = 880, title, right, children}) =>
  <div style={{position: 'absolute', left: 60, right: 60, top, height: h, background: PANEL, border: `3px solid ${LINE}`, borderRadius: 40, overflow: 'hidden', boxShadow: '0 30px 80px rgba(0,0,0,.5)', opacity: ease(f, 2, 8),
    transform: `perspective(1600px) translateY(${(1 - pop(f, 2)) * 160 + Math.sin(f / 26) * 5}px) rotateX(${(1 - ease(f, 2, 16)) * 16}deg)`}}>
    {title && <div style={{height: 104, padding: '0 38px', display: 'flex', alignItems: 'center', justifyContent: 'space-between', background: '#122554', fontFamily: P, fontWeight: 700, fontSize: 38, color: '#fff'}}><span>{title}</span><span style={{fontSize: 30, color: TEAL}}>{right}</span></div>}
    {children}</div>;
const Ok: React.FC<{f: number; d: number; t?: string}> = ({f, d, t}) => t ? <div style={{display: 'inline-block', background: GREEN, color: '#fff', fontFamily: P, fontWeight: 800, fontSize: 46, padding: '18px 38px', borderRadius: 20, transform: `scale(${pop(f, d, 8)})`, boxShadow: '0 0 50px rgba(34,197,94,.55)'}}>✓ {t}</div> : null;

const Body: React.FC<{s: DScene; f: number; n: number; pack: string}> = ({s, f, n, pack}) => {
  const at = (x: number) => Math.round(n * x);
  if (s.kind === 'hook') { const src = `${pack}/${s.pose || 'shock'}`; const ar = (AR as Record<string, number>)[src] || 2.1; const h = 860, w = h / ar; const g = f + 30;
    return <>
      <div style={{position: 'absolute', top: 200, left: 40, right: 40, textAlign: 'center', fontFamily: A, textTransform: 'uppercase', lineHeight: 1.12, transform: `scale(${1 + 0.05 * Math.exp(-f / 5)})`}}>
        <div style={{fontSize: Math.min(150, 2150 / (s.h1 || ' ').length), color: '#fff'}}>{s.h1}</div><div style={{fontSize: Math.min(125, 2150 / (s.h2 || ' ').length), color: BLUE}}>{s.h2}</div></div>
      <Img src={staticFile(`${src}.png`)} style={{position: 'absolute', zIndex: 2, left: 540 - w / 2, top: 510, width: w, height: h, transform: `translateY(${-((s.amp || [])[f] || 0) * 5}px) scale(${1 + f * 0.0002})`, transformOrigin: 'bottom', filter: 'drop-shadow(0 30px 40px rgba(0,0,0,.6))'}} />
      {(s.chips || []).map((c, i) => { const left = i % 2 === 0; const row = Math.floor(i / 2); return <div key={i} style={{position: 'absolute', top: 560 + row * 205, [left ? 'left' : 'right']: 44, width: 232, background: '#fff', borderRadius: 26, padding: '14px 8px', textAlign: 'center', fontFamily: P, fontWeight: 800, fontSize: 31, color: '#0B1F45', boxShadow: '0 16px 36px rgba(0,0,0,.45)',
        transform: `translateY(${Math.sin(g / 11 + i) * 7}px) rotate(${left ? -3 : 3}deg) scale(${i < 2 ? 1 : pop(f, 4 + i * 4, 9)})`}}><div style={{fontSize: 64, lineHeight: 1.15}}>{c.e}</div>{c.t}</div>; })}
      {s.stamp && <div style={{position: 'absolute', top: 1386, left: 0, right: 0, textAlign: 'center', transform: `scale(${f < at(.5) ? 0 : 1 + 1.1 * (1 - ease(f, at(.5), at(.5) + 6))}) rotate(-2deg)`}}><span style={{background: RED, color: '#fff', fontFamily: A, fontSize: 84, padding: '6px 40px'}}>{s.stamp}</span></div>}
    </>; }
  if (s.kind === 'chat') return <Panel f={f} title={s.who} right="● online"><div style={{padding: 38, display: 'flex', flexDirection: 'column', gap: 28}}>
    {(s.msgs || []).map((m, i, a) => { const d = i === 0 ? 3 : at(0.12 + 0.62 * i / a.length); if (f < d) return null; const len = m.from === 'b' ? Math.floor((f - d) * 2.6) : 999;
      return <div key={i} style={{alignSelf: m.from === 'c' ? 'flex-start' : 'flex-end', maxWidth: 740, background: m.from === 'c' ? '#fff' : '#0F9F8F', color: m.from === 'c' ? '#0B1F45' : '#fff', fontFamily: P, fontWeight: 600, fontSize: 45, lineHeight: 1.35, padding: '24px 34px', borderRadius: 32, [m.from === 'c' ? 'borderBottomLeftRadius' : 'borderBottomRightRadius']: 6, transform: `scale(${pop(f, d)})`, transformOrigin: m.from === 'c' ? 'left bottom' : 'right bottom'}}>{m.t.slice(0, len)}{len < m.t.length ? '▍' : ''}</div>; })}
    <div style={{alignSelf: 'center'}}><Ok f={f} d={at(.74)} t={s.ok} /></div></div></Panel>;
  if (s.kind === 'call') return <Panel f={f} title={s.who} right={`00:${String(4 + Math.floor(f / 30)).padStart(2, '0')}`}>
    <div style={{position: 'relative', height: 290, display: 'flex', justifyContent: 'center', alignItems: 'center'}}>{[0, 1, 2].map(i => { const q = ((f + i * 15) % 45) / 45; return <div key={i} style={{position: 'absolute', width: 170, height: 170, borderRadius: '50%', border: `5px solid ${TEAL}`, transform: `scale(${1 + q * 1.1})`, opacity: 1 - q}} />; })}
      <div style={{width: 176, height: 176, borderRadius: '50%', background: GREEN, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 92, transform: `rotate(${Math.sin(f * 0.9) * (f < 24 ? 14 : 2)}deg)`}}>📞</div></div>
    <div style={{height: 110, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 9}}>{[...Array(38)].map((_, i) => <div key={i} style={{width: 11, borderRadius: 8, background: i % 3 ? TEAL : BLUE, height: 14 + 88 * Math.abs(Math.sin(f / 5 + i * 0.9)) * (0.25 + ((s.amp || [])[f] || 0.4))}} />)}</div>
    <div style={{padding: '20px 40px', display: 'flex', flexDirection: 'column', gap: 20}}>{(s.msgs || []).map((m, i) => <div key={i} style={{fontFamily: P, fontWeight: 600, fontSize: 42, color: m.from === 'b' ? TEAL : '#fff', opacity: ease(f, at(.12 + i * .22), at(.12 + i * .22) + 8), transform: `translateX(${(1 - ease(f, at(.12 + i * .22), at(.12 + i * .22) + 10)) * 60}px)`}}><b>{m.from === 'b' ? 'Ankita: ' : 'Customer: '}</b>{m.t}</div>)}
      <div style={{alignSelf: 'center', marginTop: 8}}><Ok f={f} d={at(.72)} t={s.ok} /></div></div></Panel>;
  if (s.kind === 'slots') { const k = at(.55); const hit = f >= k; return <Panel f={f} title={s.who || 'Slot chuniye'} right="Kal">
    <div style={{display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: 24, padding: 38}}>{(s.slots || []).map((t, i) => { const tk = (s.taken || []).includes(i), pk = i === s.pick && hit; return <div key={i} style={{height: 122, borderRadius: 22, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: P, fontWeight: 800, fontSize: 42, background: pk ? GREEN : tk ? '#1B2F63' : '#fff', color: pk ? '#fff' : tk ? '#6F86BC' : '#0B1F45', textDecoration: tk ? 'line-through' : 'none', transform: `scale(${pop(f, 4 + i * 2) * (pk ? 1 + .08 * Math.exp(-(f - k) / 5) : 1)})`}}>{t}</div>; })}</div>
    <div style={{position: 'absolute', fontSize: 110, left: interpolate(f, [at(.25), k], [820, 80 + ((s.pick || 0) % 3) * 310 + 130], {...cl, easing: Easing.inOut(Easing.cubic)}), top: interpolate(f, [at(.25), k], [760, 210 + Math.floor((s.pick || 0) / 3) * 146], {...cl, easing: Easing.inOut(Easing.cubic)}), transform: `scale(${hit && f < k + 5 ? .8 : 1})`}}>👆</div>
    <div style={{position: 'absolute', bottom: 60, left: 0, right: 0, textAlign: 'center'}}><Ok f={f} d={k + 6} t={s.ok} /></div></Panel>; }
  if (s.kind === 'rows') return <Panel f={f} title={s.who} right={s.note}><div style={{padding: 34, display: 'flex', flexDirection: 'column', gap: 24}}>{(s.rows || []).map((r, i) => { const d = 5 + i * 6, k = at(.35 + i * .13); return <div key={i} style={{display: 'flex', alignItems: 'center', gap: 26, background: '#142A5E', border: `3px solid ${f >= k ? tone(r.tone) : LINE}`, borderRadius: 28, padding: '22px 28px', opacity: ease(f, d, d + 6), transform: `translateX(${(1 - pop(f, d)) * (i % 2 ? 300 : -300)}px)`}}>
      <div style={{fontSize: 62}}>{r.e}</div><div style={{flex: 1, fontFamily: P, color: '#fff'}}><div style={{fontWeight: 800, fontSize: 42}}>{r.t}</div><div style={{fontWeight: 500, fontSize: 31, color: '#A9BEEA'}}>{r.s}</div></div>
      <div style={{background: tone(r.tone), color: '#fff', fontFamily: P, fontWeight: 800, fontSize: 33, padding: '12px 24px', borderRadius: 16, transform: `scale(${pop(f, k, 8)})`}}>{r.tag}</div></div>; })}
    <div style={{textAlign: 'center', marginTop: 6}}><Ok f={f} d={at(.76)} t={s.ok} /></div></div></Panel>;
  if (s.kind === 'pay') { const k = at(.62); return <Panel f={f} title={s.who} right="UPI"><div style={{padding: 38}}><div style={{marginLeft: 'auto', width: 780, background: '#0F9F8F', color: '#fff', borderRadius: 32, borderBottomRightRadius: 6, padding: '28px 34px', fontFamily: P, fontWeight: 600, fontSize: 43, lineHeight: 1.38, transform: `scale(${pop(f, 6)})`, transformOrigin: 'right bottom'}}>{(s.msgs || [])[0]?.t}
      <div style={{marginTop: 24, background: '#fff', color: '#0B1F45', borderRadius: 20, textAlign: 'center', fontWeight: 800, padding: 18, transform: `scale(${1 + (f > at(.3) && f < k ? .03 * Math.sin(f / 3) : 0)})`}}>Pay {s.amt} →</div></div>
      <div style={{marginTop: 14, textAlign: 'center'}}><div style={{fontFamily: A, fontSize: 124, lineHeight: 1.35, color: '#4ADE80', transform: `scale(${pop(f, k, 7)})`}}>+{s.amt}</div><Ok f={f} d={k + 5} t={s.ok} /></div></div></Panel>; }
  if (s.kind === 'review') return <Panel f={f} title={s.who} right={s.note}><div style={{padding: 38}}><div style={{background: '#fff', color: '#0B1F45', borderRadius: 32, padding: '28px 34px', fontFamily: P, fontWeight: 600, fontSize: 44, lineHeight: 1.36, transform: `scale(${pop(f, 5)})`}}>{(s.msgs || [])[0]?.t}</div>
      <div style={{display: 'flex', justifyContent: 'center', gap: 18, margin: '64px 0'}}>{[0, 1, 2, 3, 4].map(i => <svg key={i} width={140} height={140} viewBox="0 0 24 24" style={{transform: `scale(${1 + .35 * Math.exp(-Math.max(0, f - at(.3 + i * .07)) / 5) * (f >= at(.3 + i * .07) ? 1 : 0)}) rotate(${(1 - ease(f, at(.3 + i * .07), at(.3 + i * .07) + 10)) * -40}deg)`}}><path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21 7 14.2 2 9.3l6.9-1z" fill={f >= at(.3 + i * .07) ? '#FBBF24' : '#22386F'} /></svg>)}</div>
      <div style={{textAlign: 'center'}}><Ok f={f} d={at(.72)} t={s.ok} /></div></div></Panel>;
  if (s.kind === 'dash') return <Panel f={f} title={s.who} right="SAMPLE DATA"><div style={{display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 24, padding: 34}}>{(s.tiles || []).map((t, i) => { const q = ease(f, at(.15 + i * .1), at(.32 + i * .1)); return <div key={i} style={{background: '#142A5E', border: `3px solid ${q > 0 && q < 1 ? TEAL : LINE}`, borderRadius: 26, padding: '18px 28px', fontFamily: P, transform: `scale(${pop(f, 4 + i * 3)})`}}><div style={{fontSize: 33, fontWeight: 600, color: '#A9BEEA'}}>{t.l}</div><div style={{fontFamily: A, fontSize: 88, lineHeight: 1.2, color: t.tone === 'gain' ? '#4ADE80' : '#fff'}}>{t.pre}{Math.round(t.n * q).toLocaleString('en-IN')}</div></div>; })}</div>
    <div style={{display: 'flex', alignItems: 'flex-end', gap: 20, height: 205, padding: '0 40px'}}>{(s.bars || []).map((b, i, a) => <div key={i} style={{flex: 1, height: 200 * b * pop(f, at(.3) + i * 3), background: i === a.length - 1 ? '#22C55E' : '#2F6BE8', borderRadius: '14px 14px 0 0'}} />)}</div>
    <div style={{display: 'flex', gap: 20, padding: '10px 40px', fontFamily: P, fontWeight: 600, fontSize: 28, color: '#A9BEEA', textAlign: 'center'}}>{['Som', 'Mangal', 'Budh', 'Guru', 'Shukr', 'Aaj'].map(x => <div key={x} style={{flex: 1}}>{x}</div>)}</div></Panel>;
  if (s.kind === 'hub') { const it = s.rows || []; const cx = 540, cy = 930; return <><svg width={1080} height={1920} style={{position: 'absolute'}}>{it.map((_, i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / it.length; const q = ease(f, at(.08 + i * .08), at(.18 + i * .08)); const x = cx + Math.cos(a) * 340 * q, y = cy + Math.sin(a) * 340 * q; const t = ((f + i * 9) % 30) / 30; return <g key={i}><line x1={cx} y1={cy} x2={x} y2={y} stroke={TEAL} strokeWidth={5} opacity={.7} />{q === 1 && <circle cx={x + (cx - x) * t} cy={y + (cy - y) * t} r={10} fill="#fff" />}</g>; })}</svg>
    <div style={{position: 'absolute', left: cx - 130, top: cy - 130, width: 260, height: 260, borderRadius: '50%', background: '#fff', boxShadow: `0 0 ${70 + 25 * Math.sin(f / 7)}px ${TEAL}`, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${pop(f, 0)})`}}><Img src={staticFile('couper_mark.png')} style={{height: 150}} /></div>
    {it.map((r, i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / it.length; return <div key={i} style={{position: 'absolute', left: cx + Math.cos(a) * 340 - 110, top: cy + Math.sin(a) * 340 - 90, width: 220, textAlign: 'center', background: '#142A5E', border: `3px solid ${LINE}`, borderRadius: 28, padding: '14px 4px', fontFamily: P, fontWeight: 800, fontSize: 32, color: '#fff', transform: `scale(${pop(f, at(.12 + i * .08), 9)})`}}><div style={{fontSize: 66, lineHeight: 1.2}}>{r.e}</div>{r.t}</div>; })}</>; }
  if (s.kind === 'big') return <Panel f={f} title={s.who} right={s.note}><div style={{textAlign: 'center', paddingTop: 60}}><svg width={920} height={330} style={{display: 'block', margin: '0 auto'}}>{[0, 1, 2, 3, 4, 5].map(i => { const h = (50 + i * 48) * pop(f, 4 + i * 4, 10); return <rect key={i} x={60 + i * 138} y={320 - h} width={104} height={h} rx={16} fill={i > 3 ? '#22C55E' : '#2F6BE8'} />; })}<path d="M80 250 L820 30" stroke={TEAL} strokeWidth={12} strokeLinecap="round" strokeDasharray={780} strokeDashoffset={780 * (1 - ease(f, 12, 40))} /></svg>
    <div style={{fontFamily: A, fontSize: 150, lineHeight: 1.35, color: '#4ADE80', transform: `scale(${pop(f, at(.18), 7)})`}}>{s.amt}</div><Ok f={f} d={at(.45)} t={s.ok} /></div></Panel>;
  // end card
  return <><svg width={1080} height={1920} style={{position: 'absolute'}}>{f > 10 && [...Array(46)].map((_, i) => { const t = f - 10; return <rect key={i} x={540 + Math.cos(i * 2.4) * t * (5 + i % 7) * Math.exp(-t / 90)} y={620 - Math.abs(Math.sin(i * 1.7)) * t * 13 + t * t * .16} width={14} height={20} fill={[TEAL, '#FBBF24', BLUE, '#fff'][i % 4]} opacity={Math.max(0, 1 - t / 80)} transform={`rotate(${t * 9 + i * 30} 540 620)`} />; })}</svg>
    <div style={{position: 'absolute', top: 210, left: 0, right: 0, textAlign: 'center'}}>
      <div style={{width: 190, height: 190, margin: '0 auto', borderRadius: '50%', background: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: `0 0 60px rgba(94,234,212,.6)`, transform: `scale(${pop(f, 0, 8)})`}}><Img src={staticFile('couper_mark.png')} style={{height: 116}} /></div>
      <div style={{fontFamily: A, fontSize: 124, color: '#fff', lineHeight: 1.25, transform: `scale(${pop(f, 4)})`}}>COUPER AI</div>
      <div style={{fontFamily: P, fontWeight: 700, fontSize: 38, color: TEAL, opacity: ease(f, 8, 16)}}>{s.foot}</div>
      <div style={{margin: '40px auto 0', width: 860, background: '#fff', borderRadius: 34, padding: '22px 20px 26px', transform: `scale(${pop(f, 12, 9) * (1 + .015 * Math.sin(f / 6))})`}}><div style={{fontFamily: P, fontWeight: 700, fontSize: 40, color: '#0B1F45'}}>Comment karo 👇</div><div style={{fontFamily: A, fontSize: Math.min(150, 1300 / ((s.kw || '').length || 1)), lineHeight: 1.15, color: '#1D4ED8'}}>{s.kw}</div><div style={{fontFamily: P, fontWeight: 600, fontSize: 34, color: '#48618F'}}>{s.sub || '+ apna business aur shehar'}</div></div>
      <div style={{margin: '30px auto 0', width: 860, background: GREEN, borderRadius: 30, padding: '16px 0', transform: `scale(${pop(f, 20, 9)})`}}><div style={{fontFamily: P, fontWeight: 600, fontSize: 32, color: '#fff'}}>WhatsApp kijiye</div><div style={{fontFamily: A, fontSize: 90, lineHeight: 1.2, color: '#fff'}}>96755 47948</div></div>
      <div style={{display: 'flex', justifyContent: 'center', gap: 20, marginTop: 30}}>{['🔁 Share', '➕ Follow', s.extra || '🎁 FREE AI Audit'].map((x, i) => <div key={x} style={{fontFamily: P, fontWeight: 800, fontSize: 35, color: '#fff', background: '#1B3A80', border: `3px solid ${BLUE}`, borderRadius: 99, padding: '14px 28px', transform: `scale(${pop(f, 28 + i * 5, 8)})`}}>{x}</div>)}</div>
    </div></>;
};

// Roman captions: '|' = new phrase. Words advance with voiced time (from the loudness envelope), so pauses don't drift.
const Cap: React.FC<{s: DScene; f: number; n: number}> = ({s, f, n}) => {
  const ph = s.cap.split('|').map(x => x.trim().split(/\s+/)); const all = ph.flat(); const wt = all.map(w => w.length + 1.5); const W = wt.reduce((a, b) => a + b, 0);
  const amp = s.amp && s.amp.length > 5 ? s.amp.map(a => a > .07 ? 1 : 0) : Array(n).fill(1); const tot = amp.reduce((a: number, b) => a + b, 0) || 1;
  const q = amp.slice(0, f + 2).reduce((a: number, b) => a + b, 0) / tot * W; let acc = 0, cur = all.length - 1; for (let i = 0; i < all.length; i++) { acc += wt[i]; if (q <= acc) { cur = i; break; } }
  let k = 0, pi = 0; for (; pi < ph.length; pi++) { if (cur < k + ph[pi].length) break; k += ph[pi].length; } pi = Math.min(pi, ph.length - 1);
  return <div style={{position: 'absolute', top: 1490, left: 60, right: 60, height: 170, display: 'flex', alignItems: 'center', justifyContent: 'center'}}><div style={{fontFamily: P, fontWeight: 800, fontSize: 60, lineHeight: 1.25, textAlign: 'center', color: '#fff', textShadow: '0 4px 14px rgba(0,0,0,.8)'}}>{ph[pi].map((w, i) => <React.Fragment key={i}><span style={{color: k + i === cur ? TEAL : '#fff'}}>{w}</span>{' '}</React.Fragment>)}</div></div>;
};

const Scene: React.FC<{s: DScene; i: number; n: number; pack: string; last: boolean}> = ({s, i, n, pack, last}) => {
  const f = useCurrentFrame(); useVideoConfig(); const shk = (i === 0 || s.twist) && f < 9 ? Math.sin(f * 2.6) * (9 - f) * 1.6 : 0;
  const o = last ? 0 : ease(f, n - 7, n); const inn = i === 0 ? 1 : ease(f, 0, 7); const c = ['#1D6FF2', '#2DD4BF', '#7C3AED'][i % 3]; const cn = ['#1D6FF2', '#2DD4BF', '#7C3AED'][(i + 1) % 3];
  return <AbsoluteFill><AbsoluteFill style={{transform: `translate(${shk}px,${shk * .6}px) scale(${1 + f / n * .012})`}}>{s.kind !== 'hook' && s.kind !== 'end' && <Head s={s} f={f} />}<Body s={s} f={f} n={n} pack={pack} /></AbsoluteFill>
    {s.badge && <div style={{position: 'absolute', top: 100, right: 60, background: '#2563EB', color: '#fff', fontFamily: P, fontWeight: 800, fontSize: 34, padding: '10px 28px', borderRadius: 99, transform: `scale(${pop(f, 3, 8)})`}}>{s.badge}</div>}
    <Cap s={s} f={f} n={n} />
    {inn < 1 && <svg width={1080} height={1920} style={{position: 'absolute'}}><polygon points={`${inn * 1900 - 300},0 1900,0 1500,1920 ${inn * 1900 - 700},1920`} fill={c} /></svg>}
    {o > 0 && <svg width={1080} height={1920} style={{position: 'absolute'}}><polygon points={`-900,0 ${o * 1900 - 300},0 ${o * 1900 - 700},1920 -900,1920`} fill={cn} /></svg>}
  </AbsoluteFill>; };

export const Desk: React.FC<DProps> = ({scenes, presenter = 'av_black_full'}) => { const f = useCurrentFrame(); const {durationInFrames} = useVideoConfig(); let at = 0;
  return <AbsoluteFill style={{background: '#040C22'}}><Bg />
    {scenes.map((s, i) => { const n = Math.round(s.dur * 30), from = at; at += n; return <Sequence key={i} from={from} durationInFrames={n}><Scene s={s} i={i} n={n} pack={presenter} last={i === scenes.length - 1} /></Sequence>; })}
    <div style={{position: 'absolute', top: 92, left: 60, display: 'flex', alignItems: 'center', gap: 16}}><div style={{width: 66, height: 66, borderRadius: 18, background: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center'}}><Img src={staticFile('couper_mark.png')} style={{height: 44}} /></div><div style={{fontFamily: P, fontWeight: 800, fontSize: 42, color: '#fff'}}>Couper <span style={{color: TEAL}}>AI</span></div></div>
    <div style={{position: 'absolute', left: 60, right: 60, top: 1700, height: 10, borderRadius: 9, background: '#16295A'}}><div style={{width: `${f / durationInFrames * 100}%`, height: '100%', borderRadius: 9, background: `linear-gradient(90deg, #2563EB, ${TEAL})`}} /></div>
  </AbsoluteFill>; };

// Matching cover: same navy theme, avatar uncovered, text inside the 4:5 grid crop (y 285–1635).
export const DThumb: React.FC<{presenter?: string; pose?: string; l1: string; l2?: string; badge?: string; tone?: string}> = p => { const src = `${p.presenter || 'av_black_full'}/${p.pose || 'shock'}`; const ar = (AR as Record<string, number>)[src] || 2.1; const full = src.includes('full'); const h = full ? 900 : 780, w = h / ar;
  return <AbsoluteFill><Bg /><div style={{position: 'absolute', top: 300, left: 60, fontFamily: P, fontWeight: 800, fontSize: 46, color: '#fff', display: 'flex', gap: 16, alignItems: 'center'}}><div style={{width: 72, height: 72, borderRadius: 18, background: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center'}}><Img src={staticFile('couper_mark.png')} style={{height: 48}} /></div>Couper <span style={{color: TEAL}}>AI</span></div>
    <div style={{position: 'absolute', top: 385, left: 60, right: 40, fontFamily: A, textTransform: 'uppercase', lineHeight: 1.12}}><div style={{fontSize: Math.min(200, 1960 / p.l1.length), color: '#fff'}}>{p.l1}</div><div style={{fontSize: Math.min(200, 1960 / (p.l2 || ' ').length), color: BLUE}}>{p.l2}</div></div>
    {p.badge && <div style={{position: 'absolute', top: 1260, left: 60, width: 430, background: p.tone === 'gain' ? GREEN : RED, color: '#fff', fontFamily: A, fontSize: 92, lineHeight: 1.15, padding: '18px 30px', transform: 'rotate(-3deg)', textTransform: 'uppercase'}}>{p.badge}</div>}
    <Img src={staticFile(`${src}.png`)} style={{position: 'absolute', right: 60, top: 1635 - h, width: w, height: h, filter: 'drop-shadow(0 0 60px rgba(74,168,255,.55))'}} /></AbsoluteFill>; };
