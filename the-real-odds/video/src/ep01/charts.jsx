import React from 'react';
import {useCurrentFrame, interpolate, Easing} from 'remotion';
import {gen, opt, R, C, W, H, FPS, useSeed, useIn, Hand} from './lib';

const rank = (() => { const a = [...Array(100).keys()]; let s = 11; for (let i = 99; i > 0; i--) { s = (s * 9301 + 49297) % 233280; const j = Math.floor((s / 233280) * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } const r = []; a.forEach((d, k) => (r[d] = k)); return r; })();

// 100 dots; `from` -> `to` alive over the scene; red circles on survivors when red=true
export const DotGrid = ({from = 100, to = 100, red = false, x = 240, y = 150, cell = 76, label, sub, at = 0.4}) => {
  const f = useCurrentFrame(), t = f / FPS, seed = useSeed();
  const alive = Math.round(interpolate(t, [at, at + 1.6], [from, to], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.quad)}));
  return (<>
    <svg width={W} height={H} style={{position: 'absolute'}}>
      {[...Array(100).keys()].map((d) => {
        const r = Math.floor(d / 10), c = d % 10, cx = x + c * cell + cell / 2, cy = y + r * cell + cell / 2;
        const appear = from === 100 && to === 100 ? interpolate(t, [d * 0.012, d * 0.012 + 0.2], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 1;
        if (appear <= 0) return null;
        const dead = rank[d] >= alive;
        return (<g key={d} opacity={appear}>
          <R d={gen.circle(cx, cy, 46, opt(seed + d, {strokeWidth: 2.5, fill: dead ? 'none' : C.ink, fillStyle: 'hachure', hachureGap: 6}))} opacity={dead ? 0.22 : 1} />
          {dead && <R d={gen.line(cx - 22, cy - 22, cx + 22, cy + 22, opt(seed + d + 300, {strokeWidth: 2.5, stroke: '#a89c8c'}))} opacity={0.6} />}
          {red && !dead && t > at + 1.8 && <R d={gen.circle(cx, cy, 80, opt(seed + d + 500, {stroke: C.red, strokeWidth: 5}))} />}
        </g>);
      })}
    </svg>
    <Hand at={0.3} x={1120} y={290} align="left" size={220} color={red ? C.red : C.ink} width={700}>{label ?? alive}</Hand>
    {sub && <Hand at={0.6} x={1130} y={530} align="left" size={76} width={720}>{sub}</Hand>}
  </>);
};

export const Bars = ({items, at = 0.3}) => {
  const seed = useSeed();
  const max = Math.max(...items.map((i) => i.v));
  return (<>
    <svg width={W} height={H} style={{position: 'absolute'}}>
      {items.map((it, i) => {
        const p = useIn(at + i * 0.35, 0.8);
        const bw = 220, gap = 200, total = items.length * bw + (items.length - 1) * gap, x0 = (W - total) / 2 + i * (bw + gap);
        const h = (it.v / max) * 470 * p, base = 760;
        return <R key={i} d={gen.rectangle(x0, base - h, bw, Math.max(h, 2), opt(seed + i * 7, {fill: it.color || C.ink, fillStyle: 'hachure', hachureGap: 10}))} />;
      })}
      <R d={gen.line(300, 760, 1620, 760, opt(seed + 99))} />
    </svg>
    {items.map((it, i) => {
      const bw = 220, gap = 200, total = items.length * bw + (items.length - 1) * gap, x0 = (W - total) / 2 + i * (bw + gap);
      const h = (it.v / max) * 470;
      return (<React.Fragment key={i}>
        <Hand at={at + i * 0.35 + 0.6} x={x0 + bw / 2} y={760 - h - 110} size={92} width={400} color={it.color || C.ink}>{it.label}</Hand>
        <Hand at={at + i * 0.35 + 0.2} x={x0 + bw / 2} y={785} size={58} width={460} font="PatrickHand">{it.name}</Hand>
      </React.Fragment>);
    })}
  </>);
};

export const LineChart = ({pts, labels = [], at = 0.3, dur = 2.2, yMax = 100, note}) => {
  const f = useCurrentFrame(), t = f / FPS, seed = useSeed();
  const X0 = 260, X1 = 1660, Y0 = 860, Y1 = 200;
  const P = pts.map(([x, y]) => [X0 + x * (X1 - X0), Y0 - (y / yMax) * (Y0 - Y1)]);
  const prog = interpolate(t, [at, at + dur], [0, P.length - 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const n = Math.floor(prog), fr = prog - n;
  const vis = P.slice(0, n + 1);
  if (n < P.length - 1) vis.push([P[n][0] + (P[n + 1][0] - P[n][0]) * fr, P[n][1] + (P[n + 1][1] - P[n][1]) * fr]);
  return (<>
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <R d={gen.line(X0, Y0, X1, Y0, opt(seed))} /><R d={gen.line(X0, Y0, X0, Y1, opt(seed + 1))} />
      {vis.length > 1 && <R d={gen.linearPath(vis, opt(seed + 2, {stroke: C.red, strokeWidth: 6}))} />}
      <R d={gen.circle(P[0][0], P[0][1], 26, opt(seed + 3, {stroke: C.red, fill: C.red, fillStyle: 'solid'}))} />
    </svg>
    {labels.map((l, i) => t >= at + (P.length > 1 ? (l.i / (P.length - 1)) * dur : 0) && (
      <Hand key={i} at={at + (P.length > 1 ? (l.i / (P.length - 1)) * dur : 0)} x={P[l.i][0]} y={P[l.i][1] - 120} size={64} width={420}>{l.text}</Hand>
    ))}
    {note && <Hand at={at + dur + 0.2} x={W / 2} y={940} size={44} font="PatrickHand" color={C.mute}>{note}</Hand>}
  </>);
};

export const RankList = ({filled = [], current, at = 0}) => {
  const seed = useSeed();
  // filled: [{n, name, v}] in display order 10..1
  return (<>
    <svg width={W} height={H} style={{position: 'absolute'}}>
      {[...Array(10).keys()].map((i) => <R key={i} d={gen.line(560, 150 + i * 85, 1500, 150 + i * 85, opt(seed + i, {stroke: '#cdbfa8', strokeWidth: 2}))} />)}
    </svg>
    {[...Array(10).keys()].map((i) => {
      const n = 10 - i, it = filled.find((x) => x.n === n), isCur = current === n;
      return (<React.Fragment key={i}>
        <div style={{position: 'absolute', left: 470, top: 85 + i * 85, fontFamily: 'Caveat', fontSize: 60, color: isCur ? C.red : C.mute}}>#{n}</div>
        {it && <Hand at={isCur ? at + 0.2 : 0} x={580} y={88 + i * 85} align="left" size={60} width={700} color={isCur ? C.red : C.ink}>{it.name}</Hand>}
        {it && <Hand at={isCur ? at + 0.5 : 0} x={1250} y={88 + i * 85} align="left" size={60} width={300} color={isCur ? C.red : C.ink}>{it.v}</Hand>}
      </React.Fragment>);
    })}
  </>);
};

export const Counter = ({to, prefix = '$', suffix = '', at = 0.2, dur = 1.6, sub, color = C.red}) => {
  const f = useCurrentFrame(), t = f / FPS;
  const v = interpolate(t, [at, at + dur], [0, to], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const txt = to >= 1e9 ? (v / 1e9).toFixed(1) + ' billion' : to >= 1e6 ? (to < 1e7 ? (v / 1e6).toFixed(1) : Math.round(v / 1e6)) + ' million' : Math.round(v).toLocaleString();
  return (<>
    <div style={{position: 'absolute', top: 330, width: W, textAlign: 'center', fontFamily: 'Caveat', fontSize: 200, color}}>{prefix}{txt}{suffix}</div>
    {sub && <Hand at={at + 0.6} y={600} size={70}>{sub}</Hand>}
  </>);
};

// a "document" card quoting a real source, with a highlighter sweep
export const Doc = ({title, line, source, at = 0.2}) => {
  const p = useIn(at + 0.8, 0.7), pop = useIn(at, 0.5);
  return (
    <div style={{position: 'absolute', left: 360, top: 170, width: 1200, height: 700, background: '#fbf8f1', boxShadow: '0 20px 60px rgba(0,0,0,0.25)', transform: `translateY(${(1 - pop) * 60}px) rotate(-1.2deg)`, opacity: pop, padding: 70, boxSizing: 'border-box', fontFamily: 'Georgia, serif', color: '#222'}}>
      <div style={{fontSize: 30, letterSpacing: 2, color: '#555', textTransform: 'uppercase'}}>{title}</div>
      <div style={{height: 2, background: '#999', margin: '24px 0 40px'}} />
      {[0, 1].map((i) => <div key={i} style={{height: 16, background: '#ddd', margin: '18px 0', width: `${90 - i * 12}%`}} />)}
      <div style={{position: 'relative', fontSize: 50, lineHeight: 1.3, margin: '36px 0'}}>
        <span style={{background: `linear-gradient(90deg, rgba(255,214,77,0.75) ${p * 100}%, transparent ${p * 100}%)`, padding: '2px 4px'}}>{line}</span>
      </div>
      {[0, 1, 2].map((i) => <div key={i} style={{height: 16, background: '#ddd', margin: '18px 0', width: `${85 - i * 9}%`}} />)}
      <div style={{position: 'absolute', bottom: 40, right: 60, fontSize: 26, color: '#777', fontFamily: 'PatrickHand'}}>source: {source}</div>
    </div>
  );
};
