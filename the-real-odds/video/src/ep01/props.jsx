import React from 'react';
import {useCurrentFrame} from 'remotion';
import {gen, opt, R, C} from './lib';

const L = (x1, y1, x2, y2, s, o = {}) => <R d={gen.line(x1, y1, x2, y2, opt(s, o))} />;

export const Stick = ({x, y, s = 1, seed, walk = 0, color = C.ink, hat = true, pose = 'stand'}) => {
  const f = useCurrentFrame();
  const sw = walk ? Math.sin(f / 4) * 0.5 : 0;
  const hip = y - 120 * s, neck = y - 230 * s, o = {stroke: color, strokeWidth: 4};
  const armA = pose === 'shrug' ? -1.2 : pose === 'phone' ? -2.4 : -sw, armB = pose === 'shrug' ? 1.2 : sw;
  return (
    <g>
      <R d={gen.circle(x, neck - 38 * s, 76 * s, opt(seed, o))} />
      {L(x, neck, x, hip, seed + 1, o)}
      {L(x, hip, x + Math.sin(sw) * 60 * s, y, seed + 2, o)}{L(x, hip, x + Math.sin(-sw) * 60 * s, y, seed + 3, o)}
      {L(x, neck + 20 * s, x + Math.sin(armA) * 60 * s, neck + 20 * s + Math.cos(armA) * 75 * s, seed + 4, o)}
      {L(x, neck + 20 * s, x + Math.sin(armB) * 60 * s, neck + 20 * s + Math.cos(armB) * 75 * s, seed + 5, o)}
      {hat && <R d={gen.arc(x, neck - 52 * s, 80 * s, 60 * s, Math.PI, Math.PI * 2, true, opt(seed + 6, {fill: color, fillStyle: 'solid', stroke: color}))} />}
    </g>
  );
};

export const House = ({x, y, s = 1, seed, dark}) => {
  const ink = dark ? C.nightInk : C.ink, o = {stroke: ink};
  return (<g>
    <R d={gen.rectangle(x, y, 420 * s, 300 * s, opt(seed, o))} />
    <R d={gen.polygon([[x - 30 * s, y + 10 * s], [x + 210 * s, y - 190 * s], [x + 450 * s, y + 10 * s]], opt(seed + 1, {...o, fill: dark ? '#3a3d45' : C.gray, fillStyle: 'hachure', hachureGap: 14}))} />
    <R d={gen.rectangle(x + 80 * s, y + 130 * s, 100 * s, 170 * s, opt(seed + 2, {...o, fill: ink, fillStyle: 'cross-hatch', hachureGap: 12}))} />
    <R d={gen.rectangle(x + 250 * s, y + 70 * s, 110 * s, 90 * s, opt(seed + 3, {...o, fill: dark ? '#e8c46a' : 'none', fillStyle: 'solid'}))} />
  </g>);
};

export const Bank = ({x, y, s = 1, seed}) => (<g>
  <R d={gen.polygon([[x - 20, y], [x + 260 * s, y - 120 * s], [x + 540 * s, y]], opt(seed, {fill: C.gray, fillStyle: 'hachure'}))} />
  <R d={gen.rectangle(x, y, 520 * s, 300 * s, opt(seed + 1))} />
  {[0, 1, 2, 3, 4].map((i) => <R key={i} d={gen.rectangle(x + 40 * s + i * 95 * s, y + 40 * s, 30 * s, 230 * s, opt(seed + 2 + i))} />)}
  <text x={x + 260 * s} y={y - 20 * s} fontFamily="Caveat" fontSize={60 * s} textAnchor="middle" fill={C.ink}>BANK</text>
  {/* cameras */}
  {[[x + 20, y - 10], [x + 500 * s, y - 10]].map(([cx, cy], i) => (<g key={i}><R d={gen.rectangle(cx - 30, cy - 40, 60, 30, opt(seed + 9 + i, {fill: C.ink, fillStyle: 'solid'}))} /><R d={gen.circle(cx + (i ? -38 : 38), cy - 25, 18, opt(seed + 11 + i, {stroke: C.red}))} /></g>))}
</g>);

export const Car = ({x, y, s = 1, seed, color = C.ink}) => (<g>
  <R d={gen.polygon([[x, y], [x + 60 * s, y - 70 * s], [x + 260 * s, y - 75 * s], [x + 340 * s, y], [x + 420 * s, y + 10 * s], [x + 420 * s, y + 70 * s], [x - 20 * s, y + 70 * s], [x - 20 * s, y + 10 * s]], opt(seed, {stroke: color, fill: C.gray, fillStyle: 'hachure', hachureGap: 12}))} />
  <R d={gen.circle(x + 70 * s, y + 75 * s, 70 * s, opt(seed + 1, {fill: C.ink, fillStyle: 'solid'}))} />
  <R d={gen.circle(x + 330 * s, y + 75 * s, 70 * s, opt(seed + 2, {fill: C.ink, fillStyle: 'solid'}))} />
</g>);

export const Badge = ({x, y, s = 1, seed, dark}) => {
  const ink = dark ? C.nightInk : C.ink;
  const pts = [...Array(10).keys()].map((i) => { const a = (i / 10) * Math.PI * 2 - Math.PI / 2, r = i % 2 ? 90 * s : 170 * s; return [x + Math.cos(a) * r, y + Math.sin(a) * r]; });
  return (<g><R d={gen.polygon(pts, opt(seed, {stroke: ink, fill: '#c9a54a', fillStyle: 'hachure', hachureGap: 9}))} /><R d={gen.circle(x, y, 120 * s, opt(seed + 1, {stroke: ink}))} /></g>);
};

export const Laptop = ({x, y, s = 1, seed}) => (<g>
  <R d={gen.rectangle(x, y, 360 * s, 220 * s, opt(seed, {fill: '#dfe7ee', fillStyle: 'solid'}))} />
  <R d={gen.polygon([[x - 40 * s, y + 230 * s], [x + 400 * s, y + 230 * s], [x + 430 * s, y + 270 * s], [x - 70 * s, y + 270 * s]], opt(seed + 1, {fill: C.gray, fillStyle: 'hachure'}))} />
</g>);

export const Phone = ({x, y, s = 1, seed, ring}) => {
  const f = useCurrentFrame(); const shake = ring ? Math.sin(f * 1.7) * 6 : 0;
  return (<g transform={`translate(${shake},0)`}>
    <R d={gen.rectangle(x, y, 180 * s, 340 * s, opt(seed, {fill: '#2b2622', fillStyle: 'solid'}))} />
    <R d={gen.rectangle(x + 15 * s, y + 30 * s, 150 * s, 260 * s, opt(seed + 1, {fill: '#e9eef3', fillStyle: 'solid'}))} />
    {ring && [0, 1, 2].map((i) => <R key={i} d={gen.arc(x + 90 * s, y + 170 * s, (260 + i * 70) * s, (420 + i * 70) * s, -0.6, 0.6, false, opt(seed + 3 + i, {stroke: C.red}))} />)}
  </g>);
};

export const Fire = ({x, y, s = 1, seed}) => {
  const f = useCurrentFrame(); const k = Math.sin(f / 3) * 12;
  return (<g>
    <R d={gen.rectangle(x, y, 300 * s, 260 * s, opt(seed))} />
    {[0, 1, 2].map((i) => <R key={i} d={gen.polygon([[x + 40 + i * 90, y + 10], [x + 80 + i * 90, y - 120 - k * (i % 2 ? 1 : -1)], [x + 120 + i * 90, y + 10]], opt(seed + 2 + i, {stroke: C.red, fill: '#e8913a', fillStyle: 'solid'}))} />)}
  </g>);
};

export const Bike = ({x, y, s = 1, seed}) => (<g>
  <R d={gen.circle(x, y, 150 * s, opt(seed))} /><R d={gen.circle(x + 230 * s, y, 150 * s, opt(seed + 1))} />
  <R d={gen.linearPath([[x, y], [x + 90 * s, y - 100 * s], [x + 200 * s, y - 100 * s], [x + 230 * s, y], [x + 110 * s, y], [x + 90 * s, y - 100 * s]], opt(seed + 2))} />
</g>);

export const Box = ({x, y, s = 1, seed, missing}) => (<g opacity={missing ? 0.35 : 1}>
  <R d={gen.rectangle(x, y, 140 * s, 110 * s, opt(seed, {fill: '#c9a26a', fillStyle: 'hachure', strokeLineDash: missing ? [10, 10] : undefined}))} />
</g>);

export const Desk = ({x, y, s = 1, seed, files = 9}) => {
  const f = useCurrentFrame();
  return (<g>
    <R d={gen.line(x - 50, y, x + 700, y, opt(seed))} />
    <R d={gen.line(x, y, x, y + 200, opt(seed + 1))} /><R d={gen.line(x + 650, y, x + 650, y + 200, opt(seed + 2))} />
    {[...Array(files).keys()].map((i) => <R key={i} d={gen.rectangle(x + 380 + (i % 2) * 8, y - 30 - i * 32, 220, 28, opt(seed + 3 + i, {fill: i === 0 ? C.red : '#e0c98f', fillStyle: 'solid'}))} />)}
  </g>);
};
