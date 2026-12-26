import React, {useMemo} from 'react';
import {AbsoluteFill, useCurrentFrame, interpolate, Easing, Sequence} from 'remotion';
import rough from 'roughjs';
import {Cap} from './Cap';
// "Doodle Map": every scene is a station on ONE big sheet. A pen draws it, the camera travels, the last scene zooms out to the whole map.
type El = {k: string; x: number; y: number; s?: number; at?: number; d?: number; t?: string; c?: string; mood?: string; size?: number; rot?: number; flip?: boolean};
export type DoodleScene = {dur: number; cap: string; head?: string; tone?: 'red' | 'green' | 'ink'; els?: El[]; end?: {q: string; opts: string[]; foot?: string}};
export type DoodleProps = {scenes: DoodleScene[]; brand?: string};
export const doodleFrames = (p: DoodleProps) => p.scenes.reduce((a, s) => a + Math.round(s.dur * 30), 0);
const INK = '#1C2541', RED = '#8B0015', GREEN = '#0A8F4F', K = 'Kalam';
const COL = 1250, ROW = 1180; const CN = 3; const pos = (i: number) => { const r = Math.floor(i / CN), c = i % CN; return {x: (r % 2 ? CN - 1 - c : r === 2 && i === 6 ? 1 : c) * COL, y: r * ROW}; };
const gen = rough.generator();
type D = [string, any[], any?];
const o = (fill?: string, extra: any = {}) => ({fill, ...extra});
const SH: Record<string, (e: El) => D[]> = {
  man: (e) => { const c = e.c || '#F4A259'; const m = e.mood || 'ok'; const up = m === 'happy';
    return [['circle', [0, -300, 150], o('#FFE3C7', {fillStyle: 'solid'})], ['path', ['M-72,-318 C-70,-400 70,-400 72,-318 C40,-352 -40,-352 -72,-318 Z'], o(INK, {fillStyle: 'solid'})],
      ['circle', [-27, -300, 14], o(INK, {fillStyle: 'solid'})], ['circle', [27, -300, 14], o(INK, {fillStyle: 'solid'})],
      m === 'worry' ? ['path', ['M-26,-252 Q0,-278 26,-252']] : m === 'shock' ? ['ellipse', [0, -258, 30, 38], o(INK, {fillStyle: 'solid'})] : ['path', ['M-30,-270 Q0,-236 30,-270']],
      ['path', ['M-62,-216 Q0,-240 62,-216 L74,-60 L-74,-60 Z'], o(c, {hachureGap: 9, fillWeight: 4})],
      ['path', [up ? 'M-62,-200 L-130,-300' : 'M-62,-200 L-118,-110']], ['path', [up ? 'M62,-200 L130,-300' : m === 'shock' ? 'M62,-200 L112,-290' : 'M62,-200 L118,-110']],
      ['path', ['M-34,-60 L-40,40 L-70,42']], ['path', ['M34,-60 L40,40 L70,42']],
      ...(m === 'worry' || m === 'shock' ? [['path', ['M92,-370 q16,28 0,38 q-16,-10 0,-38'], o('#8FD3FF', {fillStyle: 'solid', stroke: '#2A7FBA'})] as D, ['path', ['M-100,-352 q12,22 0,30 q-12,-8 0,-30'], o('#8FD3FF', {fillStyle: 'solid', stroke: '#2A7FBA'})] as D] : [])]; },
  robot: () => [['rectangle', [-80, -330, 160, 120], o('#BFE3FF', {fillStyle: 'solid'})], ['circle', [-34, -272, 26], o(INK, {fillStyle: 'solid'})], ['circle', [34, -272, 26], o(INK, {fillStyle: 'solid'})], ['path', ['M-28,-234 L28,-234']], ['path', ['M0,-330 L0,-372']], ['circle', [0, -384, 26], o('#F4A259', {fillStyle: 'solid'})],
    ['rectangle', [-96, -196, 192, 160], o('#8FD3FF', {hachureGap: 10})], ['path', ['M-96,-170 L-150,-90']], ['path', ['M96,-170 L150,-90']], ['path', ['M-50,-36 L-50,36 M50,-36 L50,36']]],
  phone: (e) => [['rectangle', [-95, -190, 190, 380], o('#fff', {fillStyle: 'solid'})], ['rectangle', [-78, -150, 156, 290], o(e.c || '#C8F2D8', {fillStyle: 'solid'})], ['circle', [0, 165, 22]]],
  sign3: () => [['rectangle', [-16, -330, 32, 690], o('#C98B5E', {hachureGap: 7})], ['path', ['M-30,-330 L250,-330 L310,-270 L250,-210 L-30,-210 Z'], o('#FFD6D6', {fillStyle: 'solid'})], ['path', ['M30,-170 L-250,-170 L-310,-110 L-250,-50 L30,-50 Z'], o('#FFE9A8', {fillStyle: 'solid'})], ['path', ['M-30,-10 L250,-10 L310,50 L250,110 L-30,110 Z'], o('#C8F2D8', {fillStyle: 'solid'})]],
  bag: (e) => [['path', ['M-50,-120 Q0,-90 50,-120 Q170,40 100,120 Q0,150 -100,120 Q-170,40 -50,-120 Z'], o(e.c || '#FFE08A', {hachureGap: 11})], ['path', ['M-50,-120 L-70,-170 L-20,-150 L0,-180 L20,-150 L70,-170 L50,-120']]],
  cal: () => [['rectangle', [-120, -110, 240, 230], o('#fff', {fillStyle: 'solid'})], ['rectangle', [-120, -110, 240, 60], o('#E4576B', {fillStyle: 'solid'})], ['path', ['M-60,-135 L-60,-90 M60,-135 L60,-90']]],
  cross: () => [['path', ['M-80,-80 L80,80'], {stroke: RED, strokeWidth: 16}], ['path', ['M80,-80 L-80,80'], {stroke: RED, strokeWidth: 16}]],
  tick: () => [['path', ['M-80,0 L-20,64 L96,-84'], {stroke: GREEN, strokeWidth: 18}]],
  arrow: (e) => [['path', ['M-150,0 Q0,-70 140,0'], {stroke: e.c || INK, strokeWidth: 9}], ['path', ['M96,-50 L144,2 L80,34'], {stroke: e.c || INK, strokeWidth: 9}]],
  tag: (e) => [['path', ['M-190,-70 L130,-70 L200,0 L130,70 L-190,70 Z'], o(e.c || '#FFE08A', {fillStyle: 'solid'})], ['circle', [140, 0, 26], o('#fff', {fillStyle: 'solid'})]],
  bubble: (e) => [['path', ['M-240,-100 Q-260,-120 -220,-122 L220,-122 Q262,-120 250,-90 L250,50 Q250,84 214,84 L-60,84 L-120,150 L-112,84 L-214,84 Q-250,84 -250,50 Z'], o(e.c || '#fff', {fillStyle: 'solid'})]],
  paper: () => [['path', ['M-150,-210 L90,-210 L150,-150 L150,210 L-150,210 Z'], o('#fff', {fillStyle: 'solid'})], ['path', ['M90,-210 L90,-150 L150,-150']], ['path', ['M-110,-120 L60,-120 M-110,-70 L100,-70 M-110,-20 L100,-20 M-110,30 L40,30'], {stroke: '#8A93A8'}], ['path', ['M-100,150 C-60,90 -50,190 -10,130 S50,160 100,120'], {stroke: '#1F5FBF', strokeWidth: 9}]],
  sheet: () => [['path', ['M-150,-210 L90,-210 L150,-150 L150,210 L-150,210 Z'], o('#fff', {fillStyle: 'solid'})], ['path', ['M90,-210 L90,-150 L150,-150']], ['path', ['M-100,165 C-60,105 -50,205 -10,145 S50,175 100,135'], {stroke: '#1F5FBF', strokeWidth: 9}]],
  office: () => [['rectangle', [-170, -230, 340, 420], o('#D9E4FF', {hachureGap: 16})], ['rectangle', [-120, -180, 80, 70], o('#FFE08A', {fillStyle: 'solid'})], ['rectangle', [40, -180, 80, 70], o('#FFE08A', {fillStyle: 'solid'})], ['rectangle', [-120, -70, 80, 70], o('#fff', {fillStyle: 'solid'})], ['rectangle', [40, -70, 80, 70], o('#FFE08A', {fillStyle: 'solid'})], ['rectangle', [-45, 60, 90, 130], o('#C98B5E', {fillStyle: 'solid'})]],
  ring: (e) => [['ellipse', [0, 0, 420, 170], {stroke: e.c || RED, strokeWidth: 10}]],
  door: () => [['rectangle', [-110, -240, 220, 440], o('#FFF3D6', {fillStyle: 'solid'})], ['path', ['M-110,-240 L-10,-190 L-10,250 L-110,200 Z'], o('#C98B5E', {hachureGap: 8})], ['circle', [-34, 20, 20], o('#FFE08A', {fillStyle: 'solid'})]],
};
type C = {d: string; len: number; stroke: string; w: number; fill?: string; solid?: boolean; x1: number; y1: number};
const contours = (e: El, seed: number): C[] => { const out: C[] = [];
  for (const [fn, args, op] of SH[e.k](e)) { const dr = (gen as any)[fn](...args, {roughness: 1.5, bowing: 1.3, stroke: INK, strokeWidth: 7, fillWeight: 3.2, hachureGap: 12, seed, ...(op || {})});
    const solids = dr.sets.filter((s: any) => s.type === 'fillPath'), hs = dr.sets.filter((s: any) => s.type === 'fillSketch'), ps = dr.sets.filter((s: any) => s.type === 'path');
    for (const s of solids) out.push({d: gen.opsToPath(s), len: 1, stroke: 'none', w: 0, fill: dr.options.fill, solid: true, x1: 0, y1: 0});
    for (const [set, hach] of [...hs.map((s: any) => [s, true]), ...ps.map((s: any) => [s, false])] as [any, boolean][]) { let cur: any[] = []; let px = 0, py = 0, len = 0;
      const push = () => { if (cur.length > 1) out.push({d: gen.opsToPath({type: 'path', ops: cur} as any), len: Math.max(20, len), stroke: hach ? dr.options.fill : dr.options.stroke, w: hach ? dr.options.fillWeight : dr.options.strokeWidth, x1: px, y1: py}); };
      for (const q of set.ops) { const a = q.data; const nx = a[a.length - 2], ny = a[a.length - 1]; if (q.op === 'move') { push(); cur = [q]; len = 0; } else { cur.push(q); len += Math.hypot(nx - px, ny - py); } px = nx; py = ny; } push(); } }
  return out; };
const Pen: React.FC<{x: number; y: number}> = ({x, y}) => <g transform={`translate(${x},${y}) rotate(28)`}><path d="M0,0 L-20,-52 L20,-52 Z" fill="#F5D7A8" stroke={INK} strokeWidth={5} /><path d="M0,0 L-7,-18 L7,-18 Z" fill={INK} /><rect x={-20} y={-300} width={40} height={250} fill="#E07A3F" stroke={INK} strokeWidth={6} /><rect x={-20} y={-336} width={40} height={40} rx={8} fill="#F7A8B8" stroke={INK} strokeWidth={6} /></g>;
const Draw: React.FC<{e: El; f: number}> = ({e, f}) => {
  let tip: [number, number] | null = null; const pen = (x: number, y: number) => { tip = [x, y]; };
  const at = Math.round((e.at || 0) * 30), dur = Math.round((e.d || 0.75) * 30); const p = interpolate(f, [at, at + dur], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.quad)});
  const sets = useMemo(() => e.k === 'txt' ? [] : [3, 11, 23].map((s) => contours(e, s + Math.round(e.x))), [e]);
  if (f < at) return null; const s = e.s || 1;
  if (e.k === 'txt') { const sz = e.size || 64; const w = (e.t || '').length * sz * 0.6; const lines = (e.t || '').split('|'); if (p < 1 && f >= at) !e.t?.startsWith('\u200b') && pen(e.x + Math.max(-400, Math.min(400, (w / lines.length) * (p - 0.5) * 0.85)), e.y);
    return <><g transform={`translate(${e.x},${e.y}) rotate(${e.rot || 0})`}><clipPath id={`t${e.x}_${e.y}`}><rect x={-700} y={-sz * 1.3} width={700 - w / 2 + w * p * 1.05} height={sz * (lines.length + 1) * 1.4} /></clipPath>
      <g clipPath={p < 1 ? `url(#t${e.x}_${e.y})` : undefined}>{lines.map((l, i) => <text key={i} y={i * sz * 1.15} textAnchor="middle" fontFamily={K} fontWeight={700} fontSize={sz} fill={e.c || INK}>{l}</text>)}</g></g>{tip && <Pen x={tip[0]} y={tip[1]} />}</>; }
  const cs = sets[p < 1 ? 0 : Math.floor(f / 7) % 3]; const tot = cs.reduce((a, c) => a + (c.solid ? 0 : c.len), 0); let acc = 0; const n = p * tot;
  const wob = p >= 1 ? Math.sin((f + e.x) / 16) * 1.2 : 0;
  const body = cs.map((c, i) => { if (c.solid) { const near = acc / tot; return <path key={i} d={c.d} fill={c.fill} opacity={interpolate(p, [near, Math.min(1, near + 0.25) + 0.001], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />; }
    const q = Math.max(0, Math.min(1, (n - acc) / c.len)); acc += c.len; if (q <= 0) return null; if (q < 1 && p < 1) pen(e.x + (e.flip ? -1 : 1) * c.x1 * s, e.y + c.y1 * s);
    return <path key={i} d={c.d} fill="none" stroke={c.stroke} strokeWidth={c.w} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={q < 1 ? '1 1' : undefined} strokeDashoffset={q < 1 ? 1 - q : undefined} />; });
  return <><g transform={`translate(${e.x},${e.y}) rotate(${(e.rot || 0) + wob}) scale(${(e.flip ? -1 : 1) * s},${s})`}>{body}</g>{tip && <Pen x={tip[0]} y={tip[1]} />}</>;
};
// one pen only: elements are drawn one after another inside the first 66% of the scene
const plan = (s: DoodleScene, first: boolean): El[] => { const els = s.els || []; const w = els.map((e) => e.d || 0.6); const tot = w.reduce((a, b) => a + b, 0) || 1; const t0 = first ? 0 : 0.42; const pre = first ? w.slice(0, 3).reduce((a, b) => a + b, 0) : 0;
  const T = (s.dur * 0.68 - t0) / (tot - pre || 1); let a = first ? -pre * T - 0.02 : t0; return els.map((e, i) => { const r = {...e, at: a, d: w[i] * T}; a += w[i] * T; return r; }); };
export const Doodle: React.FC<DoodleProps> = (p) => {
  const f = useCurrentFrame(); const PL = useMemo(() => p.scenes.map((s, i) => plan(s, i === 0)), [p.scenes]); const N = p.scenes.map((s) => Math.round(s.dur * 30)); const st: number[] = []; let a = 0; N.forEach((n) => { st.push(a); a += n; });
  let cur = 0; st.forEach((x, i) => { if (f >= x) cur = i; }); const lf = f - st[cur]; const sc = p.scenes[cur]; const last = !!sc.end;
  const nSt = p.scenes.filter((s) => !s.end).length; const rows = Math.ceil(nSt / CN);
  const camOf = (i: number) => p.scenes[i].end ? {x: COL * (Math.min(CN, nSt) - 1) / 2, y: (rows - 1) * ROW / 2, z: Math.min(1000 / (Math.min(CN, nSt) * COL), 1060 / (rows * ROW))} : {...pos(i), z: 1};
  const A = camOf(Math.max(0, cur - 1)), B = camOf(cur); const m = cur === 0 ? 1 : interpolate(lf, [0, last ? 26 : 16], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.bezier(0.6, 0, 0.2, 1)});
  const drift = last ? 0 : interpolate(lf, [0, N[cur]], [0, 0.05]); const z = A.z + (B.z - A.z) * m - (cur && !last ? Math.sin(m * Math.PI) * 0.18 : 0) + drift; const cx = A.x + (B.x - A.x) * m, cy = A.y + (B.y - A.y) * m;
  const cxs = 540, cys = cur && last ? 820 + (700 - 820) * m : 820;
  const tx = cxs - (cx + 540) * z, ty = cys - (cy + 820) * z; const g = 60 * z;
  const world = p.scenes.map((s, i) => { if (i > cur || s.end) return null; const q = pos(i); return <g key={i} transform={`translate(${q.x},${q.y})`}>
    {i > 0 && (() => { const r = pos(i - 1); const same = r.y === q.y; const dx = r.x - q.x, dy = r.y - q.y; const pr = interpolate(f, [st[i], st[i] + 16], [0, 1], {extrapolateRight: 'clamp'}); const x0 = same ? dx + 540 + (dx < 0 ? 470 : -470) : dx + 540, y0 = same ? 1330 : dy + 1330, x1 = same ? 540 + (dx < 0 ? -470 : 470) : 540, y1 = same ? 1330 : 170; return <line x1={x0} y1={y0} x2={x0 + (x1 - x0) * pr} y2={y0 + (y1 - y0) * pr} stroke="#E07A3F" strokeWidth={12} strokeDasharray="6 30" strokeLinecap="round" />; })()}
    {s.head && <Draw e={{k: 'txt', x: 540, y: 330, t: '\u200b' + s.head, size: 104, c: s.tone === 'red' ? RED : s.tone === 'green' ? GREEN : INK, at: i ? 0.3 : -1, d: 0.4, rot: i % 2 ? 2 : -2}} f={f - st[i]} />}
    {PL[i].map((e, j) => <Draw key={j} e={e} f={f - st[i]} />)}</g>; });
  return <AbsoluteFill style={{background: '#FBF4E2'}}>
    <AbsoluteFill style={{backgroundImage: 'linear-gradient(#D9E3EE 2px, transparent 2px), linear-gradient(90deg, #D9E3EE 2px, transparent 2px)', backgroundSize: `${g}px ${g}px`, backgroundPosition: `${tx}px ${ty}px`}} />
    <svg width={1080} height={1920} style={{position: 'absolute'}}><g transform={`translate(${tx},${ty}) scale(${z})`}>{world}</g></svg>
    <AbsoluteFill style={{background: 'linear-gradient(180deg,#FBF4E2 0%,#FBF4E2 7%,transparent 12%)'}} />
    {sc.end ? <div style={{position: 'absolute', left: 50, right: 50, top: 1290, textAlign: 'center', fontFamily: K, color: INK, opacity: interpolate(lf, [16, 26], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}}>
      <div style={{fontSize: 74, fontWeight: 700, lineHeight: 1.15}}>{sc.end.q}</div>
      <div style={{display: 'flex', justifyContent: 'center', gap: 28, marginTop: 14}}>{sc.end.opts.map((x, i) => <div key={i} style={{scale: String(interpolate(lf, [26 + i * 6, 34 + i * 6], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.back(2.2))}) * (1 + Math.sin(lf / 6 + i * 2) * 0.035)), border: `8px solid ${INK}`, borderRadius: i % 2 ? '30px 50px 34px 46px' : '46px 32px 50px 30px', background: ['#FFD6D6', '#FFE9A8', '#C8F2D8'][i % 3], padding: '6px 44px 0', fontSize: 92, fontWeight: 700}}>{x}</div>)}</div>
      {sc.end.foot && <div style={{fontSize: 48, marginTop: 22, fontWeight: 700}}>{sc.end.foot}</div>}</div>
      : <Sequence key={cur} from={st[cur]}><Cap text={sc.cap} frames={N[cur]} font={K} ink={INK} on={INK} mark="#FFD84D" top={1420} size={90} /></Sequence>}
    <div style={{position: 'absolute', top: 54, left: 54, right: 54, display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontFamily: K, fontWeight: 700, color: INK, fontSize: 46}}><span><span style={{color: '#E07A3F'}}>●</span> {p.brand || 'Couper Ai'}</span>
      <span style={{display: 'flex', gap: 10}}>{p.scenes.map((_, i) => <span key={i} style={{width: 26, height: 26, borderRadius: 99, border: `5px solid ${INK}`, background: i <= cur ? '#E07A3F' : '#fff'}} />)}</span></div>
  </AbsoluteFill>;
};
