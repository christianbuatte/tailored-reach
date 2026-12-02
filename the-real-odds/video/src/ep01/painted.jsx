import React from 'react';
import {Img, staticFile, useCurrentFrame, interpolate, spring, useVideoConfig, AbsoluteFill, Easing} from 'remotion';
import {W, H, FPS, C} from './lib';
import {TIERS, CRIME_TIER} from './art';

// full-bleed painting with a slow camera move (direction alternates per beat)
export const Painting = ({img, dur, i, dim = 0}) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [0, dur * FPS], [0, 1], {extrapolateRight: 'clamp'});
  const dir = i % 2 ? 1 : -1;
  const z = 1.06 + p * 0.08, x = dir * (p - 0.5) * 50, y = (i % 3 - 1) * p * 12;
  return (<AbsoluteFill>
    <Img src={staticFile(`art/${img}.png`)} style={{width: W, height: H, objectFit: 'cover', transform: `translate(${x}px, ${y}px) scale(${z})`}} />
    {dim > 0 && <AbsoluteFill style={{background: `rgba(10,8,12,${dim})`}} />}
  </AbsoluteFill>);
};

const stroke = (w) => ({WebkitTextStroke: `${w}px #111`, paintOrder: 'stroke fill', textShadow: '0 8px 0 rgba(0,0,0,0.35)'});

export const Callout = ({text, sub, color = '#ffffff', at = 0.15, y = 70}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f - at * fps, fps, config: {damping: 9, mass: 0.6}});
  const size = text.length > 20 ? 96 : text.length > 13 ? 118 : 150;
  const s2 = spring({frame: f - (at + 0.35) * fps, fps, config: {damping: 12}});
  return (<>
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: 420, background: 'linear-gradient(rgba(0,0,0,0.55), rgba(0,0,0,0))', opacity: Math.min(1, s * 1.5)}} />
    <div style={{position: 'absolute', top: y, width: W, textAlign: 'center', fontFamily: 'Archivo', fontSize: size, color, letterSpacing: 1,
      transform: `scale(${0.6 + 0.4 * s}) rotate(${-2 + (1 - s) * 6}deg)`, opacity: Math.min(1, s * 1.5), ...stroke(size / 9)}}>{text}</div>
    {sub && <div style={{position: 'absolute', top: y + size * 1.15, width: W, textAlign: 'center', fontFamily: 'Archivo', fontSize: 48, color: '#fff', opacity: s2, transform: `translateY(${(1 - s2) * 20}px)`, ...stroke(7)}}>{sub}</div>}
  </>);
};

export const BigCounter = ({to, prefix = '$', sub, at = 0.2, dur = 1.6, color = '#ffd23f'}) => {
  const f = useCurrentFrame(), t = f / FPS;
  const v = interpolate(t, [at, at + dur], [0, to], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const txt = to >= 1e9 ? (v / 1e9).toFixed(1) + ' BILLION' : to >= 1e6 ? (to < 1e7 ? (v / 1e6).toFixed(1) : Math.round(v / 1e6)) + ' MILLION' : Math.round(v).toLocaleString();
  return (<>
    <div style={{position: 'absolute', top: 330, width: W, textAlign: 'center', fontFamily: 'Archivo', fontSize: 170, color, ...stroke(18)}}>{prefix}{txt}</div>
    {sub && <div style={{position: 'absolute', top: 560, width: W, textAlign: 'center', fontFamily: 'Archivo', fontSize: 50, color: '#fff', ...stroke(7)}}>{sub}</div>}
  </>);
};

// the code-drawn charts sit on a pinned sheet of paper over the painting
export const PaperPanel = ({children}) => (
  <AbsoluteFill>
    <div style={{position: 'absolute', left: 110, top: 70, width: W - 220, height: H - 140, background: '#f8f2e4', borderRadius: 14, boxShadow: '0 25px 60px rgba(0,0,0,0.45)', transform: 'rotate(-0.6deg)'}} />
    {[[150, 95], [W - 150, 95]].map(([x, y], k) => <div key={k} style={{position: 'absolute', left: x - 14, top: y - 14, width: 28, height: 28, borderRadius: 14, background: '#c8372d', boxShadow: '0 3px 4px rgba(0,0,0,0.4)'}} />)}
    <AbsoluteFill style={{transform: 'scale(0.84)', transformOrigin: '50% 50%'}}>{children}</AbsoluteFill>
  </AbsoluteFill>
);

// tier board: crimes drop into four colored tiers as the countdown goes
export const TierBoard = ({filled = [], current}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const rows = TIERS.map((t, k) => ({...t, items: filled.filter((c) => CRIME_TIER[c.n] === k)}));
  const badge = spring({frame: f - 2, fps, config: {damping: 10}});
  return (<AbsoluteFill>
    <div style={{position: 'absolute', left: 300, top: 210, width: W - 520, height: 740, background: 'rgba(250,246,236,0.96)', borderRadius: 16, boxShadow: '0 25px 60px rgba(0,0,0,0.5)'}} />
    <div style={{position: 'absolute', left: 330, top: 228, fontFamily: 'Archivo', fontSize: 40, color: '#222'}}>HOW OFTEN POLICE SOLVE IT</div>
    {rows.map((r, k) => (
      <div key={k} style={{position: 'absolute', left: 330, top: 300 + k * 160, width: W - 640, height: 135, display: 'flex', alignItems: 'center', gap: 18}}>
        <div style={{width: 330, minWidth: 330, flexShrink: 0, height: 120, background: r.color, borderRadius: 12, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: 'Archivo', fontSize: 36, color: '#fff', textAlign: 'center', ...stroke(5)}}>{r.label}</div>
        {r.items.map((c) => {
          const isCur = c.n === current;
          const s = isCur ? spring({frame: f - 8, fps, config: {damping: 9}}) : 1;
          return (<div key={c.n} style={{padding: '14px 22px', background: '#fff', border: `5px solid ${isCur ? r.color : '#333'}`, borderRadius: 12, fontFamily: 'Archivo', fontSize: 30, color: '#222',
            transform: `scale(${s}) translateY(${(1 - s) * -200}px)`, boxShadow: isCur ? `0 0 0 6px ${r.color}55` : 'none', whiteSpace: 'nowrap'}}>{c.name} <span style={{color: r.color}}>{c.v}</span></div>);
        })}
      </div>
    ))}
    {current && <div style={{position: 'absolute', left: 60, top: 30, fontFamily: 'Archivo', fontSize: 150, color: '#ffd23f', transform: `scale(${badge}) rotate(-6deg)`, ...stroke(16)}}>#{current}</div>}
  </AbsoluteFill>);
};
