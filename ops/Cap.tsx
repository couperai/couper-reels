import React from 'react';
import {useCurrentFrame, interpolate} from 'remotion';
// shared karaoke captions. "*word" = green, "~word" = dark red
export const Cap: React.FC<{text: string; frames: number; font: string; top?: number; size?: number; ink: string; on: string; mark?: string; stroke?: string; chunk?: number}> = ({text, frames, font, top = 1400, size = 86, ink, on, mark, stroke, chunk = 3}) => {
  const f = useCurrentFrame(); const raw = text.split(/\s+/).filter(Boolean);
  const tone = raw.map((w) => (w[0] === '*' ? '#0A8F4F' : w[0] === '~' ? '#8B0015' : null)); const words = raw.map((w) => w.replace(/^[*~]/, ''));
  const tot = words.reduce((a, w) => a + w.length + 2, 0); let acc = 0; const t = words.map((w) => { const x = (acc / tot) * frames * 0.95; acc += w.length + 2; return x; });
  let cur = 0; t.forEach((x, i) => { if (f >= x) cur = i; }); const st = Math.floor(cur / chunk) * chunk;
  return <div style={{position: 'absolute', left: 50, right: 50, top, textAlign: 'center', lineHeight: 1.25}}>
    {words.slice(st, st + chunk).map((w, j) => { const i = st + j; const is = i === cur; const g = interpolate(f - t[i], [0, 5], [0, 100], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
      return <span key={i} style={{display: 'inline-block', margin: '0 12px', padding: '0 12px', fontFamily: font, fontWeight: 800, fontSize: size, color: tone[i] ? (stroke ? (tone[i] === '#8B0015' ? '#FF6B6B' : '#6BFFB0') : tone[i]!) : is ? on : ink, opacity: i > cur ? 0.45 : 1,
        background: is && mark ? `linear-gradient(90deg, ${mark} ${g}%, transparent ${g}%) 0 62%/100% 58% no-repeat` : undefined, WebkitTextStroke: stroke ? `9px ${stroke}` : undefined, paintOrder: 'stroke fill', scale: is ? '1.06' : '1'}}>{w}</span>; })}
  </div>;
};
