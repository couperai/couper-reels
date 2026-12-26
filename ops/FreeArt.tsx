import React from 'react';
import {useCurrentFrame, interpolate, spring, useVideoConfig, Easing} from 'remotion';

// 100% code-drawn cartoon scenes (no image API). Flat 2D style with thick outlines.
const OL = '#1b1b1f'; const SW = 7;
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};

export type Look = {skin?: string; shirt?: string; vest?: string; pants?: string; hair?: string; moustache?: boolean; glasses?: boolean; bald?: boolean; saree?: string; kid?: boolean};
export const SHARMA: Look = {skin: '#E8A877', shirt: '#9CC9F0', vest: '#24346B', pants: '#7A5134', hair: '#1b1b1f', moustache: true, glasses: true, bald: true};
export const LOOKS: Record<string, Look> = {
  sharma: SHARMA,
  mechanic: {skin: '#C98B5E', shirt: '#F28C38', vest: '#1D4E89', pants: '#1D3557', hair: '#1b1b1f', glasses: false, moustache: true},
  doctor: {skin: '#D9A07A', shirt: '#FFFFFF', vest: '#FFFFFF', pants: '#2B2D42', hair: '#1b1b1f', glasses: true, moustache: false},
  salon: {skin: '#C98B5E', shirt: '#F72585', vest: '#111111', pants: '#222222', hair: '#1b1b1f', moustache: true},
  teacher: {skin: '#E0AC85', saree: '#3A86FF', hair: '#1b1b1f', glasses: true},
  owner_woman: {skin: '#D9A07A', saree: '#C1121F', hair: '#1b1b1f'},
  shopkeeper: {skin: '#C98B5E', shirt: '#FFBE0B', vest: '#8338EC', pants: '#5C4033', hair: '#1b1b1f', moustache: true},
  young: {skin: '#D9A07A', shirt: '#06D6A0', vest: '#073B4C', pants: '#1D3557', hair: '#1b1b1f'},
  hotel: {skin: '#E8A877', shirt: '#FFFFFF', vest: '#7B2CBF', pants: '#222222', hair: '#1b1b1f', moustache: true},
};
export type ArtOpt = {look?: string; sign?: string; cal?: string; calSub?: string; stack?: 'files' | 'boxes'; queue?: number; time?: string; chat?: {from: 'b' | 'c'; t: string}[]; bars?: {l: string; v: number; tone?: 'gain' | 'loss'}[]; dir?: string; left?: string; right?: string; rows?: {q: string; s: string; ic: string}[]; n?: number};
const looks = (o?: ArtOpt) => LOOKS[o?.look || 'sharma'] || SHARMA;

// Character: origin at feet centre. mood: worry | happy | shock | neutral. arms: angles (deg) for left/right upper arm.
export const Person: React.FC<{x: number; y: number; s?: number; look?: Look; mood?: string; talk?: boolean; armL?: number; armR?: number; walk?: boolean; flip?: boolean; hold?: 'phone' | 'paper' | 'bag' | null; t0?: number}> = ({x, y, s = 1, look = SHARMA, mood = 'neutral', talk, armL = 10, armR = -10, walk, flip, hold, t0 = 0}) => {
  const f = useCurrentFrame() + t0;
  const L = {...SHARMA, moustache: false, glasses: false, bald: false, ...look};
  const blink = f % 90 > 84;
  const mouthOpen = talk ? (Math.sin(f * 0.9) + Math.sin(f * 1.7)) > 0.4 : false;
  const bob = walk ? Math.abs(Math.sin(f * 0.35)) * 10 : Math.sin(f / 14) * 2;
  const leg = walk ? Math.sin(f * 0.35) * 22 : 0;
  const ey = mood === 'worry' ? 1 : mood === 'shock' ? -1 : 0;
  const kidS = L.kid ? 0.62 : 1;
  return <g transform={`translate(${x},${y - bob}) scale(${(flip ? -1 : 1) * s * kidS},${s * kidS})`}>
    {/* legs */}
    <g transform={`rotate(${leg},-28,-260)`}><rect x={-52} y={-260} width={44} height={250} rx={18} fill={L.saree ? L.saree : L.pants} stroke={OL} strokeWidth={SW} /><ellipse cx={-34} cy={-8} rx={36} ry={16} fill={OL} /></g>
    <g transform={`rotate(${-leg},28,-260)`}><rect x={8} y={-260} width={44} height={250} rx={18} fill={L.saree ? L.saree : L.pants} stroke={OL} strokeWidth={SW} /><ellipse cx={34} cy={-8} rx={36} ry={16} fill={OL} /></g>
    {L.saree && <path d="M-80,-470 L80,-470 L95,-20 L-95,-20 Z" fill={L.saree} stroke={OL} strokeWidth={SW} />}
    {/* arms (behind torso for back arm) */}
    <g transform={`rotate(${armL},-78,-470)`}><rect x={-100} y={-475} width={40} height={190} rx={18} fill={L.shirt} stroke={OL} strokeWidth={SW} /><circle cx={-80} cy={-280} r={22} fill={L.skin} stroke={OL} strokeWidth={SW} />
      {hold === 'paper' && <g transform="translate(-130,-370) rotate(-8)"><rect width={110} height={140} rx={6} fill="#fff" stroke={OL} strokeWidth={6} />{[0, 1, 2, 3].map(i => <g key={i}><rect x={14} y={20 + i * 28} width={16} height={16} fill="none" stroke={OL} strokeWidth={4} /><rect x={40} y={25 + i * 28} width={55} height={6} rx={3} fill="#bbb" /></g>)}</g>}
    </g>
    {/* torso */}
    <path d="M-85,-480 Q-90,-250 -70,-245 L70,-245 Q90,-250 85,-480 Q0,-510 -85,-480 Z" fill={L.saree ? L.saree : L.shirt} stroke={OL} strokeWidth={SW} />
    {!L.saree && <path d="M-75,-470 Q-78,-260 -62,-250 L62,-250 Q78,-260 75,-470 L30,-480 L0,-420 L-30,-480 Z" fill={L.vest} stroke={OL} strokeWidth={SW} strokeLinejoin="round" />}
    <g transform={`rotate(${armR},78,-470)`}><rect x={60} y={-475} width={40} height={190} rx={18} fill={L.shirt} stroke={OL} strokeWidth={SW} /><circle cx={80} cy={-280} r={22} fill={L.skin} stroke={OL} strokeWidth={SW} />
      {hold === 'phone' && <g transform="translate(55,-400)"><rect width={80} height={150} rx={14} fill={OL} /><rect x={7} y={12} width={66} height={120} rx={8} fill="#25D366" />{[0, 1, 2].map(i => <rect key={i} x={14} y={24 + i * 34} width={50} height={22} rx={6} fill="#fff" />)}</g>}
      {hold === 'bag' && <g transform="translate(40,-290)"><rect width={110} height={80} rx={10} fill="#6B3E1F" stroke={OL} strokeWidth={6} /><path d="M30,0 Q55,-30 80,0" fill="none" stroke={OL} strokeWidth={8} /></g>}
    </g>
    {/* neck + head */}
    <rect x={-20} y={-530} width={40} height={50} fill={L.skin} stroke={OL} strokeWidth={SW} />
    <g transform={`translate(0,-640) rotate(${talk ? Math.sin(f / 8) * 3 : 0})`}>
      <circle cx={-92} cy={10} r={22} fill={L.skin} stroke={OL} strokeWidth={SW} /><circle cx={92} cy={10} r={22} fill={L.skin} stroke={OL} strokeWidth={SW} />
      <ellipse cx={0} cy={0} rx={92} ry={108} fill={L.skin} stroke={OL} strokeWidth={SW} />
      {L.bald ? <><path d="M-92,-10 Q-96,-60 -70,-70 L-70,10 Z" fill={L.hair} /><path d="M92,-10 Q96,-60 70,-70 L70,10 Z" fill={L.hair} /></>
        : <path d={L.saree ? 'M-95,20 Q-110,-110 0,-112 Q110,-110 95,20 Q95,-60 0,-70 Q-95,-60 -95,20 Z' : 'M-90,-20 Q-95,-115 0,-112 Q95,-115 90,-20 Q70,-70 0,-72 Q-70,-70 -90,-20 Z'} fill={L.hair} stroke={OL} strokeWidth={5} />}
      {L.saree && <circle cx={0} cy={-38} r={7} fill="#D7263D" />}
      {/* brows */}
      <path d={`M-62,${-38 + ey * 6} L-18,${-38 - ey * 6}`} stroke={OL} strokeWidth={9} strokeLinecap="round" />
      <path d={`M18,${-38 - ey * 6} L62,${-38 + ey * 6}`} stroke={OL} strokeWidth={9} strokeLinecap="round" />
      {/* eyes */}
      {blink ? <><path d="M-52,-8 L-26,-8" stroke={OL} strokeWidth={6} /><path d="M26,-8 L52,-8" stroke={OL} strokeWidth={6} /></>
        : <><ellipse cx={-39} cy={-8} rx={mood === 'shock' ? 15 : 11} ry={mood === 'shock' ? 17 : 13} fill={OL} /><ellipse cx={39} cy={-8} rx={mood === 'shock' ? 15 : 11} ry={mood === 'shock' ? 17 : 13} fill={OL} /><circle cx={-35} cy={-13} r={4} fill="#fff" /><circle cx={43} cy={-13} r={4} fill="#fff" /></>}
      {L.glasses && <g fill="none" stroke={OL} strokeWidth={7}><rect x={-72} y={-32} width={64} height={48} rx={8} /><rect x={8} y={-32} width={64} height={48} rx={8} /><path d="M-8,-12 L8,-12" /></g>}
      <path d="M0,0 Q-10,32 4,38" fill="none" stroke={OL} strokeWidth={6} strokeLinecap="round" />
      {/* mouth */}
      {mood === 'shock' || mouthOpen ? <ellipse cx={0} cy={68} rx={mood === 'shock' ? 20 : 18} ry={mood === 'shock' ? 24 : 12} fill="#7a1f1f" stroke={OL} strokeWidth={5} />
        : mood === 'happy' ? <path d="M-34,58 Q0,96 34,58 Z" fill="#7a1f1f" stroke={OL} strokeWidth={5} />
        : mood === 'worry' ? <path d="M-26,74 Q0,56 26,74" fill="none" stroke={OL} strokeWidth={7} strokeLinecap="round" />
        : <path d="M-24,64 Q0,78 24,64" fill="none" stroke={OL} strokeWidth={7} strokeLinecap="round" />}
      {L.moustache && <path d="M-50,52 Q-25,30 0,44 Q25,30 50,52 Q30,58 0,52 Q-30,58 -50,52 Z" fill={OL} />}
      {mood === 'worry' && <path d={`M70,${-60 + (f % 30)} q10,18 0,24 q-10,-6 0,-24`} fill="#7FD3FF" stroke={OL} strokeWidth={3} />}
    </g>
  </g>;
};

const Sky: React.FC<{top: string; bot: string}> = ({top, bot}) => <>
  <defs><linearGradient id={`sk${top}`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={top} /><stop offset="1" stopColor={bot} /></linearGradient></defs>
  <rect width={1080} height={1920} fill={`url(#sk${top})`} /></>;

const Shop: React.FC<{x: number; w: number; c: string; awn: string}> = ({x, w, c, awn}) => <g>
  <rect x={x} y={700} width={w} height={760} fill={c} stroke={OL} strokeWidth={SW} />
  <path d={`M${x - 15},900 L${x + w + 15},900 L${x + w},980 L${x},980 Z`} fill={awn} stroke={OL} strokeWidth={SW} />
  {Array.from({length: Math.floor(w / 60)}, (_, i) => <path key={i} d={`M${x + i * 60},980 q30,40 60,0`} fill={awn} stroke={OL} strokeWidth={5} />)}
  <rect x={x + 30} y={760} width={w - 60} height={100} rx={10} fill="#fff8" stroke={OL} strokeWidth={5} />
</g>;

const Pigeon: React.FC<{x: number; y: number; t: number}> = ({x, y, t}) => { const w = Math.sin(t * 0.6) * 18;
  return <g transform={`translate(${x},${y})`}><ellipse rx={26} ry={14} fill="#8a8fa0" stroke={OL} strokeWidth={4} /><path d={`M-6,-4 L-34,${-20 - w} L4,-8 Z`} fill="#6c7184" stroke={OL} strokeWidth={4} /><circle cx={24} cy={-8} r={9} fill="#8a8fa0" stroke={OL} strokeWidth={4} /></g>; };

const Files: React.FC<{x: number; y: number; n: number; seed?: number; box?: boolean}> = ({x, y, n, seed = 0, box}) => box ? <g>{Array.from({length: Math.ceil(n / 2)}, (_, i) => <g key={i}><rect x={x + (i % 2) * 18} y={y - (i + 1) * 70} width={160} height={68} fill="#C68B59" stroke={OL} strokeWidth={5} /><path d={`M${x + (i % 2) * 18 + 60},${y - (i + 1) * 70} v68`} stroke="#8B5A2B" strokeWidth={8} /></g>)}</g> : <g>
  {Array.from({length: n}, (_, i) => <rect key={i} x={x + ((i * 37 + seed) % 23) - 11} y={y - i * 26} width={170} height={24} rx={4}
    fill={['#F4D35E', '#EE964B', '#F95738', '#9BC1BC', '#fff'][(i + seed) % 5]} stroke={OL} strokeWidth={5} />)}
</g>;

const Burst: React.FC<{a: string; b: string; f: number}> = ({a, b, f}) => <g>
  <rect width={1080} height={1920} fill={a} />
  <g transform={`translate(540,900) rotate(${f * 0.6})`}>{Array.from({length: 18}, (_, i) => <path key={i} d="M0,0 L-160,-1600 L160,-1600 Z" fill={b} transform={`rotate(${i * 20})`} />)}</g>
</g>;

export const FreeScene: React.FC<{kind: string; opt?: ArtOpt}> = ({kind, opt}) => {
  const H = looks(opt);
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const pop = (d: number, damp = 10) => spring({frame: f - d, fps, config: {damping: damp, stiffness: 180, mass: 0.7}});
  if (kind === 'street') {
    const sh = interpolate(f, [8, 40], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <Sky top="#7EC8F2" bot="#FFE7B8" />
      <circle cx={850} cy={330} r={90} fill="#FFD84D" stroke={OL} strokeWidth={SW} />
      <g opacity={0.5}><path d="M80,700 Q180,520 280,700 Z" fill="#E9DCC6" /><rect x={170} y={470} width={20} height={80} fill="#E9DCC6" /></g>
      <Shop x={-40} w={300} c="#F2A65A" awn="#3FA7D6" />
      <Shop x={820} w={300} c="#B8E0D2" awn="#F95738" />
      {/* our office */}
      <rect x={260} y={640} width={560} height={820} fill="#FFF1D6" stroke={OL} strokeWidth={SW} />
      <rect x={300} y={680} width={480} height={110} rx={12} fill={OL} />
      <text x={540} y={760} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={(opt?.sign || 'OFFICE').length > 10 ? 52 : 70} fill="#FFD600">{opt?.sign || 'OFFICE'}</text>
      <rect x={300} y={830} width={480} height={630} fill="#5b4636" stroke={OL} strokeWidth={SW} />
      <rect x={340} y={880} width={180} height={200} fill="#fff" stroke={OL} strokeWidth={5} /><text x={430} y={1000} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={80} fill="#D7263D">{opt?.cal || '31'}</text><text x={430} y={925} textAnchor="middle" fontFamily="Poppins" fontWeight={800} fontSize={32} fill={OL}>{opt?.calSub || 'MARCH'}</text>
      <circle cx={430} cy={975} r={70} fill="none" stroke="#D7263D" strokeWidth={8} opacity={interpolate(f, [40, 50], [0, 1], clamp)} />
      <Files box={opt?.stack === 'boxes'} x={580} y={1420} n={9} /><Files box={opt?.stack === 'boxes'} x={620} y={1250} n={5} seed={3} />
      <g transform={`translate(0,${-sh * 600})`}><rect x={300} y={830} width={480} height={630} fill="#A7ADB8" stroke={OL} strokeWidth={SW} />
        {Array.from({length: 15}, (_, i) => <path key={i} d={`M300,${870 + i * 40} L780,${870 + i * 40}`} stroke="#7d8390" strokeWidth={6} />)}</g>
      <rect x={0} y={1460} width={1080} height={460} fill="#C9B79C" stroke={OL} strokeWidth={SW} />
      {[0, 1, 2].map(i => <Pigeon key={i} x={(120 + i * 260 + f * (4 + i)) % 1200 - 60} y={420 + i * 70 + Math.sin(f / 6 + i) * 10} t={f + i * 9} />)}
      <Person look={H} x={250} y={1700} s={1.05} mood={opt?.dir === 'open' ? 'happy' : 'worry'} talk armR={-160 + Math.sin(f / 5) * 8} armL={20} />
    </svg>;
  }
  if (kind === 'office') {
    const ring = f % 40 < 20 ? Math.sin(f * 2) * 8 : 0;
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill="#FBE7C6" />
      <rect x={0} y={1350} width={1080} height={570} fill="#D9B98C" stroke={OL} strokeWidth={SW} />
      {[460, 620].map(y => <rect key={y} x={60} y={y} width={420} height={22} fill="#8B5A2B" stroke={OL} strokeWidth={5} />)}
      {Array.from({length: 7}, (_, i) => <rect key={i} x={80 + i * 55} y={360} width={42} height={100} fill={['#F95738', '#3FA7D6', '#F4D35E', '#59CD90'][i % 4]} stroke={OL} strokeWidth={4} />)}
      {/* queue */}
      {[0, 1, 2, 3, 4].map(i => { const p = pop(4 + i * 5, 12);
        return <g key={i} transform={`translate(0,${(1 - p) * 500})`}><Person x={560 + i * 110} y={1330 - i * 30} s={0.62 + i * -0.03} mood="worry" t0={i * 13}
          look={i % 2 ? {skin: '#C98B5E', shirt: ['#E07A5F', '#81B29A', '#F2CC8F'][i % 3], vest: ['#E07A5F', '#81B29A', '#F2CC8F'][i % 3], pants: '#3D405B', hair: OL} : {skin: '#D9A07A', saree: ['#C1121F', '#7209B7', '#2A9D8F'][i % 3], hair: OL}} armR={-30} armL={30} /></g>; })}
      {/* desk */}
      <rect x={20} y={1420} width={760} height={60} fill="#8B5A2B" stroke={OL} strokeWidth={SW} />
      <rect x={60} y={1480} width={680} height={330} fill="#A0522D" stroke={OL} strokeWidth={SW} />
      <Person look={H} x={330} y={1780} s={0.95} mood="worry" talk armR={-150} armL={-30} />
      <rect x={20} y={1420} width={760} height={60} fill="#8B5A2B" stroke={OL} strokeWidth={SW} />
      {[60, 560, 640].map((x, i) => <Files key={x} box={opt?.stack === 'boxes'} x={x} y={1400} n={Math.round(interpolate(f, [0, 60], [3, [14, 11, 16][i]], clamp))} seed={i} />)}
      <g transform={`translate(420,1330) rotate(${ring})`}><rect width={130} height={70} rx={14} fill="#D7263D" stroke={OL} strokeWidth={6} /><rect x={20} y={-30} width={90} height={34} rx={14} fill="#D7263D" stroke={OL} strokeWidth={6} /></g>
      {ring !== 0 && <g stroke={OL} strokeWidth={6}><path d="M570,1330 l30,-20" /><path d="M575,1360 l36,0" /><path d="M400,1330 l-30,-20" /></g>}
    </svg>;
  }
  if (kind === 'twist') {
    const b = pop(10, 7);
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <Burst a="#FF4D2E" b="#FFB800" f={f} />
      <g transform={`translate(780,560) scale(${b})`}><circle r={90} fill="#FFF36B" stroke={OL} strokeWidth={SW} /><rect x={-40} y={80} width={80} height={60} rx={10} fill="#999" stroke={OL} strokeWidth={SW} />
        {Array.from({length: 8}, (_, i) => <path key={i} d="M0,-120 L0,-170" stroke={OL} strokeWidth={8} strokeLinecap="round" transform={`rotate(${i * 45})`} />)}</g>
      <Person look={H} x={480} y={2150} s={1.7} mood="shock" armL={-160} armR={-20} hold="paper" />
    </svg>;
  }
  if (kind === 'phone') {
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill="#CFEFFF" />
      <rect x={0} y={1400} width={1080} height={520} fill="#D9B98C" stroke={OL} strokeWidth={SW} />
      {[0, 1, 2].map(i => <g key={i}><rect x={720} y={760 + i * 200} width={260} height={150} rx={14} fill={['#59CD90', '#3FA7D6', '#F4D35E'][i]} stroke={OL} strokeWidth={SW} /><rect x={720} y={735 + i * 200} width={110} height={40} rx={10} fill={['#59CD90', '#3FA7D6', '#F4D35E'][i]} stroke={OL} strokeWidth={SW} /></g>)}
      {[0, 1, 2, 3, 4, 5].map(i => { const t = ((f - i * 10) % 60) / 60; if (f < i * 10) return null;
        const x = interpolate(t, [0, 1], [560, 820]); const y = interpolate(t, [0, 1], [1050, 800 + (i % 3) * 200]) - Math.sin(t * Math.PI) * 220;
        return <g key={i} transform={`translate(${x},${y}) scale(${1 - t * 0.4}) rotate(${t * 40})`} opacity={1 - t * 0.6}><rect x={-40} y={-50} width={80} height={100} rx={8} fill="#fff" stroke={OL} strokeWidth={5} /><rect x={-26} y={-12} width={52} height={26} rx={4} fill="#D7263D" /><text y={8} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={20} fill="#fff">PDF</text></g>; })}
      {[0, 1].map(i => <Person key={i} x={150 + i * 760} y={1500} s={0.55} mood="happy" t0={i * 20} armR={-150} armL={20}
        look={i ? {skin: '#D9A07A', saree: '#2A9D8F', hair: OL} : {skin: '#C98B5E', shirt: '#E07A5F', vest: '#E07A5F', pants: '#3D405B', hair: OL}} />)}
      <Person look={H} x={420} y={1880} s={1.15} mood="happy" talk armR={-115} armL={15} hold="phone" />
    </svg>;
  }
  if (kind === 'home') {
    const walkX = interpolate(f, [0, 150], [240, 560], clamp);
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <Sky top="#FF8C42" bot="#FFD6A5" />
      <circle cx={540} cy={1000} r={170} fill="#FFE066" opacity={0.9} />
      <path d="M0,1150 Q270,1050 540,1130 T1080,1100 L1080,1920 L0,1920 Z" fill="#E3A35F" />
      <rect x={620} y={820} width={420} height={560} fill="#F6E7CB" stroke={OL} strokeWidth={SW} />
      <path d="M590,830 L830,640 L1070,830 Z" fill="#B5442E" stroke={OL} strokeWidth={SW} />
      <rect x={780} y={1060} width={120} height={320} fill="#7A4A2A" stroke={OL} strokeWidth={SW} />
      <rect x={660} y={900} width={100} height={100} fill="#FFE9A8" stroke={OL} strokeWidth={SW} />
      <rect x={0} y={1380} width={1080} height={540} fill="#C9A27A" stroke={OL} strokeWidth={SW} />
      <Person x={880} y={1420} s={0.62} mood="happy" look={H.saree ? {skin: '#C98B5E', shirt: '#F2CC8F', vest: '#5C4033', pants: '#3D405B', hair: OL, moustache: true} : {skin: '#D9A07A', saree: '#7209B7', hair: OL}} armR={-150 + Math.sin(f / 4) * 25} />
      <Person x={980} y={1420} s={0.62} mood="happy" look={{skin: '#D9A07A', shirt: '#F4D35E', vest: '#F4D35E', pants: '#3D405B', hair: OL, kid: true}} armR={-150 + Math.sin(f / 4 + 1) * 25} />
      <Person look={H} x={walkX} y={1800} s={1.0} mood="happy" walk talk hold="bag" armR={10} armL={Math.sin(f * 0.35) * 20} />
    </svg>;
  }

  if (kind === 'beach') {
    const wave = (k: number) => `M0,${1180 + k * 60} ` + Array.from({length: 12}, (_, i) => `q45,${(i % 2 ? 1 : -1) * 18} 90,0`).join(' ') + ` L1080,1920 L0,1920 Z`;
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <Sky top="#4FC3F7" bot="#FFE0B2" />
      <circle cx={820} cy={380} r={110} fill="#FFD84D" stroke={OL} strokeWidth={SW} />
      {[0, 1, 2].map(i => <g key={i} transform={`translate(${(f * (1.5 + i * 0.5) + i * 380) % 1300 - 200},${220 + i * 90})`}><ellipse rx={90} ry={34} fill="#fff" /><ellipse cx={50} cy={-20} rx={60} ry={34} fill="#fff" /></g>)}
      <g transform={`translate(${Math.sin(f / 20) * 10},0)`}><path d={wave(0)} fill="#1E88E5" stroke={OL} strokeWidth={5} /></g>
      <g transform={`translate(${-Math.sin(f / 16) * 14},0)`}><path d={wave(1)} fill="#42A5F5" stroke={OL} strokeWidth={5} /></g>
      <path d="M0,1420 Q540,1330 1080,1420 L1080,1920 L0,1920 Z" fill="#F6D7A7" stroke={OL} strokeWidth={SW} />
      {[[90, 1450, 1], [990, 1430, -1]].map(([x, y, d], i) => <g key={i} transform={`translate(${x},${y}) scale(${d},1)`}>
        <path d="M0,0 Q40,-300 10,-560" fill="none" stroke="#8B5A2B" strokeWidth={30} strokeLinecap="round" />
        {[-60, -20, 20, 60, 100].map((a, j) => <path key={j} d="M10,-560 q120,-40 220,60 q-110,-10 -220,-60 Z" fill="#2E9E4F" stroke={OL} strokeWidth={5} transform={`rotate(${a + Math.sin(f / 15 + j) * 4},10,-560)`} />)}
      </g>)}
      <g transform="translate(760,1560)"><path d="M0,0 L160,-180 L320,0 Z" fill="#E53935" stroke={OL} strokeWidth={SW} /><path d="M160,-180 L160,40" stroke={OL} strokeWidth={10} /></g>
      <Person x={330} y={1820} s={0.95} mood="happy" talk look={H} armR={-150 + Math.sin(f / 4) * 20} armL={20} />
      <Person x={560} y={1800} s={0.6} mood="happy" look={{skin: '#D9A07A', saree: '#7209B7', hair: OL}} armR={-150 + Math.sin(f / 4 + 1) * 25} />
      <Person x={660} y={1800} s={0.6} mood="happy" look={{skin: '#D9A07A', shirt: '#F4D35E', vest: '#F4D35E', pants: '#3D405B', hair: OL, kid: true}} armR={-150 + Math.sin(f / 4 + 2) * 25} />
    </svg>;
  }

  if (kind === 'hills') {
    const busX = interpolate(f, [0, 150], [-260, 1180], clamp);
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <Sky top="#81D4FA" bot="#E1F5FE" />
      <circle cx={180} cy={330} r={80} fill="#FFE082" stroke={OL} strokeWidth={SW} />
      {[0, 1].map(i => <g key={i} transform={`translate(${(f * (1 + i) + i * 500) % 1300 - 200},${260 + i * 120})`}><ellipse rx={100} ry={36} fill="#fff" /><ellipse cx={60} cy={-22} rx={64} ry={34} fill="#fff" /></g>)}
      <path d="M-50,1150 L260,560 L460,900 L640,480 L920,960 L1130,700 L1130,1300 L-50,1300 Z" fill="#78909C" stroke={OL} strokeWidth={SW} strokeLinejoin="round" />
      <path d="M260,560 L320,675 L280,660 L230,700 L210,655 Z M640,480 L710,610 L660,590 L610,630 L590,580 Z" fill="#fff" stroke={OL} strokeWidth={5} />
      <path d="M-50,1300 Q300,1100 600,1250 T1130,1200 L1130,1500 L-50,1500 Z" fill="#43A047" stroke={OL} strokeWidth={SW} />
      <g transform="translate(820,1000)"><rect x={-60} y={0} width={120} height={140} fill="#FFF3E0" stroke={OL} strokeWidth={6} /><path d="M-75,0 L0,-120 L75,0 Z" fill="#FF7043" stroke={OL} strokeWidth={6} /><path d="M0,-120 L0,-170 L40,-155 L0,-140" fill="#FF9800" stroke={OL} strokeWidth={5} /><rect x={-18} y={70} width={36} height={70} fill="#8D6E63" /></g>
      <path d="M-50,1520 Q540,1440 1130,1520 L1130,1600 Q540,1520 -50,1600 Z" fill="#616161" stroke={OL} strokeWidth={5} />
      <g transform={`translate(${busX},${1470 + Math.sin(f / 3) * 3})`}><rect width={260} height={110} rx={18} fill="#FDD835" stroke={OL} strokeWidth={SW} />{[0, 1, 2, 3].map(i => <rect key={i} x={20 + i * 58} y={18} width={44} height={40} rx={6} fill="#B3E5FC" stroke={OL} strokeWidth={4} />)}<circle cx={60} cy={112} r={24} fill={OL} /><circle cx={200} cy={112} r={24} fill={OL} /></g>
      <rect x={0} y={1600} width={1080} height={320} fill="#A1887F" stroke={OL} strokeWidth={SW} />
      <Person x={330} y={1850} s={0.95} mood="happy" talk look={H} armR={-150 + Math.sin(f / 4) * 20} armL={20} />
      {[0, 1, 2].map(i => <Person key={i} x={560 + i * 120} y={1830} s={i === 2 ? 0.5 : 0.58} mood="happy" t0={i * 9} armR={-150 + Math.sin(f / 4 + i) * 25}
        look={[{skin: '#D9A07A', saree: '#E65100', hair: OL}, {skin: '#C98B5E', shirt: '#FFF', vest: '#FFF', pants: '#FFF', hair: '#ddd', moustache: true}, {skin: '#D9A07A', shirt: '#4FC3F7', vest: '#4FC3F7', pants: '#3D405B', hair: OL, kid: true}][i]} />)}
    </svg>;
  }

  if (kind === 'room') {
    const lamp = 0.6 + Math.sin(f / 10) * 0.1;
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill="#F3E5D8" />
      <rect x={0} y={0} width={1080} height={1350} fill="#B2DFDB" />
      {Array.from({length: 9}, (_, i) => <rect key={i} x={i * 120} y={0} width={60} height={1350} fill="#A5D6D0" />)}
      <rect x={0} y={1350} width={1080} height={570} fill="#D7B899" stroke={OL} strokeWidth={SW} />
      {Array.from({length: 6}, (_, i) => <path key={i} d={`M${i * 200},1350 L${i * 200 - 160},1920`} stroke="#C4A27F" strokeWidth={6} />)}
      <g transform="translate(330,520)"><rect width={420} height={300} fill="#FFF8E1" stroke={OL} strokeWidth={SW} /><path d="M20,280 L150,120 L240,220 L300,160 L400,280 Z" fill="#81C784" stroke={OL} strokeWidth={5} /><circle cx={320} cy={80} r={36} fill="#FFB74D" stroke={OL} strokeWidth={5} /></g>
      <g transform="translate(900,700)"><rect x={-8} y={0} width={16} height={560} fill={OL} /><path d="M-90,0 L90,0 L60,-120 L-60,-120 Z" fill="#FFE082" stroke={OL} strokeWidth={6} /><ellipse cx={0} cy={60} rx={160} ry={90} fill="#FFF59D" opacity={lamp * 0.5} /></g>
      <g transform="translate(140,1000)"><rect x={0} y={120} width={640} height={200} rx={40} fill="#5C6BC0" stroke={OL} strokeWidth={SW} /><rect x={-30} y={40} width={110} height={290} rx={40} fill="#3F51B5" stroke={OL} strokeWidth={SW} /><rect x={560} y={40} width={110} height={290} rx={40} fill="#3F51B5" stroke={OL} strokeWidth={SW} />
        <rect x={60} y={20} width={520} height={140} rx={40} fill="#7986CB" stroke={OL} strokeWidth={SW} />{[0, 1].map(i => <rect key={i} x={110 + i * 280} y={60} width={140} height={110} rx={24} fill={i ? '#FFB74D' : '#E57373'} stroke={OL} strokeWidth={5} transform={`rotate(${i ? 6 : -6},${180 + i * 280},115)`} />)}</g>
      <g transform="translate(60,1240)"><path d="M0,0 L40,-170 L80,0 Z" fill="#8D6E63" stroke={OL} strokeWidth={5} />{[-40, 0, 40].map((a, i) => <path key={i} d="M40,-170 q-60,-80 -10,-180 q50,90 10,180 Z" fill="#43A047" stroke={OL} strokeWidth={4} transform={`rotate(${a + Math.sin(f / 18 + i) * 3},40,-170)`} />)}</g>
      <ellipse cx={540} cy={1560} rx={360} ry={70} fill="#E57373" stroke={OL} strokeWidth={5} opacity={0.85} />
      <Person x={360} y={1860} s={0.95} mood="happy" talk look={H} armR={-140 + Math.sin(f / 4) * 15} armL={20} />
      <Person x={720} y={1830} s={0.62} mood="happy" t0={7} look={{skin: '#D9A07A', saree: '#00897B', hair: OL}} armR={-150 + Math.sin(f / 4 + 1) * 25} />
      <Person x={830} y={1830} s={0.62} mood="happy" t0={14} look={{skin: '#C98B5E', shirt: '#90A4AE', vest: '#37474F', pants: '#3D405B', hair: OL, moustache: true}} armR={-150 + Math.sin(f / 4 + 2) * 25} />
    </svg>;
  }

  if (kind === 'factory') {
    const truckX = interpolate(f, [20, 150], [560, 1300], clamp);
    const belt = (f * 6) % 120;
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <Sky top="#90CAF9" bot="#FFF3E0" />
      {[0, 1].map(i => <g key={i} transform={`translate(${150 + i * 120},${520 - ((f * 2 + i * 40) % 160)})`} opacity={0.6}><circle r={40 + ((f + i * 30) % 60) * 0.4} fill="#ECEFF1" /></g>)}
      <rect x={120} y={560} width={70} height={340} fill="#B0BEC5" stroke={OL} strokeWidth={SW} /><rect x={240} y={620} width={70} height={280} fill="#B0BEC5" stroke={OL} strokeWidth={SW} />
      <path d="M40,1300 L40,880 L260,760 L260,880 L480,760 L480,880 L700,760 L700,880 L920,760 L920,1300 Z" fill="#FFCC80" stroke={OL} strokeWidth={SW} strokeLinejoin="round" />
      {[0, 1, 2, 3].map(i => <rect key={i} x={90 + i * 210} y={960} width={120} height={90} fill="#B3E5FC" stroke={OL} strokeWidth={5} />)}
      <rect x={300} y={1100} width={240} height={200} fill="#6D4C41" stroke={OL} strokeWidth={SW} />
      <rect x={0} y={1300} width={1080} height={620} fill="#BDBDBD" stroke={OL} strokeWidth={SW} />
      <g transform="translate(0,1380)"><rect x={-20} y={0} width={620} height={40} fill="#424242" stroke={OL} strokeWidth={5} />
        {Array.from({length: 7}, (_, i) => <g key={i} transform={`translate(${i * 120 + belt - 120},-70)`}><rect width={80} height={70} fill="#C68B59" stroke={OL} strokeWidth={5} /><path d="M40,0 v70" stroke="#8B5A2B" strokeWidth={6} /></g>)}</g>
      <g transform={`translate(${truckX},1300)`}><rect x={0} y={0} width={300} height={170} fill="#1E88E5" stroke={OL} strokeWidth={SW} /><rect x={300} y={50} width={110} height={120} rx={10} fill="#FDD835" stroke={OL} strokeWidth={SW} /><rect x={330} y={70} width={60} height={45} fill="#B3E5FC" stroke={OL} strokeWidth={4} />
        <text x={150} y={100} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={44} fill="#fff">DISPATCH</text><circle cx={70} cy={175} r={30} fill={OL} /><circle cx={340} cy={175} r={30} fill={OL} /></g>
      <Person x={330} y={1860} s={0.95} mood="happy" talk look={H} armR={-120} armL={20} hold="phone" />
      <Person x={700} y={1840} s={0.6} mood="happy" t0={9} look={{skin: '#C98B5E', shirt: '#FF7043', vest: '#FF7043', pants: '#37474F', hair: OL}} armR={-150 + Math.sin(f / 4) * 25} />
    </svg>;
  }

  if (kind === 'night') {
    const glow = 0.55 + Math.sin(f / 6) * 0.08; const buzz = f % 45 < 6 ? Math.sin(f * 3) * 6 : 0;
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill="#1A237E" />
      <rect x={640} y={300} width={300} height={360} fill="#0D1440" stroke={OL} strokeWidth={SW} /><circle cx={800} cy={420} r={60} fill="#FFF59D" /><circle cx={825} cy={405} r={55} fill="#0D1440" />
      {[0, 1, 2, 3, 4].map(i => <circle key={i} cx={680 + i * 55} cy={560 - (i % 2) * 60} r={4} fill="#fff" opacity={0.5 + 0.5 * Math.sin(f / 8 + i)} />)}
      <g transform="translate(250,570)"><circle r={110} fill="#fff" stroke={OL} strokeWidth={SW} /><text y={20} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={58} fill={OL}>{opt?.time || '11:47'}</text><text y={70} textAnchor="middle" fontFamily="Poppins" fontWeight={800} fontSize={28} fill="#D7263D">{(opt?.time || '').startsWith('12:') ? 'AM' : 'PM'}</text></g>
      <rect x={60} y={1150} width={960} height={420} rx={30} fill="#5D4037" stroke={OL} strokeWidth={SW} />
      <rect x={90} y={1080} width={900} height={200} rx={40} fill="#E8EAF6" stroke={OL} strokeWidth={SW} />
      <rect x={110} y={1000} width={230} height={120} rx={40} fill="#fff" stroke={OL} strokeWidth={SW} /><rect x={700} y={1000} width={230} height={120} rx={40} fill="#fff" stroke={OL} strokeWidth={SW} />
      <g transform="translate(810,1010)"><ellipse rx={95} ry={110} fill={H?.skin || '#D9A07A'} stroke={OL} strokeWidth={SW} />{H?.bald ? <><path d="M-94,-10 Q-98,-62 -72,-72 L-72,10 Z" fill={OL} /><path d="M94,-10 Q98,-62 72,-72 L72,10 Z" fill={OL} /></> : <path d="M-95,-10 Q-110,-120 0,-120 Q110,-120 95,-10 Q60,-70 0,-70 Q-60,-70 -95,-10" fill={OL} />}{H?.moustache && <path d="M-34,44 Q0,24 34,44 Q0,56 -34,44 Z" fill={OL} />}<path d="M-45,0 q15,10 30,0 M15,0 q15,10 30,0" stroke={OL} strokeWidth={6} fill="none" /><text x={110} y={-90} fontFamily="Poppins" fontWeight={900} fontSize={50} fill="#C5CAE9">z z</text></g>
      <path d="M90,1180 Q540,1120 990,1180 L990,1300 L90,1300 Z" fill="#7986CB" stroke={OL} strokeWidth={SW} />
      <g transform="translate(330,980)"><ellipse cx={0} cy={0} rx={160} ry={120} fill="#FFF59D" opacity={glow} /></g>
      {opt?.dir === 'sleep' ? <g transform={`translate(${200 + buzz},1390) rotate(${buzz})`}><rect x={-20} y={70} width={400} height={330} rx={14} fill="#8D5A3B" stroke={OL} strokeWidth={SW} /><rect x={110} y={-200} width={150} height={262} rx={22} fill="#111" stroke={OL} strokeWidth={6} /><rect x={122} y={-182} width={126} height={226} rx={10} fill="#25D366" /><text x={185} y={-50} textAnchor="middle" fontSize={70}>💬</text></g> : <Person x={300} y={1720} s={0.9} mood="worry" look={H} armR={-150 + buzz} armL={-140} hold="phone" />}
      {opt?.left === 'quiet' ? <g transform="translate(400,760)"><rect width={300} height={90} rx={20} fill="#B00020" stroke={OL} strokeWidth={5} /><text x={150} y={58} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={38} fill="#fff">0 jawab</text></g> : <g transform={`translate(${420 + buzz},760)`}><rect width={250} height={90} rx={20} fill="#25D366" stroke={OL} strokeWidth={5} /><text x={125} y={58} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={38} fill="#fff">+{Math.min(99, 12 + Math.floor(f / 6))} msg</text></g>}
    </svg>;
  }
  if (kind === 'dinner') {
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill="#FFE0B2" /><rect x={0} y={1250} width={1080} height={670} fill="#BCAAA4" stroke={OL} strokeWidth={SW} />
      <rect x={380} y={360} width={320} height={240} fill="#FFF8E1" stroke={OL} strokeWidth={SW} /><path d="M400,580 L520,460 L600,540 L680,480 L680,580 Z" fill="#AED581" />
      <circle cx={540} cy={240} r={40} fill="#FFF59D" stroke={OL} strokeWidth={5} /><path d="M540,200 L540,120" stroke={OL} strokeWidth={6} />
      <Person x={250} y={1560} s={0.75} mood="worry" t0={4} look={{skin: '#D9A07A', saree: '#C1121F', hair: OL}} armR={20} armL={-20} />
      <Person x={820} y={1560} s={0.75} mood="worry" t0={11} look={{skin: '#D9A07A', shirt: '#4FC3F7', vest: '#4FC3F7', pants: '#3D405B', hair: OL, kid: true}} armR={10} />
      <Person x={540} y={1640} s={0.85} mood="worry" talk look={H} armR={-120} armL={20} hold="phone" />
      <rect x={60} y={1300} width={960} height={60} rx={14} fill="#8D6E63" stroke={OL} strokeWidth={SW} /><rect x={110} y={1360} width={40} height={300} fill="#6D4C41" /><rect x={930} y={1360} width={40} height={300} fill="#6D4C41" />
      {[200, 420, 660, 860].map((x, i) => <g key={i}><ellipse cx={x} cy={1290} rx={80} ry={22} fill="#fff" stroke={OL} strokeWidth={5} /><ellipse cx={x} cy={1282} rx={50} ry={12} fill={['#FFB74D', '#FFF176', '#A1887F', '#FFB74D'][i]} />
        <path d={`M${x - 20},${1250 - (f % 40)} q10,-20 0,-40`} stroke="#fff" strokeWidth={5} fill="none" opacity={i === 2 ? 0 : 0.7} /></g>)}
      <g transform="translate(540,1180)"><text textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={44} fill="#1E88E5">❄ खाना ठंडा</text></g>
    </svg>;
  }
  if (kind === 'weblock') {
    // website the owner paid for, but it is not his. dir: out = developer walks off with the key, off = site down, in = owner holds the key
    const d = opt?.dir as string; const off = d === 'off'; const good = d === 'in';
    const lk = pop(6, 7); const run = interpolate(f, [0, 120], [0, 90], clamp);
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <Sky top={good ? '#1E8F6B' : '#2A1E5C'} bot={good ? '#BDF2D5' : '#F0708A'} />
      {Array.from({length: 9}, (_, i) => <rect key={i} x={i * 130 - 20} y={1120 - ((i * 71) % 190)} width={122} height={900} fill={good ? '#187A5B' : '#231750'} />)}
      {Array.from({length: 24}, (_, i) => <rect key={i} x={(i * 130) % 1080 + 16} y={1150 + Math.floor(i / 8) * 70} width={26} height={34} fill={(i * 7 + Math.floor(f / 25)) % 5 ? '#FFD166' : '#4A3B7C'} opacity={0.8} />)}
      <rect y={1540} width={1080} height={380} fill="#5B4B8A" stroke={OL} strokeWidth={SW} />
      <g transform="translate(0,20)">
        <rect x={130} y={350} width={820} height={500} rx={30} fill="#20222B" stroke={OL} strokeWidth={10} />
        <rect x={158} y={378} width={764} height={444} rx={10} fill={off ? '#E9E9EE' : '#fff'} />
        <rect x={158} y={378} width={764} height={58} rx={10} fill="#D5D8E2" /><circle cx={190} cy={407} r={11} fill="#FF5F57" /><circle cx={224} cy={407} r={11} fill="#FEBC2E" /><circle cx={258} cy={407} r={11} fill="#28C840" />
        <rect x={290} y={388} width={600} height={38} rx={19} fill="#fff" /><text x={312} y={416} fontFamily="Poppins" fontWeight={700} fontSize={27} fill="#444">{opt?.sign || 'www.meri-website'}</text>
        {off ? <g><text x={540} y={600} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={118} fill="#8B0015">BAND</text>
          <text x={540} y={690} textAnchor="middle" fontFamily="Poppins" fontWeight={800} fontSize={48} fill="#444">Website nahi khul rahi</text>
          <rect x={290} y={728} width={500} height={18} rx={9} fill="#ccc" /><rect x={290} y={728} width={(f * 9) % 500} height={18} rx={9} fill="#8B0015" /></g>
          : <g><rect x={158} y={436} width={764} height={210} fill="#C97B4A" /><rect x={250} y={520} width={300} height={90} rx={26} fill="#2F6690" stroke={OL} strokeWidth={6} /><rect x={225} y={555} width={350} height={64} rx={20} fill="#3A7CA5" stroke={OL} strokeWidth={6} />
            <text x={750} y={530} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={52} fill="#fff">SAMEER</text><text x={750} y={585} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={42} fill="#FFE08A">FURNITURE</text>
            {[0, 1, 2].map(i => <g key={i}><rect x={190 + i * 240} y={670} width={216} height={130} rx={14} fill={['#FFD9A8', '#CDE7F0', '#E3D4F5'][i]} stroke={OL} strokeWidth={5} /><rect x={210 + i * 240} y={756} width={110} height={20} rx={10} fill="#0008" /></g>)}</g>}
        <path d="M70,850 L1010,850 L1050,905 L30,905 Z" fill="#B8BCC8" stroke={OL} strokeWidth={8} />
        {!off && <g transform={`translate(540,650) scale(${lk}) rotate(${Math.sin(f / 7) * 4})`}>
          <path d={good ? 'M-62,-40 v-60 a62,62 0 0 1 120,-20' : 'M-62,-40 v-60 a62,62 0 0 1 124,0 v60'} fill="none" stroke={OL} strokeWidth={46} /><path d={good ? 'M-62,-40 v-60 a62,62 0 0 1 120,-20' : 'M-62,-40 v-60 a62,62 0 0 1 124,0 v60'} fill="none" stroke="#DDE1EA" strokeWidth={28} />
          <rect x={-120} y={-50} width={240} height={180} rx={28} fill={good ? '#12B76A' : '#FFC300'} stroke={OL} strokeWidth={10} /><circle cy={28} r={24} fill={OL} /><rect x={-10} y={30} width={20} height={54} rx={8} fill={OL} /></g>}
      </g>
      <Person x={300} y={1690} s={0.92} look={H} mood={good ? 'happy' : off ? 'worry' : 'shock'} armL={good ? 120 : 30} armR={good ? -120 : off ? -20 : -70} hold={off ? 'phone' : null} />
      {!off && !good && <g transform={`translate(${run},0)`}><Person x={690} y={1690} s={0.86} look={LOOKS.young} mood="happy" walk armR={-70} armL={20} hold={null} />
        <g transform={`translate(835,1130) rotate(${-20 + Math.sin(f / 4) * 12})`}><circle r={44} fill="none" stroke={OL} strokeWidth={34} /><circle r={44} fill="none" stroke="#FFD600" strokeWidth={18} /><path d="M40,0 h110 v34 M112,0 v28" fill="none" stroke={OL} strokeWidth={32} /><path d="M40,0 h110 v34 M112,0 v28" fill="none" stroke="#FFD600" strokeWidth={16} /></g></g>}
      {off && <g transform={`translate(760,1140) scale(${pop(14, 8)}) rotate(4)`}><rect x={-230} y={-110} width={460} height={210} rx={34} fill="#fff" stroke={OL} strokeWidth={8} /><text y={-30} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={50} fill={OL}>Developer</text><text y={46} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={54} fill="#8B0015">17 call, 0 jawab</text></g>}
      {good && <g transform={`translate(560,1090) scale(${pop(8, 8)}) rotate(${-14 + Math.sin(f / 9) * 8})`}><circle r={60} fill="none" stroke={OL} strokeWidth={44} /><circle r={60} fill="none" stroke="#FFD600" strokeWidth={24} /><path d="M56,0 h190 v52 M190,0 v44" fill="none" stroke={OL} strokeWidth={42} /><path d="M56,0 h190 v52 M190,0 v44" fill="none" stroke="#FFD600" strokeWidth={22} /></g>}
    </svg>;
  }
  if (kind === 'checklist') {
    // one big paper that fills up row by row. opt.rows = all rows, opt.n = rows visible, last one is new (n 0 = empty list)
    const rows = opt?.rows || []; const n = opt?.n ?? rows.length; const all = opt?.dir === 'in';
    const ic = (k: string) => k === 'globe' ? <g fill="none" stroke={OL} strokeWidth={6}><circle r={36} fill="#8FD3FF" /><ellipse rx={16} ry={36} /><path d="M-36,0 h72 M-30,-18 h60 M-30,18 h60" /></g>
      : k === 'key' ? <g><circle cx={-16} r={20} fill="none" stroke={OL} strokeWidth={18} /><circle cx={-16} r={20} fill="none" stroke="#FFD600" strokeWidth={8} /><path d="M6,0 h38 v16 M28,0 v14" fill="none" stroke={OL} strokeWidth={14} /></g>
      : k === 'cal' ? <g><rect x={-34} y={-32} width={68} height={66} rx={8} fill="#fff" stroke={OL} strokeWidth={6} /><rect x={-34} y={-32} width={68} height={22} fill="#D7263D" stroke={OL} strokeWidth={6} /><text y={26} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={34} fill={OL}>₹</text></g>
      : <g><path d="M-38,-26 h26 l10,12 h40 v46 h-76 Z" fill="#FFB703" stroke={OL} strokeWidth={6} strokeLinejoin="round" /><path d="M-14,10 l-10,8 l10,8 M14,10 l10,8 l-10,8" fill="none" stroke={OL} strokeWidth={5} /></g>;
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill={all ? '#0F7B53' : '#1B2A6B'} />
      {Array.from({length: 14}, (_, i) => <path key={i} d={`M${-200 + i * 120 + (f * 0.8) % 120},0 l-500,1920`} stroke={all ? '#13895D' : '#22347F'} strokeWidth={46} />)}
      <g transform={`rotate(${Math.sin(f / 26) * 0.6},540,900)`}>
        <rect x={104} y={376} width={900} height={930} rx={26} fill="#0006" /><rect x={90} y={356} width={900} height={930} rx={26} fill="#FFFDF3" stroke={OL} strokeWidth={9} />
        <rect x={400} y={322} width={280} height={74} rx={20} fill="#9AA3B5" stroke={OL} strokeWidth={8} /><circle cx={540} cy={350} r={14} fill={OL} />
        <text x={540} y={468} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={58} fill={OL}>{opt?.sign || 'PAISA DENE SE PEHLE'}</text>
        <path d="M140,496 h800" stroke={OL} strokeWidth={6} strokeDasharray="18 12" />
        {rows.map((r, i) => { const vis = i < n; const nw = !all && i === n - 1; const p = nw ? pop(5, 9) : 1; const y = 596 + i * 178; const c = ['#FF8FAB', '#80ED99', '#FFD166', '#90DBF4'][i % 4];
          return <g key={i} transform={`translate(540,${y}) scale(${nw ? 0.7 + p * 0.3 + Math.sin(f / 8) * 0.008 : 1})`}>
            <rect x={-415} y={-76} width={830} height={154} rx={26} fill={vis ? (nw || all ? c : '#EDEBE1') : '#F4F1E6'} stroke={vis ? OL : '#C9C4B3'} strokeWidth={vis ? 7 : 5} strokeDasharray={vis ? undefined : '16 14'} />
            {vis ? <><g transform="translate(-350,0)">{ic(r.ic)}</g><text x={-280} y={0} fontFamily="Poppins" fontWeight={900} fontSize={46} fill={OL}>{r.q}</text><text x={-280} y={50} fontFamily="Poppins" fontWeight={700} fontSize={35} fill="#333">{r.s}</text>
              {(all || !nw) && <g transform={`translate(384,-52) scale(${all ? pop(4 + i * 6, 8) : 1})`}><circle r={34} fill="#12B76A" stroke={OL} strokeWidth={6} /><path d="M-15,1 l11,12 l20,-24" fill="none" stroke="#fff" strokeWidth={9} strokeLinecap="round" /></g>}</>
              : <text y={22} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={66} fill="#B9B3A0">{i + 1}. ???</text>}
          </g>; })}
      </g>
      {rows.length > 0 && <Person x={540} y={2235} s={1} look={H} mood={all ? 'happy' : 'neutral'} talk armL={-150 + Math.sin(f / 9) * 8} armR={30} hold={null} />}
    </svg>;
  }
  if (kind === 'chatfull') {
    const chat = opt?.chat || [];
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill="#ECE5DD" />
      {Array.from({length: 40}, (_, i) => <circle key={i} cx={(i * 137) % 1080} cy={(i * 263) % 1920} r={8} fill="#D9D2C9" />)}
      <rect x={0} y={0} width={1080} height={510} fill="#075E54" /><circle cx={140} cy={440} r={50} fill="#B2DFDB" stroke="#fff" strokeWidth={4} />
      <text x={220} y={445} fontFamily="Poppins" fontWeight={800} fontSize={50} fill="#fff">{opt?.sign || 'Customer'}</text><text x={220} y={488} fontFamily="Poppins" fontSize={32} fill="#C8E6C9">{f % 60 < 30 ? 'typing…' : 'online'}</text>
      {chat.map((m, i) => { const d = 8 + i * 22; const p = spring({frame: f - d, fps, config: {damping: 12}}); const me = m.from === 'b'; const y = 560 + i * 225;
        return <g key={i} transform={`translate(${me ? 80 : 1000},${y}) scale(${p})`}>
          <rect x={me ? 0 : -820} y={0} width={820} height={180} rx={36} fill={me ? '#fff' : '#DCF8C6'} stroke={OL} strokeWidth={5} />
          <foreignObject x={me ? 30 : -790} y={20} width={760} height={150}><div style={{fontFamily: 'Poppins', fontWeight: 700, fontSize: 46, color: '#111', lineHeight: 1.2}}>{m.t}</div></foreignObject>
          {!me && <text x={-70} y={160} fontFamily="Poppins" fontSize={34} fill="#34B7F1">✓✓</text>}</g>; })}
      <rect x={0} y={1720} width={1080} height={200} fill="#F0F0F0" /><rect x={40} y={1760} width={860} height={110} rx={55} fill="#fff" stroke="#ccc" strokeWidth={4} /><circle cx={980} cy={1815} r={60} fill="#25D366" />
    </svg>;
  }
  if (kind === 'clock') {
    // with opt.time the hands spin fast and stop on that time; without it they keep spinning
    const [ch, cm] = (opt?.time || '').split(':').map(Number); const tgt = opt?.time ? ((ch % 12) * 60 + cm) * 6 : 0;
    const sp = opt?.time ? interpolate(f, [0, 42], [tgt - 2160, tgt], {...clamp, easing: (t: number) => 1 - Math.pow(1 - t, 3)}) : f * 18;
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill="#263238" />
      {Array.from({length: 12}, (_, i) => <rect key={i} x={0} y={i * 160} width={1080} height={80} fill="#2E3B42" />)}
      <g transform="translate(540,800)"><circle r={330} fill="#fff" stroke={OL} strokeWidth={14} />
        {Array.from({length: 12}, (_, i) => <rect key={i} x={-6} y={-300} width={12} height={40} fill={OL} transform={`rotate(${i * 30})`} />)}
        <rect x={-10} y={-200} width={20} height={200} rx={10} fill={OL} transform={`rotate(${sp / 12})`} /><rect x={-6} y={-280} width={12} height={280} rx={6} fill="#D7263D" transform={`rotate(${sp})`} /><circle r={22} fill={OL} /></g>
      {[0, 1, 2].map(i => { const t = ((f + i * 20) % 60) / 60; return <g key={i} transform={`translate(${200 + i * 340},${1300 + t * 300}) rotate(${t * 60})`} opacity={1 - t}><rect x={-80} y={-90} width={160} height={180} fill="#fff" stroke={OL} strokeWidth={6} /><rect x={-80} y={-90} width={160} height={50} fill="#D7263D" /><text y={50} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={70} fill={OL}>{18 + i}</text></g>; })}
      <text x={540} y={1250} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={80} fill="#FFD600">{opt?.sign || 'समय निकल रहा है'}</text>
    </svg>;
  }
  if (kind === 'chart') {
    const bars = opt?.bars || [{l: 'पहले', v: 30, tone: 'loss'}, {l: 'अब', v: 90, tone: 'gain'}];
    const max = Math.max(...bars.map(b => b.v)); const W = 760 / bars.length;
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill="#FAFAFA" />
      {Array.from({length: 9}, (_, i) => <path key={i} d={`M140,${600 + i * 110} L980,${600 + i * 110}`} stroke="#E0E0E0" strokeWidth={4} />)}
      <path d="M140,560 L140,1500 L980,1500" stroke={OL} strokeWidth={10} fill="none" />
      {bars.map((b, i) => { const p = interpolate(spring({frame: f - 10 - i * 12, fps, config: {damping: 14}}), [0, 1], [0, 1]); const h = (b.v / max) * 820 * p; const x = 180 + i * W;
        const c = b.tone === 'gain' ? '#0FA958' : b.tone === 'loss' ? '#B00020' : '#3FA7D6';
        return <g key={i}><rect x={x} y={1500 - h} width={W - 60} height={h} fill={c} stroke={OL} strokeWidth={6} />
          <text x={x + (W - 60) / 2} y={1480 - h - 20} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={64} fill={c}>{Math.round(b.v * p)}</text>
          <text x={x + (W - 60) / 2} y={1580} textAnchor="middle" fontFamily="Poppins" fontWeight={800} fontSize={48} fill={OL}>{b.l}</text></g>; })}
      <Person x={900} y={1880} s={0.55} mood={bars[bars.length - 1].tone === 'gain' ? 'happy' : 'worry'} look={H} armR={-150} />
    </svg>;
  }
  if (kind === 'money') {
    const out = opt?.dir !== 'in';
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill={out ? '#FFEBEE' : '#E8F5E9'} />
      <g transform="translate(540,1300)"><rect x={-220} y={-140} width={440} height={280} rx={40} fill="#6D4C41" stroke={OL} strokeWidth={SW} /><rect x={60} y={-50} width={180} height={100} rx={30} fill="#8D6E63" stroke={OL} strokeWidth={SW} /><circle cx={130} cy={0} r={18} fill="#FFD600" /></g>
      {Array.from({length: 10}, (_, i) => { const t = ((f * 1.2 + i * 14) % 90) / 90; const sx = 540 + (i - 5) * 30, sy = 1250; const ex = 540 + (i - 5) * 150 + Math.sin(i) * 80, ey = 200 + (i % 3) * 120;
        const [x, y] = out ? [sx + (ex - sx) * t, sy + (ey - sy) * t] : [ex + (sx - ex) * t, ey + (sy - ey) * t];
        return <g key={i} transform={`translate(${x},${y}) rotate(${t * 360 * (i % 2 ? 1 : -1)})`} opacity={out ? 1 - t * 0.6 : 0.4 + t * 0.6}><rect x={-90} y={-45} width={180} height={90} rx={8} fill="#A5D6A7" stroke={OL} strokeWidth={5} /><text y={18} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={48} fill="#1B5E20">₹</text></g>; })}
      <Person x={540} y={1880} s={0.7} mood={out ? 'shock' : 'happy'} look={H} armL={-150} armR={-150} />
    </svg>;
  }
  if (kind === 'party') {
    const full = opt?.dir === 'in';
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill="#1B1464" /><rect y={1450} width={1080} height={470} fill="#6D4C41" />
      {Array.from({length: 5}, (_, b) => { const t = ((f + b * 23) % 70) / 70; const cx = 130 + b * 210, cy = 480 + (b % 2) * 150; return <g key={b} opacity={1 - t}>{Array.from({length: 12}, (_, i) => { const a = (i / 12) * Math.PI * 2; const r = 30 + t * 150; return <circle key={i} cx={cx + Math.cos(a) * r} cy={cy + Math.sin(a) * r} r={9} fill={['#FFD600', '#FF4FA3', '#00E5FF', '#7CFC00', '#FF7043'][b]} />; })}</g>; })}
      {Array.from({length: 14}, (_, i) => <circle key={i} cx={i * 84} cy={760 + Math.sin(i * 0.9) * 26} r={16} fill={(Math.floor(f / 8) + i) % 2 ? '#FFD600' : '#FF7043'} stroke={OL} strokeWidth={4} />)}
      <rect x={250} y={830} width={580} height={130} rx={24} fill="#C1121F" stroke={OL} strokeWidth={SW} /><text x={540} y={920} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={66} fill="#fff">{opt?.sign || 'NEW YEAR'}</text>
      {full && [210, 540, 870].map((x, i) => <Person key={i} x={x} y={1500 + Math.sin(f / 6 + i) * 8} s={0.62} mood="happy" talk look={[LOOKS.owner_woman, LOOKS.young, LOOKS.salon][i]} armL={150 + Math.sin(f / 5 + i) * 15} armR={-150 + Math.sin(f / 5 + i) * 15} />)}
      {(full ? [190, 540, 890] : [170, 910]).map((x, i) => <g key={i} transform={full ? undefined : `translate(0,-120)`}><ellipse cx={x} cy={1500} rx={150} ry={44} fill="#fff" stroke={OL} strokeWidth={SW} /><rect x={x - 12} y={1540} width={24} height={150} fill="#4E342E" stroke={OL} strokeWidth={5} />
        <g transform={`translate(${x},${1440 + Math.sin(f / 9 + i) * 5})`}><rect x={-88} y={-34} width={176} height={68} rx={14} fill={full ? '#12B76A' : '#B00020'} stroke={OL} strokeWidth={6} /><text y={16} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={42} fill="#fff">{full ? 'FULL' : 'KHAALI'}</text></g></g>)}
      {!full && <Person x={540} y={1840} s={1.05} mood="worry" look={H} armL={-140 + Math.sin(f / 7) * 8} armR={-140} />}
    </svg>;
  }
  if (kind === 'salon') {
    const full = opt?.dir === 'in'; const hh = opt?.time || (full ? '3:10' : '3:10');
    const cust: Look[] = [LOOKS.young, {skin: '#C98B5E', shirt: '#4FC3F7', vest: '#4FC3F7', pants: '#3D405B', hair: OL, moustache: true}, {skin: '#D9A07A', shirt: '#F4D35E', vest: '#F4D35E', pants: '#3D405B', hair: OL}];
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill={full ? '#BDEBE4' : '#CFC6E8'} />
      {Array.from({length: 9}, (_, i) => <rect key={i} x={i * 120} y={0} width={60} height={1470} fill="#fff" opacity={0.16} />)}
      <rect y={1470} width={1080} height={450} fill="#E9DCC9" />{Array.from({length: 10}, (_, i) => <path key={i} d={`M${i * 120},1470 L${i * 150 - 140},1920`} stroke="#C9B79C" strokeWidth={5} />)}
      <g transform={`translate(925,${560 + Math.sin(f / 14) * 4})`}><circle r={92} fill="#fff" stroke={OL} strokeWidth={SW} /><path d="M0,0 L0,-62" stroke={OL} strokeWidth={9} strokeLinecap="round" transform={`rotate(${f * 6})`} /><path d="M0,0 L44,0" stroke="#C1121F" strokeWidth={11} strokeLinecap="round" /><text y={62} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={34} fill={OL}>{hh}</text></g>
      <g transform="translate(60,470)"><rect width={64} height={210} rx={30} fill="#fff" stroke={OL} strokeWidth={SW} /><clipPath id="pole"><rect width={64} height={210} rx={30} /></clipPath><g clipPath="url(#pole)">{Array.from({length: 9}, (_, i) => <path key={i} d={`M-10,${i * 60 - 120 + (f * 2) % 120} l84,-46 v24 l-84,46 z`} fill={i % 2 ? '#C1121F' : '#1D3557'} />)}</g></g>
      {[190, 540, 890].map((x, i) => <g key={i}>
        <rect x={x - 125} y={780} width={250} height={330} rx={34} fill="#EAF6FF" stroke={OL} strokeWidth={SW} /><path d={`M${x - 80},1060 L${x + 40},820`} stroke="#fff" strokeWidth={22} opacity={0.9} />
        {[0, 1, 2, 3].map((b) => <circle key={b} cx={x - 96 + b * 64} cy={762} r={15} fill={(Math.floor(f / 9) + b + i) % 2 ? '#FFE066' : '#FFB703'} stroke={OL} strokeWidth={4} />)}
        <rect x={x - 135} y={1112} width={270} height={26} rx={8} fill="#8D5A3B" stroke={OL} strokeWidth={5} />
        {full && <Person x={x} y={1610} s={0.6} mood="happy" look={cust[i]} armL={12} armR={-12} t0={i * 5} />}
        <g transform={`translate(${x},1400) rotate(${full ? 0 : Math.sin(f / 16 + i) * 2})`}>{!full && <rect x={-78} y={-150} width={156} height={170} rx={34} fill="#D7263D" stroke={OL} strokeWidth={SW} />}<rect x={-96} y={12} width={192} height={58} rx={24} fill="#B51D32" stroke={OL} strokeWidth={SW} /><rect x={-112} y={-34} width={30} height={70} rx={14} fill="#333" /><rect x={82} y={-34} width={30} height={70} rx={14} fill="#333" /><rect x={-13} y={70} width={26} height={76} fill="#9AA5B1" stroke={OL} strokeWidth={5} /><ellipse cy={150} rx={76} ry={20} fill="#9AA5B1" stroke={OL} strokeWidth={6} /></g>
        <g transform={`translate(${x},${1216 + Math.sin(f / 9 + i) * 6})`}>{(!full || true) && <g transform={full ? 'translate(0,-250)' : undefined}><rect x={-92} y={-34} width={184} height={68} rx={14} fill={full ? '#12B76A' : '#B00020'} stroke={OL} strokeWidth={6} /><text y={16} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={42} fill="#fff">{full ? 'FULL' : 'KHAALI'}</text></g>}</g></g>)}
      {!full && <Person x={365} y={1850} s={0.9} mood="worry" talk look={H} armL={-140 + Math.sin(f / 7) * 8} armR={-140} />}
      {full && <Person x={365} y={1890} s={0.8} mood="happy" talk look={H} armR={-140 + Math.sin(f / 4) * 14} armL={20} />}
    </svg>;
  }
  if (kind === 'cv') {
    const n = Math.round(interpolate(f, [0, 26], [180, Number(opt?.left || 214)], clamp));
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill="#C9D6EE" />
      {Array.from({length: 9}, (_, i) => <rect key={i} x={i * 120} y={0} width={60} height={1400} fill="#fff" opacity={0.18} />)}
      <rect y={1400} width={1080} height={520} fill="#C9A27A" stroke={OL} strokeWidth={SW} />
      {Array.from({length: 9}, (_, i) => { const p = ((f + i * 15) % 130) / 130; return <g key={i} transform={`translate(${70 + ((i * 251) % 940)},${380 + p * 1050}) rotate(${Math.sin(f / 12 + i) * 22}) scale(0.8)`} opacity={0.85}><rect x={-50} y={-66} width={100} height={132} rx={8} fill="#fff" stroke={OL} strokeWidth={5} /><circle cx={-22} cy={-36} r={14} fill="#90A4AE" />{[0, 1, 2].map((k) => <rect key={k} x={-34} y={-4 + k * 20} width={68 - k * 12} height={8} fill="#90A4AE" />)}</g>; })}
      <g transform="translate(110,560)"><rect width={860} height={410} rx={30} fill="#1F2937" stroke={OL} strokeWidth={SW} /><rect x={26} y={26} width={808} height={358} rx={16} fill="#fff" />
        <text x={228} y={222} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={170} fill={OL}>{n}</text><text x={228} y={318} textAnchor="middle" fontFamily="Poppins" fontWeight={800} fontSize={54} fill={OL}>CV bheje</text>
        <rect x={428} y={60} width={6} height={290} fill="#CBD5E1" />
        <g transform={`translate(632,222) scale(${1 + Math.sin(f / 6) * 0.04})`}><text textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={190} fill="#B00020">0</text></g><text x={632} y={318} textAnchor="middle" fontFamily="Poppins" fontWeight={800} fontSize={54} fill="#B00020">jawab</text></g>
      {Array.from({length: 7}, (_, i) => <rect key={i} x={690 + (i % 2) * 14} y={1500 - i * 26} width={270} height={24} fill={i % 2 ? '#fff' : '#EDEFF5'} stroke={OL} strokeWidth={4} />)}
      <Person x={400} y={1850} s={0.9} mood="worry" talk look={H} armL={-140 + Math.sin(f / 7) * 8} armR={-120} hold="phone" />
    </svg>;
  }
  if (kind === 'flats') {
    const sold = opt?.dir === 'in'; const X = [230, 445, 660, 875], Y = [610, 800, 990];
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <Sky top={sold ? '#7FD3F7' : '#2B3A67'} bot={sold ? '#E3F6FF' : '#8E7CC3'} />
      {!sold && Array.from({length: 26}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={330 + ((i * 97) % 330)} r={3 + (i % 3)} fill="#fff" opacity={0.4 + 0.5 * Math.abs(Math.sin(f / 15 + i))} />)}
      <circle cx={960} cy={440} r={62} fill={sold ? '#FFD93D' : '#FFF6D5'} stroke={OL} strokeWidth={5} />
      {[0, 1].map((i) => <rect key={i} x={i ? 960 : -20} y={900 + i * 60} width={150} height={520} fill={sold ? '#B8D8E8' : '#4A4E7A'} stroke={OL} strokeWidth={5} />)}
      <rect x={110} y={540} width={880} height={870} fill={sold ? '#FFE8C2' : '#C9B8A6'} stroke={OL} strokeWidth={SW} /><rect x={80} y={505} width={940} height={48} rx={8} fill="#B5442E" stroke={OL} strokeWidth={SW} />
      {Y.map((y, r) => X.map((x, c) => { const i = r * 4 + c; const lit = sold || [0, 6, 9].includes(i); const p = sold ? pop(6 + i * 3, 11) : 1; return <g key={i} transform={`translate(${x},${y})`}>
        <rect x={-84} y={-34} width={168} height={128} rx={8} fill={lit ? '#FFE680' : '#39406B'} stroke={OL} strokeWidth={6} /><path d="M0,-34 V94 M-84,30 H84" stroke={OL} strokeWidth={5} />
        <rect x={-94} y={90} width={188} height={22} rx={5} fill="#8D5A3B" stroke={OL} strokeWidth={5} />
        {sold ? <g transform={`rotate(-9) scale(${p})`}><rect x={-78} y={-8} width={156} height={62} rx={10} fill="#12B76A" stroke={OL} strokeWidth={5} /><text y={40} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={42} fill="#fff">SOLD</text></g>
          : !lit && <g transform={`rotate(${Math.sin(f / 12 + i) * 3})`}><rect x={-80} y={-4} width={160} height={54} rx={8} fill="#B00020" stroke={OL} strokeWidth={5} /><text y={38} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={36} fill="#fff">KHAALI</text></g>}</g>; }))}
      <rect x={455} y={1190} width={190} height={220} rx={10} fill="#7A4A2A" stroke={OL} strokeWidth={SW} />
      <rect y={1405} width={1080} height={515} fill={sold ? '#9BD770' : '#5E7A54'} stroke={OL} strokeWidth={SW} /><path d="M430,1410 L650,1410 L860,1920 L220,1920 Z" fill="#D9CBB6" stroke={OL} strokeWidth={5} />
      {[60, 1010].map((x, i) => <g key={i} transform={`translate(${x},1420) rotate(${Math.sin(f / 20 + i) * 2})`}><rect x={-13} y={-120} width={26} height={130} fill="#7A4A2A" stroke={OL} strokeWidth={5} /><circle cy={-180} r={86} fill="#3FA34D" stroke={OL} strokeWidth={6} /></g>)}
      {sold && <Person x={790} y={1840} s={0.72} mood="happy" look={LOOKS.young} armL={-130 + Math.sin(f / 5) * 12} armR={-140} />}
      <Person x={sold ? 330 : 400} y={1870} s={0.9} mood={sold ? 'happy' : 'worry'} talk look={H} armL={sold ? 20 : -140 + Math.sin(f / 7) * 8} armR={sold ? -130 : -120} hold="phone" />
    </svg>;
  }
  if (kind === 'jewel') {
    const good = opt?.dir === 'in';
    const necklace = (x: number, y: number, k: number) => <g key={`n${x}`} transform={`translate(${x},${y}) scale(${k})`}><path d="M-60,-70 Q-78,60 0,86 Q78,60 60,-70 Q0,-100 -60,-70 Z" fill="#7B1E3A" stroke={OL} strokeWidth={6} /><path d="M-40,-60 Q-46,34 0,46 Q46,34 40,-60" fill="none" stroke="#FFC933" strokeWidth={11} />{[-34, -18, 0, 18, 34].map((d, i) => <circle key={i} cx={d} cy={[14, 36, 46, 36, 14][i]} r={9} fill={i % 2 ? '#E63946' : '#FFC933'} stroke={OL} strokeWidth={3} />)}<path d="M0,56 l12,18 l-12,18 l-12,-18 Z" fill="#2EC4B6" stroke={OL} strokeWidth={3} /><g transform={`translate(${Math.sin(f / 9 + x) * 34},${-10 + Math.cos(f / 11 + x) * 26}) rotate(${f * 4})`} opacity={0.5 + 0.5 * Math.sin(f / 5 + x)}><path d="M0,-20 L5,-5 L20,0 L5,5 L0,20 L-5,5 L-20,0 L-5,-5 Z" fill="#fff" /></g></g>;
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill={good ? '#FFE3B3' : '#E9C9CF'} />
      {Array.from({length: 9}, (_, i) => <rect key={i} x={i * 120} y={0} width={60} height={1500} fill="#fff" opacity={0.2} />)}
      {[0, 1].map((r) => <g key={r}><rect x={40} y={690 + r * 250} width={1000} height={24} rx={6} fill="#8D5A3B" stroke={OL} strokeWidth={5} /></g>)}
      {[150, 345, 540, 735, 930].map((x) => necklace(x, 600, 0.95))}{[150, 345, 540, 735, 930].map((x) => necklace(x + 0.5, 850, 0.95))}
      <Person x={good ? 300 : 540} y={1700} s={0.95} mood={good ? 'happy' : 'shock'} talk look={H} armL={good ? 20 : -150 + Math.sin(f / 6) * 8} armR={good ? -100 : -150} hold={good ? undefined : 'phone'} />
      {good && <Person x={760} y={1700} s={0.92} mood="happy" look={{skin: '#E0AC85', saree: '#D90429', hair: '#1b1b1f'}} armL={-120 + Math.sin(f / 6) * 10} armR={30} />}
      {good && <g transform={`translate(545,${1330 + Math.sin(f / 10) * 8}) scale(${1.1 * pop(6, 11)})`}>{necklace(0, 0, 1)}</g>}
      <rect x={0} y={1500} width={1080} height={420} fill="#8D5A3B" stroke={OL} strokeWidth={SW} /><rect x={40} y={1540} width={1000} height={190} rx={16} fill="#CDEFFB" stroke={OL} strokeWidth={6} opacity={0.95} />
      {[130, 290, 450, 610, 770, 930].map((x, i) => <g key={i} transform={`translate(${x},1640)`}><circle r={36} fill="none" stroke="#FFC933" strokeWidth={13} /><path d="M0,-66 l18,18 l-18,20 l-18,-20 Z" fill={i % 2 ? '#7DF9FF' : '#FF5D8F'} stroke={OL} strokeWidth={4} /></g>)}
      {!good && Array.from({length: 11}, (_, i) => { const p = ((f * 1.6 + i * 34) % 374) / 374; const x = [40, 640, 330, 700, 60, 420, 690, 30, 560, 250, 650][i]; const hot = i === 5; return <g key={i} transform={`translate(${x},${1500 - p * 1180}) rotate(${Math.sin(f / 13 + i * 2) * 5})`}><rect width={hot ? 400 : 350} height={92} rx={24} fill={hot ? '#FF5D8F' : '#fff'} stroke={OL} strokeWidth={6} /><text x={hot ? 200 : 175} y={60} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={hot ? 42 : 40} fill={hot ? '#fff' : OL}>{hot ? 'Haar dikhao 💍' : 'Aaj ka rate? 🪙'}</text></g>; })}
    </svg>;
  }
  if (kind === 'bus') {
    const full = opt?.dir === 'in'; const rock = Math.sin(f / (full ? 3 : 14)) * (full ? 5 : 2); const road = full ? (f * 16) % 240 : 0;
    const heads = ['#E8A877', '#C98B5E', '#E0AC85', '#D9A07A', '#C98B5E', '#E8A877']; const hair = [OL, '#5C4033', OL, '#7A7A7A', OL, '#5C4033'];
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <Sky top={full ? '#7FD3F7' : '#1E2A56'} bot={full ? '#E3F6FF' : '#7A74B8'} />
      {!full && Array.from({length: 30}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={320 + ((i * 97) % 360)} r={3 + (i % 3)} fill="#fff" opacity={0.4 + 0.5 * Math.abs(Math.sin(f / 15 + i))} />)}
      <circle cx={900} cy={440} r={66} fill={full ? '#FFD93D' : '#FFF6D5'} stroke={OL} strokeWidth={5} />
      <path d="M-50,1010 L230,590 L420,840 L610,540 L860,850 L1130,640 L1130,1300 L-50,1300 Z" fill={full ? '#78909C' : '#3C4678'} stroke={OL} strokeWidth={SW} strokeLinejoin="round" />
      <path d="M230,590 L292,690 L240,672 L190,712 L176,672 Z M610,540 L690,640 L630,622 L570,668 L546,620 Z" fill="#fff" stroke={OL} strokeWidth={5} />
      {[60, 330, 700, 1010].map((x, i) => <path key={i} d={`M${x - 70},1230 L${x},1010 L${x + 70},1230 Z`} fill={full ? '#2E8B57' : '#26506B'} stroke={OL} strokeWidth={6} />)}
      <rect y={1220} width={1080} height={120} fill={full ? '#8BC34A' : '#3F6A58'} stroke={OL} strokeWidth={SW} /><rect y={1330} width={1080} height={590} fill="#4B4F5C" stroke={OL} strokeWidth={SW} />
      {Array.from({length: 7}, (_, i) => <rect key={i} x={i * 240 - road - 60} y={1590} width={130} height={20} rx={6} fill="#FFE066" />)}
      <g transform={`translate(0,${rock})`}>
        <rect x={50} y={930} width={980} height={440} rx={56} fill="#FF8C42" stroke={OL} strokeWidth={SW + 2} /><rect x={50} y={1180} width={980} height={70} fill="#fff" stroke={OL} strokeWidth={6} />
        {full ? <g><rect x={150} y={840} width={190} height={92} rx={14} fill="#2A9D8F" stroke={OL} strokeWidth={6} /><rect x={370} y={860} width={150} height={72} rx={14} fill="#E63946" stroke={OL} strokeWidth={6} /><rect x={560} y={834} width={210} height={98} rx={14} fill="#457B9D" stroke={OL} strokeWidth={6} /></g> : null}
        {heads.map((c, i) => { const x = 92 + i * 141; const p = full ? pop(4 + i * 3, 11) : 1; return <g key={i}><rect x={x} y={985} width={124} height={150} rx={18} fill={full ? '#CDEFFB' : '#1B2147'} stroke={OL} strokeWidth={6} />
          {full ? <g transform={`translate(${x + 62},${1082 + Math.sin(f / 5 + i) * 4}) scale(${p})`}><ellipse rx={36} ry={42} fill={c} stroke={OL} strokeWidth={5} /><path d="M-37,-6 Q-40,-50 0,-50 Q40,-50 37,-6 Q20,-28 0,-28 Q-20,-28 -37,-6" fill={hair[i]} /><circle cx={-13} cy={0} r={4} fill={OL} /><circle cx={13} cy={0} r={4} fill={OL} /><path d="M-15,14 Q0,34 15,14 Z" fill="#fff" stroke={OL} strokeWidth={4} /></g>
            : <g transform={`translate(${x + 62},1062) rotate(${Math.sin(f / 12 + i) * 3})`}><rect x={-58} y={-24} width={116} height={48} rx={8} fill="#B00020" stroke={OL} strokeWidth={4} /><text y={13} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={29} fill="#fff">KHAALI</text></g>}</g>; })}
        <rect x={948} y={985} width={70} height={200} rx={14} fill={full ? '#CDEFFB' : '#1B2147'} stroke={OL} strokeWidth={6} /><circle cx={1004} cy={1300} r={20} fill="#FFF59D" stroke={OL} strokeWidth={5} />
        <text x={470} y={1232} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={48} fill={OL}>{opt?.sign || 'MANALI TOUR'}</text>
        {[230, 800].map((x, i) => <g key={i} transform={`translate(${x},1370) rotate(${full ? f * 22 : 0})`}><circle r={74} fill="#22252E" stroke={OL} strokeWidth={6} /><circle r={36} fill="#CBD5E1" stroke={OL} strokeWidth={5} /><path d="M-30,0 H30 M0,-30 V30" stroke={OL} strokeWidth={7} /></g>)}
      </g>
      {!full && <Person x={560} y={1900} s={0.8} mood="worry" talk look={H} armL={-140 + Math.sin(f / 7) * 8} armR={-120} hold="phone" />}
    </svg>;
  }
  if (kind === 'station') {
    const mv = Math.max(0, f - 40) * 0.9; const ma: Look = {skin: '#D9A07A', saree: '#C1121F', hair: OL};
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <Sky top="#1A2350" bot="#6C67AE" />
      {Array.from({length: 26}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={420 + ((i * 97) % 300)} r={3 + (i % 3)} fill="#fff" opacity={0.4 + 0.5 * Math.abs(Math.sin(f / 15 + i))} />)}
      <g transform={`translate(${-mv},0)`}><rect x={-200} y={900} width={2400} height={420} rx={30} fill="#2F6DB5" stroke={OL} strokeWidth={SW + 2} /><rect x={-200} y={1160} width={2400} height={46} fill="#FFD166" stroke={OL} strokeWidth={5} /><rect x={-200} y={870} width={2400} height={44} rx={16} fill="#8FA3B8" stroke={OL} strokeWidth={6} />
        {Array.from({length: 10}, (_, i) => <g key={i}><rect x={-140 + i * 230} y={965} width={i % 4 === 2 ? 110 : 160} height={i % 4 === 2 ? 340 : 140} rx={14} fill={i % 4 === 2 ? '#1D3F6E' : '#FFE9A8'} stroke={OL} strokeWidth={6} />{i % 4 !== 2 && <path d={`M${-140 + i * 230},1012 h160 M${-140 + i * 230},1058 h160`} stroke={OL} strokeWidth={5} />}</g>)}</g>
      <path d="M-20,640 L1100,560 L1100,625 L-20,705 Z" fill="#7C8AA5" stroke={OL} strokeWidth={SW} />{[70, 1000].map((x) => <rect key={x} x={x} y={640} width={34} height={820} fill="#5C6784" stroke={OL} strokeWidth={6} />)}
      <g transform={`translate(400,720) rotate(${Math.sin(f / 22) * 0.8})`}><path d="M40,-60 V0 M360,-90 V0" stroke={OL} strokeWidth={8} /><rect width={400} height={118} rx={10} fill="#FFD60A" stroke={OL} strokeWidth={SW} /><text x={200} y={78} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={opt?.sign && opt.sign.length > 9 ? 46 : 56} fill={OL}>{opt?.sign || 'STATION'}</text></g>
      <g transform="translate(230,790)"><path d="M0,-100 V-80" stroke={OL} strokeWidth={8} /><circle r={78} fill="#fff" stroke={OL} strokeWidth={SW} /><text y={17} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={46} fill={OL}>{opt?.time || '11:05'}</text></g>
      <rect y={1400} width={1080} height={520} fill="#B9AEB8" stroke={OL} strokeWidth={SW} /><rect y={1400} width={1080} height={34} fill="#FFD60A" stroke={OL} strokeWidth={5} />
      {Array.from({length: 6}, (_, i) => <path key={i} d={`M${i * 216 + 40},1434 L${i * 300 - 180},1920`} stroke="#9A8F9C" strokeWidth={5} />)}
      <Person x={730} y={1830} s={0.86} mood="worry" look={ma} armL={-150 + Math.sin(f / 6) * 14} armR={20} />
      <Person x={360} y={1850} s={0.94} mood="worry" talk look={H} armL={16} armR={-130 + Math.sin(f / 7) * 10} />
      <g transform="translate(180,1700)"><rect x={-70} y={-20} width={140} height={170} rx={16} fill="#C1440E" stroke={OL} strokeWidth={SW} /><path d="M-30,-20 V-52 H30 V-20 M-70,40 H70" stroke={OL} strokeWidth={9} fill="none" /></g>
    </svg>;
  }
  if (kind === 'desks') {
    const on = opt?.dir === 'in'; const D = [[210, 1010], [540, 1010], [870, 1010], [210, 1290], [540, 1290], [870, 1290]];
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill={on ? '#D8F3E6' : '#343B66'} />
      <rect x={90} y={500} width={900} height={330} rx={14} fill={on ? '#8FDBFA' : '#141A3A'} stroke={OL} strokeWidth={SW} />
      {Array.from({length: 9}, (_, i) => { const h = 90 + ((i * 67) % 150); return <g key={i}><rect x={102 + i * 98} y={822 - h} width={90} height={h} fill={on ? '#5B8DB8' : '#262D5C'} stroke={OL} strokeWidth={4} />{!on && [0, 1, 2].map((k) => <rect key={k} x={118 + i * 98 + (k % 2) * 34} y={840 - h + k * 28} width={18} height={14} fill={(Math.floor(f / 24) + i + k) % 4 ? '#FFE066' : '#3A4274'} />)}</g>; })}
      <circle cx={890} cy={575} r={40} fill={on ? '#FFD93D' : '#FFF6D5'} stroke={OL} strokeWidth={5} /><path d="M390,500 V830 M690,500 V830" stroke={OL} strokeWidth={9} />
      <rect y={1420} width={1080} height={500} fill={on ? '#C9B79C' : '#4A4468'} stroke={OL} strokeWidth={SW} />
      {D.map(([x, y], i) => { const p = on ? pop(4 + i * 3, 11) : 1; return <g key={i} transform={`translate(${x},${y})`}>
        <rect x={-92} y={-96} width={184} height={122} rx={12} fill="#1F2430" stroke={OL} strokeWidth={6} /><rect x={-80} y={-84} width={160} height={96} rx={6} fill={on ? '#12B76A' : '#0E1226'} />
        <g transform={`scale(${p})`}><text y={-20} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={34} fill={on ? '#fff' : '#FF5C6C'}>{on ? 'DEMO ✓' : 'KHAALI'}</text></g>
        <rect x={-14} y={26} width={28} height={26} fill="#5C6784" stroke={OL} strokeWidth={5} /><rect x={-140} y={50} width={280} height={24} rx={6} fill="#A46A3C" stroke={OL} strokeWidth={6} /><path d="M-118,74 V124 M118,74 V124" stroke={OL} strokeWidth={10} />
        {!on && <g transform={`translate(0,92) rotate(${Math.sin(f / 18 + i) * 3})`}><rect x={-44} y={-22} width={88} height={62} rx={16} fill="#D7263D" stroke={OL} strokeWidth={5} /></g>}</g>; })}
      <Person x={on ? 330 : 540} y={1880} s={0.92} mood={on ? 'happy' : 'worry'} talk look={H} armL={on ? 20 : -140 + Math.sin(f / 7) * 8} armR={on ? -92 : -120} hold={on ? undefined : 'phone'} />
      {on && <Person x={760} y={1880} s={0.92} mood="happy" look={{skin: '#C98B5E', shirt: '#fff', vest: '#264653', pants: '#222', hair: OL, glasses: true}} armL={92} armR={-140 + Math.sin(f / 5) * 12} />}
    </svg>;
  }
  if (kind === 'lab') {
    const on = opt?.dir === 'in'; const cols = ['#D7263D', '#F4A261', '#D7263D', '#E9C46A', '#D7263D', '#F4A261'];
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill={on ? '#D6F1F5' : '#2C3A64'} />
      {Array.from({length: 8}, (_, r) => <path key={r} d={`M0,${430 + r * 125} H1080`} stroke={on ? '#B5DDE4' : '#36467A'} strokeWidth={5} />)}{Array.from({length: 9}, (_, c) => <path key={c} d={`M${c * 135},300 V1400`} stroke={on ? '#B5DDE4' : '#36467A'} strokeWidth={5} />)}
      <rect x={60} y={500} width={280} height={250} rx={12} fill={on ? '#8FDBFA' : '#121A3E'} stroke={OL} strokeWidth={SW} /><path d="M200,500 V750 M60,625 H340" stroke={OL} strokeWidth={8} /><circle cx={275} cy={560} r={32} fill={on ? '#FFD93D' : '#FFF6D5'} stroke={OL} strokeWidth={5} />
      <g transform="translate(885,600)"><circle r={92} fill="#fff" stroke={OL} strokeWidth={SW} /><text y={18} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={50} fill={OL}>{opt?.time || '10:17'}</text></g>
      <rect x={90} y={870} width={900} height={64} rx={12} fill="#A46A3C" stroke={OL} strokeWidth={SW} /><rect x={90} y={1130} width={900} height={70} rx={12} fill="#A46A3C" stroke={OL} strokeWidth={SW} /><rect x={104} y={925} width={26} height={215} fill="#7A4A2A" stroke={OL} strokeWidth={5} /><rect x={950} y={925} width={26} height={215} fill="#7A4A2A" stroke={OL} strokeWidth={5} />
      {cols.map((c, i) => { const x = 200 + i * 136; const h = on ? 170 * pop(4 + i * 3, 13) : 0; return <g key={i} transform={`translate(${x},0)`}>
        <path d="M-32,800 V1080 Q-32,1120 0,1120 Q32,1120 32,1080 V800 Z" fill={on ? '#F3FCFF' : '#8FA0CC'} fillOpacity={0.75} stroke={OL} strokeWidth={7} />
        {on && <path d={`M-28,${1112 - h} V1080 Q-28,1116 0,1116 Q28,1116 28,1080 V${1112 - h} Z`} fill={c} />}<rect x={-42} y={778} width={84} height={34} rx={8} fill={on ? '#12B76A' : '#B00020'} stroke={OL} strokeWidth={6} />
        {!on && <g transform={`translate(0,985) rotate(${Math.sin(f / 13 + i) * 3})`}><rect x={-60} y={-24} width={120} height={50} rx={8} fill="#B00020" stroke={OL} strokeWidth={5} /><text y={13} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={30} fill="#fff">KHAALI</text></g>}</g>; })}
      <rect y={1400} width={1080} height={520} fill={on ? '#BFD5DB' : '#4C5680'} stroke={OL} strokeWidth={SW} />
      {on && <Person x={770} y={1880} s={0.88} mood="happy" look={{skin: '#C98B5E', saree: '#2A9D8F', hair: OL}} armL={-120 + Math.sin(f / 5) * 12} armR={24} />}
      <Person x={on ? 340 : 540} y={1885} s={0.92} mood={on ? 'happy' : 'worry'} talk look={H} armL={on ? 20 : -140 + Math.sin(f / 7) * 8} armR={on ? -110 : -120} hold="phone" />
    </svg>;
  }
  if (kind === 'garage') {
    const on = opt?.dir === 'in'; const car = (x: number, y: number, c: string, i: number) => { const p = pop(4 + i * 5, 12); return <g key={i} transform={`translate(${x},${y - (1 - p) * 60 + Math.sin(f / 3 + i) * 1.5}) scale(${0.96 * p})`}>
      <path d="M-105,-52 Q-88,-140 -52,-144 H52 Q88,-140 105,-52 Z" fill={c} stroke={OL} strokeWidth={7} /><path d="M-78,-58 Q-66,-122 -44,-124 H44 Q66,-122 78,-58 Z" fill="#CDEFFB" stroke={OL} strokeWidth={5} /><rect x={-128} y={-56} width={256} height={100} rx={26} fill={c} stroke={OL} strokeWidth={7} />
      <circle cx={-88} cy={-14} r={22} fill="#FFF59D" stroke={OL} strokeWidth={5} /><circle cx={88} cy={-14} r={22} fill="#FFF59D" stroke={OL} strokeWidth={5} /><rect x={-48} y={-20} width={96} height={34} rx={8} fill="#2B2D42" stroke={OL} strokeWidth={5} /><rect x={-112} y={40} width={46} height={42} rx={8} fill="#22252E" stroke={OL} strokeWidth={5} /><rect x={66} y={40} width={46} height={42} rx={8} fill="#22252E" stroke={OL} strokeWidth={5} /></g>; };
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={1920} fill={on ? '#BFE6FA' : '#1E274F'} />
      {!on && Array.from({length: 18}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={300 + ((i * 41) % 170)} r={3 + (i % 3)} fill="#fff" opacity={0.4 + 0.5 * Math.abs(Math.sin(f / 15 + i))} />)}<circle cx={960} cy={390} r={52} fill={on ? '#FFD93D' : '#FFF6D5'} stroke={OL} strokeWidth={5} />
      <rect x={20} y={500} width={1040} height={650} fill={on ? '#F4DDB8' : '#5A5F82'} stroke={OL} strokeWidth={SW} /><rect x={-10} y={468} width={1100} height={112} rx={10} fill="#D7263D" stroke={OL} strokeWidth={SW} /><text x={540} y={548} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={60} fill="#fff">{opt?.sign || 'CAR SERVICE'}</text>
      {[195, 540, 885].map((x, i) => <g key={i}><rect x={x - 155} y={625} width={310} height={525} fill={on ? '#8A93A8' : '#1B2145'} stroke={OL} strokeWidth={SW} /><rect x={x - 155} y={625} width={310} height={54} fill="#9AA5B1" stroke={OL} strokeWidth={5} /><path d={`M${x - 155},643 h310 M${x - 155},661 h310`} stroke={OL} strokeWidth={3} />
        <text x={x} y={745} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={54} fill={on ? '#fff' : '#7F8AC0'}>{i + 1}</text>
        {on ? car(x, 1062, ['#E63946', '#2A9D8F', '#F4A261'][i], i) : <g transform={`translate(${x},925) rotate(${Math.sin(f / 14 + i) * 3})`}><path d="M-70,-62 L-50,-36 M70,-62 L50,-36" stroke={OL} strokeWidth={5} /><rect x={-112} y={-38} width={224} height={84} rx={12} fill="#B00020" stroke={OL} strokeWidth={6} /><text y={22} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={50} fill="#fff">KHAALI</text></g>}</g>)}
      <rect y={1145} width={1080} height={775} fill={on ? '#A9B4C2' : '#3C4266'} stroke={OL} strokeWidth={SW} />{[0, 1, 2].map((i) => <path key={i} d={`M${195 + i * 345 - 155},1150 L${i * 480 - 120},1920`} stroke={on ? '#fff' : '#525A86'} strokeWidth={9} strokeDasharray="60 40" />)}
      <g transform="translate(120,1700)">{[0, 1, 2].map((i) => <g key={i} transform={`translate(0,${-i * 52})`}><ellipse rx={92} ry={36} fill="#22252E" stroke={OL} strokeWidth={6} /><ellipse rx={40} ry={14} fill="#5C6784" stroke={OL} strokeWidth={4} /></g>)}</g>
      {on && <Person x={770} y={1660} s={0.86} mood="happy" look={LOOKS.young} armL={-125 + Math.sin(f / 5) * 12} armR={24} />}
      <Person x={on ? 360 : 560} y={1665} s={0.92} mood={on ? 'happy' : 'worry'} talk look={H} armL={on ? 20 : -140 + Math.sin(f / 7) * 8} armR={on ? -110 : -120} hold="phone" />
    </svg>;
  }
  if (kind === 'split') {
    return <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={540} height={1920} fill="#FFCDD2" /><rect x={540} width={540} height={1920} fill="#C8E6C9" />
      <text x={270} y={560} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={70} fill="#B00020">{opt?.left || 'पहले'}</text>
      <text x={810} y={560} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={70} fill="#0FA958">{opt?.right || 'अब'}</text>
      <Files x={110} y={1500} n={12} /><Files x={300} y={1500} n={8} seed={2} />
      <Person x={270} y={1800} s={0.8} mood="worry" look={H} armR={-150 + Math.sin(f / 3) * 15} armL={-30} hold="paper" />
      <Person x={810} y={1800} s={0.8} mood="happy" talk look={H} armR={-120} armL={20} hold="phone" />
      <rect x={530} y={0} width={20} height={1920} fill={OL} transform={`translate(${Math.sin(f / 20) * 4},0)`} />
      <g transform={`translate(540,${960 + Math.sin(f / 10) * 10})`}><circle r={70} fill="#FFD600" stroke={OL} strokeWidth={SW} /><text y={22} textAnchor="middle" fontFamily="Poppins" fontWeight={900} fontSize={60} fill={OL}>VS</text></g>
    </svg>;
  }
  return null;
};
