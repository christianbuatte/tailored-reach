import React from 'react';
import {interpolate, useCurrentFrame, staticFile, delayRender, continueRender, Easing, spring, useVideoConfig} from 'remotion';
import rough from 'roughjs/bin/rough';

export const W = 1920, H = 1080, FPS = 30;
export const C = {ink: '#2b2622', paper: '#f3ead8', red: '#c8372d', gray: '#b9ae9c', mute: '#6b6158', night: '#15171c', nightInk: '#e9e2d3', blue: '#3a6ea5', gold: '#e8d9a8', green: '#4f7a4a'};
export const gen = rough.generator();

const fh = delayRender('fonts');
Promise.all([
  new FontFace('Caveat', `url(${staticFile('caveat.woff2')})`).load(),
  new FontFace('PatrickHand', `url(${staticFile('patrick.woff2')})`).load(),
  new FontFace('Archivo', `url(${staticFile('archivo.woff2')})`).load(),
]).then((fs) => { fs.forEach((f) => document.fonts.add(f)); continueRender(fh); });

export const useSeed = (salt = 0) => Math.floor(useCurrentFrame() / 4) + 1 + salt * 97;
export const opt = (seed, extra = {}) => ({seed, roughness: 1.5, bowing: 1.1, stroke: C.ink, strokeWidth: 3, ...extra});

export const R = ({d, stroke, sw, fill, opacity = 1}) => (
  <g opacity={opacity}>
    {gen.toPaths(d).map((p, i) => (
      <path key={i} d={p.d} stroke={p.stroke === 'none' ? 'none' : (stroke || p.stroke)} strokeWidth={sw || p.strokeWidth} fill={p.fill && p.fill !== 'none' ? (fill || p.fill) : 'none'} strokeLinecap="round" strokeLinejoin="round" />
    ))}
  </g>
);

// 0..1 progress of an in-animation starting at local time t0 (s)
export const useIn = (t0 = 0, dur = 0.5) => {
  const f = useCurrentFrame();
  return interpolate(f, [t0 * FPS, (t0 + dur) * FPS], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
};
export const usePop = (t0 = 0) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  return spring({frame: f - t0 * fps, fps, config: {damping: 12, mass: 0.6}});
};

// handwritten text that "writes on" left to right
export const Hand = ({children, size = 96, color = C.ink, x, y, at = 0, align = 'center', font = 'Caveat', width = 1700, weight}) => {
  const p = useIn(at, 0.55);
  const left = align === 'center' ? (x ?? W / 2) - width / 2 : x;
  return (
    <div style={{position: 'absolute', left, top: y, width, textAlign: align, fontFamily: font, fontSize: size, color, lineHeight: 1.05,
      clipPath: `inset(-20% ${100 - p * 100}% -20% 0)`, fontWeight: weight}}>{children}</div>
  );
};

export const Paper = ({dark = false}) => {
  const f = useCurrentFrame();
  return (
    <>
      <div style={{position: 'absolute', inset: 0, background: dark ? C.night : C.paper}} />
      <svg width={W} height={H} style={{position: 'absolute', opacity: dark ? 0.5 : 0.35}}>
        <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={Math.floor(f / 3)} />
          <feColorMatrix values={dark ? '0 0 0 0 0.8  0 0 0 0 0.8  0 0 0 0 0.8  0 0 0 0.12 0' : '0 0 0 0 0.35  0 0 0 0 0.3  0 0 0 0 0.25  0 0 0 0.25 0'} /></filter>
        <rect width={W} height={H} filter="url(#grain)" />
      </svg>
      {dark && <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 40%, rgba(0,0,0,0.6) 100%)'}} />}
    </>
  );
};

// slow camera push for every scene so nothing is ever static
export const Cam = ({children, zoom = 0.06, dur = 6}) => {
  const f = useCurrentFrame();
  const z = 1 + interpolate(f, [0, dur * FPS], [0, zoom], {extrapolateRight: 'clamp'});
  const dx = Math.sin(f / 40) * 5, dy = Math.cos(f / 47) * 4;
  return <div style={{position: 'absolute', inset: 0, transform: `translate(${dx}px,${dy}px) scale(${z})`, transformOrigin: '50% 50%'}}>{children}</div>;
};
