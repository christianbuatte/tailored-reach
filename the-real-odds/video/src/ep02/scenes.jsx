import React from 'react';
import {useCurrentFrame, interpolate} from 'remotion';
import {W, H, FPS, C, gen, opt, R, useSeed, Hand, Paper, Cam, useIn, usePop} from '../ep01/lib';
import {Stick, House, Bank, Car, Badge, Laptop, Phone, Fire, Bike, Box, Desk} from '../ep01/props';
import {DotGrid, Bars, LineChart, RankList, Counter, Doc} from '../ep01/charts';
const ART = {};
import {Painting, Callout, BigCounter, PaperPanel, TierBoard} from '../ep01/painted';

const Svg = ({children}) => <svg width={W} height={H} style={{position: 'absolute'}}>{children}</svg>;
const Police = () => {
  const f = useCurrentFrame(); const a = (Math.sin(f / 4) + 1) / 2;
  return (<>
    <div style={{position: 'absolute', inset: 0, background: `radial-gradient(circle at 15% 20%, rgba(220,40,40,${0.35 * a}) 0%, transparent 45%)`}} />
    <div style={{position: 'absolute', inset: 0, background: `radial-gradient(circle at 85% 20%, rgba(40,90,220,${0.35 * (1 - a)}) 0%, transparent 45%)`}} />
  </>);
};

const RULE = 'witness or relationship = solved';
const Rule = ({crossed}) => {
  const seed = useSeed(); const p = useIn(0.9, 0.5);
  return (<>
    <Hand at={0.1} y={260} size={120}>The rule:</Hand>
    <Hand at={0.4} y={430} size={110} color={C.ink}>witness <span style={{color: C.mute}}>or</span> relationship</Hand>
    <Hand at={0.8} y={600} size={110} color={C.green}>= solved</Hand>
    {crossed && <Svg>
      <g opacity={p}><R d={gen.line(330, 430, 820, 560, opt(seed, {stroke: C.red, strokeWidth: 9}))} />
      <R d={gen.line(1000, 430, 1620, 560, opt(seed + 1, {stroke: C.red, strokeWidth: 9}))} /></g>
    </Svg>}
    {crossed && <Hand at={1.3} y={800} size={84} color={C.red}>AI can fake both</Hand>}
  </>);
};

export const Scene = ({v, dur, i}) => {
  const a = v.a || ART[i] || {};
  const t0 = v.type;
  // 1) narrative beats: full painting + bold callout
  if (a.img) return (<><Painting img={a.img} dur={dur} i={i} /><Callout text={a.call} sub={a.sub} color={a.color} /></>);
  // 2) ranking beats: tier board over the briefing room
  if (t0 === 'rank' || t0 === 'rankEmpty') return (<><Painting img="bg_briefing" dur={dur} i={i} /><TierBoard filled={v.filled || []} current={v.current} /></>);
  // 3) money counters: big outlined number over a dimmed painting
  if (t0 === 'counter' && a.bg) return (<><Painting img={a.bg} dur={dur} i={i} dim={0.45} /><BigCounter to={v.to} prefix={v.prefix ?? '$'} sub={v.sub} /></>);
  // 4) documents float over their painting
  if (t0 === 'doc' && a.bg) return (<><Painting img={a.bg} dur={dur} i={i} dim={0.25} /><Doc title={v.title} line={v.line} source={v.source} /></>);
  // 5) charts/rule/endcard: pinned paper over the painting
  if (a.bg) return (<><Painting img={a.bg} dur={dur} i={i} dim={0.15} /><PaperPanel><LegacyScene v={v} dur={dur} bare /></PaperPanel></>);
  return <LegacyScene v={v} dur={dur} />;
};

const LegacyScene = ({v, dur, bare}) => {
  const seed = useSeed();
  const t = v.type;
  const dark = t.startsWith('night');
  let body = null;
  switch (t) {
    case 'nightBig': body = (<><Police /><Hand at={0.15} y={300} size={260} color={C.nightInk}>{v.big}</Hand>{v.sub && <Hand at={0.6} y={600} size={90} color={C.red}>{v.sub}</Hand>}</>); break;
    case 'nightBadge': body = (<><Police /><Svg><Badge x={W / 2} y={430} s={1.3} seed={seed} dark /></Svg><Hand at={0.5} y={760} size={100} color={C.nightInk}>{v.line}</Hand></>); break;
    case 'paperBig': body = (<><Hand at={0.1} y={330} size={v.big.length > 12 ? 170 : 240} color={v.color || C.ink}>{v.big}</Hand>{v.sub && <Hand at={0.5} y={620} size={84} color={C.mute} font="PatrickHand">{v.sub}</Hand>}</>); break;
    case 'doc': body = <Doc title={v.title} line={v.line} source={v.source} />; break;
    case 'rankEmpty': body = <RankList filled={[]} />; break;
    case 'rank': body = <RankList filled={v.filled} current={v.current} />; break;
    case 'dots': body = <DotGrid from={v.from} to={v.to} red={v.red} label={v.label} sub={v.sub} />; break;
    case 'bars': body = <Bars items={v.items} />; break;
    case 'line': body = <LineChart pts={v.pts} labels={v.labels} dur={v.dur} note={v.note} />; break;
    case 'counter': body = <Counter to={v.to} prefix={v.prefix ?? '$'} sub={v.sub} />; break;
    case 'rule': body = <Rule crossed={v.crossed} />; break;
    case 'desk': body = (<><Svg><Desk x={600} y={720} seed={seed} files={v.files || 9} /><Stick x={420} y={920} s={1.1} seed={seed + 40} hat={false} /></Svg>{v.line && <Hand at={0.4} y={140} size={110}>{v.line}</Hand>}</>); break;
    case 'bank': body = (<><Svg><g transform="translate(960 560) scale(1.35) translate(-960 -560)"><Bank x={680} y={430} seed={seed} /></g></Svg>{v.line && <Hand at={0.4} y={110} size={96}>{v.line}</Hand>}{v.note && <Hand at={0.8} y={960} size={40} font="PatrickHand" color={C.mute}>{v.note}</Hand>}</>); break;
    case 'street': body = (<><Paper dark /><Svg><R d={gen.line(80, 860, 1840, 860, opt(seed, {stroke: C.nightInk}))} /><Stick x={760} y={860} s={1.2} seed={seed + 3} color={C.nightInk} hat={false} /><Stick x={1160} y={860} s={1.25} seed={seed + 9} color={C.nightInk} walk={1} /><R d={gen.line(1500, 860, 1500, 380, opt(seed + 20, {stroke: C.nightInk}))} /><R d={gen.circle(1500, 360, 60, opt(seed + 21, {stroke: '#e8c46a', fill: '#e8c46a', fillStyle: 'solid'}))} /></Svg>{v.line && <Hand at={0.5} y={140} size={100} color={C.nightInk}>{v.line}</Hand>}</>); break;
    case 'fire': body = (<><Svg><g transform="translate(960 560) scale(1.7) translate(-960 -560)"><Fire x={810} y={520} seed={seed} /></g></Svg>{v.line && <Hand at={0.5} y={140} size={100}>{v.line}</Hand>}</>); break;
    case 'theft': body = (<><Svg><Bike x={420} y={720} seed={seed} /><Box x={1250} y={700} seed={seed + 30} missing /><R d={gen.line(1100, 820, 1700, 820, opt(seed + 40))} /></Svg>{v.line && <Hand at={0.5} y={150} size={96}>{v.line}</Hand>}</>); break;
    case 'shrug': body = (<><Svg><House x={1100} y={520} seed={seed} /><Stick x={700} y={860} s={1.3} seed={seed + 50} hat={false} pose="shrug" /></Svg><Hand at={0.4} y={140} size={100}>“not worth it”</Hand></>); break;
    case 'house': body = (<><Svg><House x={660} y={440} s={1.45} seed={seed} /></Svg>{v.line && <Hand at={0.4} y={120} size={120} color={C.red}>{v.line}</Hand>}</>); break;
    case 'car': body = (<><Svg><Car x={620} y={560} s={1.7} seed={seed} />{!v.empty && <Stick x={420} y={840} s={1.3} seed={seed + 30} />}</Svg>{v.line && <Hand at={0.4} y={150} size={110}>{v.line}</Hand>}</>); break;
    case 'laptop': body = (<><Svg><g transform="translate(960 560) scale(1.6) translate(-960 -560)"><Laptop x={780} y={420} seed={seed} /></g>{v.globe && <R d={gen.curve([[960, 560], [1300, 260], [1750, 380]], opt(seed + 10, {stroke: C.red, strokeWidth: 4, strokeLineDash: [14, 12]}))} />}{v.globe && [0, 1, 2].map((i) => <Badge key={i} x={300 + i * 180} y={800} s={0.35} seed={seed + 20 + i} />)}</Svg>{v.line && <Hand at={0.4} y={130} size={110}>{v.line}</Hand>}</>); break;
    case 'phone': {
      const f = useCurrentFrame(); const g = v.glitch && f % 9 < 2;
      body = (<><Svg><Phone x={830} y={280} s={1.4} seed={seed} ring={v.ring !== false} /></Svg>{v.line && <Hand at={0.4} y={120} size={96} color={v.glitch ? C.red : C.ink}>{v.line}</Hand>}{g && <div style={{position: 'absolute', inset: 0, background: 'rgba(200,55,45,0.12)', transform: 'translateX(8px)'}} />}</>);
      break;
    }
    case 'idcard': {
      const p = useIn(0.2, 1.4);
      body = (<><Svg><g opacity={p}><R d={gen.rectangle(620, 330, 680, 420, opt(seed, {fill: '#eef2f6', fillStyle: 'solid'}))} /><R d={gen.circle(780, 520, 170, opt(seed + 1))} />{[0, 1, 2].map((i) => <R key={i} d={gen.line(920, 450 + i * 60, 1220, 450 + i * 60, opt(seed + 3 + i))} />)}</g></Svg><Hand at={0.3} y={130} size={100}>a person who doesn’t exist</Hand><Hand at={1.2} y={800} size={70} color={C.red}>“synthetic identity”</Hand></>);
      break;
    }
    case 'endcard': body = (<><Svg><House x={360} y={460} s={0.9} seed={seed} /><R d={gen.rectangle(1040, 300, 640, 380, opt(seed + 9, {stroke: C.red, strokeWidth: 5}))} /></Svg><Hand at={0.3} x={1360} y={400} size={90} width={600}>next:</Hand><Hand at={0.6} x={1360} y={500} size={80} width={600} color={C.red}>the burglary math</Hand></>); break;
    default: body = <Hand y={400}>{t}</Hand>;
  }
  if (bare) return body;
  return (<>
    {!dark && t !== 'street' && <Paper />}
    {dark && <Paper dark />}
    <Cam dur={dur}>{body}</Cam>
  </>);
};
