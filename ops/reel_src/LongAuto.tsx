import React from 'react';
import {AbsoluteFill, Audio, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {Scene, SceneBody, Paper} from './ReelAuto';

export type LongScene = Scene & {head?: string; points?: string[]};
export type LongProps = {audio?: string; accent?: string; title?: string; scenes: LongScene[]};
export const longFrames = (p: LongProps) => p.scenes.reduce((a, s) => a + s.dur, 0);
const INK = '#16120E', F = 'Poppins, sans-serif', A = 'Anton, Poppins, sans-serif';

const Cap: React.FC<{text: string; dur: number; accent: string}> = ({text, dur, accent}) => {
  const f = useCurrentFrame();
  const words = text.split(/\s+/).filter(Boolean);
  // show a sliding window of ~14 words
  const per = (dur * 0.94) / Math.max(1, words.length);
  const cur = Math.min(words.length - 1, Math.floor(f / per));
  const start = Math.max(0, Math.floor(cur / 14) * 14);
  const win = words.slice(start, start + 14);
  return (
    <div style={{position: 'absolute', left: 80, right: 80, bottom: 50, textAlign: 'center', fontFamily: F, fontWeight: 700, fontSize: 40}}>
      <span style={{background: 'rgba(22,18,14,0.9)', padding: '10px 20px', borderRadius: 16, lineHeight: 1.5}}>
        {win.map((w, i) => { const k = start + i; return <span key={k} style={{color: k === cur ? accent : k < cur ? '#fff' : 'rgba(255,255,255,0.45)'}}>{w} </span>; })}
      </span>
    </div>
  );
};

const Side: React.FC<{s: LongScene; accent: string; idx: number; total: number}> = ({s, accent, idx, total}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const pts = s.points || [];
  const step = Math.max(12, (s.dur - 30) / Math.max(1, pts.length));
  return (
    <div style={{position: 'absolute', left: 820, right: 90, top: 110, bottom: 200, fontFamily: F, color: INK, display: 'flex', flexDirection: 'column', justifyContent: 'center'}}>
      <div style={{display: 'flex', gap: 14, alignItems: 'center'}}>
        <div style={{background: accent, color: '#fff', fontWeight: 700, fontSize: 28, padding: '6px 18px', borderRadius: 30}}>{String(idx + 1).padStart(2, '0')} / {total}</div>
        <div style={{fontWeight: 700, fontSize: 28, opacity: 0.65}}>{s.chap}</div>
      </div>
      <div style={{fontFamily: A, fontSize: 84, lineHeight: 1.05, marginTop: 18, transform: `translateY(${(1 - spring({frame: f, fps, config: {damping: 14}})) * 40}px)`}}>{s.head}</div>
      <div style={{marginTop: 30, display: 'flex', flexDirection: 'column', gap: 18}}>
        {pts.map((p, i) => {
          const k = interpolate(f, [10 + i * step, 22 + i * step], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
          return <div key={i} style={{fontSize: 38, fontWeight: 600, opacity: k, transform: `translateX(${(1 - k) * 60}px)`, display: 'flex', gap: 14}}><span style={{color: accent}}>●</span>{p}</div>;
        })}
      </div>
    </div>
  );
};

export const LongAuto: React.FC<LongProps> = (p) => {
  const accent = p.accent || '#F26B1D';
  let from = 0;
  return (
    <AbsoluteFill>
      <Paper />
      <div style={{position: 'absolute', top: 30, left: 60, fontFamily: F, fontWeight: 700, fontSize: 26, color: INK, opacity: 0.7}}>Couper Ai · {p.title}</div>
      {p.scenes.map((s, i) => {
        const el = (
          <Sequence key={i} from={from} durationInFrames={s.dur}>
            <div style={{position: 'absolute', left: 60, top: 60, width: 1080, height: 1920, transform: 'scale(0.5)', transformOrigin: 'top left'}}>
              <div style={{position: 'relative', width: 1080, height: 1920}}><SceneBody s={{...s, cap: ''}} accent={accent} /></div>
            </div>
            <Side s={s} accent={accent} idx={i} total={p.scenes.length} />
            <Cap text={s.cap} dur={s.dur} accent={accent} />
          </Sequence>
        );
        from += s.dur; return el;
      })}
      {p.audio && <Audio src={staticFile(p.audio)} />}
    </AbsoluteFill>
  );
};
