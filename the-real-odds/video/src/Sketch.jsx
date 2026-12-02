import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, staticFile, delayRender, continueRender, Easing} from 'remotion';
import rough from 'roughjs/bin/rough';

const W = 1920, H = 1080, S = 30;
const INK = '#2b2622', PAPER = '#f3ead8', RED = '#c8372d', GRAY = '#b9ae9c';
const gen = rough.generator();

// load handwritten fonts once
const fontHandle = delayRender('fonts');
Promise.all([
  new FontFace('Caveat', `url(${staticFile('caveat.woff2')})`).load(),
  new FontFace('PatrickHand', `url(${staticFile('patrick.woff2')})`).load(),
]).then((fs) => { fs.forEach((f) => document.fonts.add(f)); continueRender(fontHandle); });

// "line boil": redraw with a new random seed every 4 frames, like hand-drawn animation
const useSeed = (salt = 0) => Math.floor(useCurrentFrame() / 4) + 1 + salt * 97;

const R = ({d, stroke, sw = 3, fill, fillStyle = 'hachure', opacity = 1}) => (
  <g opacity={opacity}>
    {gen.toPaths(d).map((p, i) => (
      <path key={i} d={p.d} stroke={p.stroke === 'none' ? 'none' : (stroke || p.stroke)} strokeWidth={p.strokeWidth || sw} fill={p.fill && p.fill !== 'none' ? (fill || p.fill) : 'none'} strokeLinecap="round" />
    ))}
  </g>
);

const opt = (seed, extra = {}) => ({seed, roughness: 1.6, bowing: 1.2, stroke: INK, strokeWidth: 3, ...extra});

const Stick = ({x, y, t, seed, scale = 1, color = INK}) => {
  const s = scale, sw = Math.sin(t * 9) * 0.5;
  const hipY = y - 120 * s, neckY = y - 230 * s;
  const leg = (a) => [x, hipY, x + Math.sin(a) * 60 * s, y];
  const arm = (a) => [x, neckY + 20 * s, x + Math.sin(a) * 55 * s, neckY + 95 * s];
  const L = (c, k) => gen.line(c[0], c[1], c[2], c[3], opt(seed + k, {stroke: color, strokeWidth: 4}));
  return (
    <g>
      <R d={gen.circle(x, neckY - 38 * s, 76 * s, opt(seed, {stroke: color, strokeWidth: 4}))} />
      <R d={L([x, neckY, x, hipY], 1)} sw={4} />
      <R d={L(leg(sw), 2)} sw={4} /><R d={L(leg(-sw), 3)} sw={4} />
      <R d={L(arm(-sw), 4)} sw={4} /><R d={L(arm(sw), 5)} sw={4} />
      {/* beanie */}
      <R d={gen.arc(x, neckY - 52 * s, 80 * s, 60 * s, Math.PI, Math.PI * 2, true, opt(seed + 6, {fill: INK, fillStyle: 'solid'}))} />
    </g>
  );
};

const Hand = ({children, size = 96, color = INK, x = W / 2, y, from, to = 999, align = 'center', font = 'Caveat'}) => {
  const f = useCurrentFrame();
  // "write-on" reveal: clip from left to right
  const p = interpolate(f, [from * S, from * S + 18], [0, 100], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const o = interpolate(f, [to * S - 8, to * S], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  if (f < from * S) return null;
  return (
    <div style={{position: 'absolute', left: align === 'center' ? x - 900 : x, top: y, width: 1800, textAlign: align,
      fontFamily: font, fontSize: size, color, opacity: o, clipPath: `inset(0 ${100 - p}% 0 0)`, lineHeight: 1}}>{children}</div>
  );
};

// dots: 10x10 hand-drawn circles, crossed out stage by stage
const rank = (() => { const a = [...Array(100).keys()]; let s = 11; for (let i = 99; i > 0; i--) { s = (s * 9301 + 49297) % 233280; const j = Math.floor((s / 233280) * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } const r = []; a.forEach((d, k) => (r[d] = k)); return r; })();
const STAGES = [{t: 8.0, n: 43, label: 'reported'}, {t: 10.6, n: 6, label: 'solved'}, {t: 13.2, n: 2, label: 'prison'}];

export const Sketch = () => {
  const f = useCurrentFrame(), t = f / S;
  const seed = useSeed();

  // camera drift
  const camX = Math.sin(t * 0.6) * 6, camY = Math.cos(t * 0.5) * 4;

  // scene 1: Ray walks to the house (0–4.6s)
  const s1 = t < 4.6;
  const rayX = interpolate(t, [0.3, 3.2], [260, 980], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.quad)});
  const walking = t > 0.3 && t < 3.2;

  // scene 2: grid (4.6s+)
  let alive = 100, stage = -1; STAGES.forEach((s, i) => { if (t >= s.t) { alive = s.n; stage = i; } });
  const gx = 260, gy = 170, cs = 74;

  return (
    <AbsoluteFill style={{background: PAPER}}>
      {/* paper grain */}
      <svg width={W} height={H} style={{position: 'absolute', opacity: 0.35}}>
        <filter id="g"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={Math.floor(t * 8)} /><feColorMatrix values="0 0 0 0 0.35  0 0 0 0 0.3  0 0 0 0 0.25  0 0 0 0.25 0" /></filter>
        <rect width={W} height={H} filter="url(#g)" />
      </svg>

      <div style={{position: 'absolute', inset: 0, transform: `translate(${camX}px, ${camY}px)`}}>
        {s1 && (
          <>
            <svg width={W} height={H} style={{position: 'absolute'}}>
              {/* ground */}
              <R d={gen.line(80, 860, 1840, 860, opt(seed))} />
              {/* house */}
              <R d={gen.rectangle(1180, 480, 520, 380, opt(seed + 1))} />
              <R d={gen.polygon([[1150, 490], [1440, 250], [1730, 490]], opt(seed + 2, {fill: GRAY, fillStyle: 'hachure', hachureGap: 14}))} />
              <R d={gen.rectangle(1290, 650, 120, 210, opt(seed + 3, {fill: INK, fillStyle: 'cross-hatch', hachureGap: 12}))} />
              <R d={gen.rectangle(1500, 560, 130, 110, opt(seed + 4))} />
              {/* moon */}
              <R d={gen.circle(300, 210, 120, opt(seed + 5, {fill: '#e8d9a8', fillStyle: 'solid'}))} />
              <Stick x={rayX} y={860} t={walking ? t : 0} seed={seed + 10} scale={1.25} />
            </svg>
            <Hand from={1.0} to={4.4} y={90} x={W / 2 + 120} size={110}>Meet Ray.</Hand>
            <Hand from={2.4} to={4.4} y={215} x={W / 2 + 120} size={58} font="PatrickHand" color="#6b6158">(made up. the numbers aren't.)</Hand>
          </>
        )}

        {!s1 && (
          <>
            <svg width={W} height={H} style={{position: 'absolute'}}>
              {[...Array(100).keys()].map((d) => {
                const r = Math.floor(d / 10), c = d % 10;
                const appearAt = 4.8 + (r * 10 + c) * 0.018;
                if (t < appearAt) return null;
                const cx = gx + c * cs + cs / 2, cy = gy + r * cs + cs / 2;
                const dead = rank[d] >= alive;
                const isFinal = stage === 2 && !dead;
                return (
                  <g key={d}>
                    <R d={gen.circle(cx, cy, 46, opt(seed + d, {strokeWidth: 2.5, fill: dead ? 'none' : INK, fillStyle: 'hachure', hachureGap: 6}))} opacity={dead ? 0.22 : 1} />
                    {dead && <R d={gen.line(cx - 22, cy - 22, cx + 22, cy + 22, opt(seed + d + 300, {strokeWidth: 2.5, stroke: '#a89c8c'}))} opacity={0.6} />}
                    {isFinal && <R d={gen.circle(cx, cy, 78, opt(seed + d + 500, {stroke: RED, strokeWidth: 5}))} />}
                  </g>
                );
              })}
            </svg>
            <Hand from={5.0} y={300} x={1080} align="left" size={210} color={stage === 2 ? RED : INK}>{alive}</Hand>
            <Hand from={5.2} y={530} x={1090} align="left" size={84}>{stage < 0 ? 'break-ins' : STAGES[stage].label}</Hand>
            <Hand from={5.6} y={650} x={1092} align="left" size={44} font="PatrickHand" color="#6b6158">{stage < 0 ? 'out of 100' : 'source: FBI / BJS data'}</Hand>
          </>
        )}
      </div>
    </AbsoluteFill>
  );
};
