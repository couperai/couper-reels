import React from 'react';
import {Img, staticFile, spring, useCurrentFrame, useVideoConfig} from 'remotion';

// Full-body Ankit avatar: the character sheet is waist-up, so jeans + sneakers are drawn in code below the hoodie.
// Movement stays subtle (user rule 21 Dec): tiny talk bob synced to voice amplitude, slide-in on entry only.
const AR: Record<string, number> = {celebrate: 1599 / 1040, happy: 1642 / 1040, phone: 1523 / 1040, point: 1641 / 1040, shock: 1641 / 1040, think: 1507 / 1040};

const Legs: React.FC<{w: number}> = ({w}) => {
  const h = w * 0.66;
  const shapes = (stroke: string, sw: number, fill: boolean) => <>
    {/* hoodie hem */}
    <rect x={21} y={0} width={66} height={9} rx={2} fill={fill ? '#FF7200' : 'none'} stroke={stroke} strokeWidth={sw} />
    {/* jeans */}
    <path d="M25 8 L53 8 L51 54 L30 54 Z" fill={fill ? '#2F4F8F' : 'none'} stroke={stroke} strokeWidth={sw} strokeLinejoin="round" />
    <path d="M55 8 L83 8 L78 54 L57 54 Z" fill={fill ? '#2F4F8F' : 'none'} stroke={stroke} strokeWidth={sw} strokeLinejoin="round" />
    {/* sneakers */}
    <path d="M27 53 L52 53 L53 60 Q53 63 49 63 L22 63 Q19 63 20 60 Q22 55 27 53 Z" fill={fill ? '#fff' : 'none'} stroke={stroke} strokeWidth={sw} strokeLinejoin="round" />
    <path d="M56 53 L80 53 Q86 55 88 60 Q89 63 86 63 L59 63 Q55 63 55 60 Z" fill={fill ? '#fff' : 'none'} stroke={stroke} strokeWidth={sw} strokeLinejoin="round" />
  </>;
  return <svg width={w} height={h} viewBox="0 0 108 66" style={{display: 'block', overflow: 'visible'}}>
    {shapes('#fff', 5, false)}
    {shapes('#111', 1.4, true)}
    {/* details: seams, hem rib, soles, laces */}
    <line x1={39} y1={12} x2={40} y2={52} stroke="#1E3766" strokeWidth={0.8} />
    <line x1={69} y1={12} x2={68} y2={52} stroke="#1E3766" strokeWidth={0.8} />
    <line x1={22} y1={4.5} x2={86} y2={4.5} stroke="#C85A00" strokeWidth={0.7} />
    <rect x={21} y={61} width={32} height={2.2} fill="#FF7200" />
    <rect x={56} y={61} width={32} height={2.2} fill="#FF7200" />
    <path d="M38 56 l6 0 M37 58 l7 0 M64 56 l6 0 M64 58 l7 0" stroke="#111" strokeWidth={0.7} />
  </svg>;
};

export const Host: React.FC<{pose?: string; side?: 'l' | 'r'; amp?: number[]; w?: number; bottom?: number; bubble?: string; acc?: string}> = ({pose = 'happy', side = 'r', amp, w = 380, bottom = 26, bubble, acc = '#FFD600'}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const a = amp ? (amp[Math.min(amp.length - 1, f)] || 0) : 0;
  const ent = spring({frame: f, fps, config: {damping: 13, stiffness: 150}});
  const imgH = w * (AR[pose] || 1.58);
  const legW = w * 1.0; const legH = legW * 0.66;
  const total = imgH + legH - w * 0.04;
  const pos = side === 'r' ? {right: 10} : {left: 10};
  return <>
    <div style={{position: 'absolute', ...pos, bottom, width: w, height: total,
      transform: `translateX(${(1 - ent) * (side === 'r' ? 60 : -60)}px) translateY(${-a * 2}px)`, transformOrigin: 'bottom center',
      filter: 'drop-shadow(0 18px 22px rgba(0,0,0,0.45))'}}>
      <div style={{position: 'absolute', left: 0, top: imgH - w * 0.04, width: legW}}><Legs w={legW} /></div>
      <Img src={staticFile(`ankit/${pose}.png`)} style={{position: 'absolute', left: 0, top: 0, width: w, height: imgH}} />
    </div>
    {/* ground shadow */}
    <div style={{position: 'absolute', ...(side === 'r' ? {right: 10 + w * 0.12} : {left: 10 + w * 0.12}), bottom: bottom - 14, width: w * 0.76, height: 28, borderRadius: '50%', background: 'rgba(0,0,0,0.35)', filter: 'blur(6px)'}} />
    {bubble && <div style={{position: 'absolute', ...(side === 'r' ? {right: w - 30} : {left: w - 30}), bottom: bottom + total - 120,
      transform: `scale(${spring({frame: f - 8, fps, config: {damping: 9}})}) rotate(${side === 'r' ? -4 : 4}deg)`, transformOrigin: side === 'r' ? 'bottom right' : 'bottom left',
      background: '#fff', color: '#111', border: '6px solid #000', borderRadius: 26, padding: '12px 24px', fontFamily: "'Poppins', sans-serif", fontWeight: 900, fontSize: 40, whiteSpace: 'nowrap', boxShadow: `0 8px 0 ${acc}`}}>
      {bubble}
      <span style={{display: 'inline-flex', gap: 4, marginLeft: 10, verticalAlign: 'middle'}}>{[0, 1, 2].map(k => <span key={k} style={{display: 'inline-block', width: 6, height: 6 + (amp ? (amp[Math.min(amp.length - 1, Math.max(0, f - k * 2))] || 0) : 0) * 22, borderRadius: 3, background: acc}} />)}</span>
    </div>}
  </>;
};
