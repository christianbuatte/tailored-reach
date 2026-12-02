import React from 'react';
import {Sequence, AbsoluteFill, Audio, staticFile, useCurrentFrame, interpolate} from 'remotion';
import {FPS, W, C} from './lib';
import {Scene} from './scenes';
import {BEATS, withTiming} from './timeline';
import manifest from '../../public/audio/manifest.json';

export const TIMED = withTiming(BEATS, manifest);
const VOICED = Object.keys(manifest).length > 0;
export const TOTAL = Math.ceil(TIMED[TIMED.length - 1].start * FPS + TIMED[TIMED.length - 1].dur * FPS) + FPS;

// sound design: whoosh on every new scene, hits on big reveals, ticks on counting,
// a riser into the list, and a low drone under the dark opening
const HITS = new Set(['nightBig', 'paperBig', 'counter']);
const TICKS = new Set(['dots', 'bars', 'line']);
const Sfx = ({type, i, dur}) => (<>
  {i > 0 && <Audio src={staticFile('sfx/whoosh.wav')} volume={0.18} />}
  {HITS.has(type) && <Sequence from={4}><Audio src={staticFile('sfx/hit.wav')} volume={0.32} /></Sequence>}
  {TICKS.has(type) && [0, 1, 2, 3].map((k) => <Sequence key={k} from={14 + k * 9}><Audio src={staticFile('sfx/tick.wav')} volume={0.14} /></Sequence>)}
  {type === 'rank' && <Sequence from={6}><Audio src={staticFile('sfx/tick.wav')} volume={0.25} /></Sequence>}
  {type === 'rankEmpty' && <Sequence from={Math.max(0, Math.round((dur - 1.6) * 30))}><Audio src={staticFile('sfx/riser.wav')} volume={0.3} /></Sequence>}
  {type.startsWith('night') && <Audio src={staticFile('sfx/drone.wav')} volume={0.22} loop />}
</>);

const Caption = ({text}) => {
  const f = useCurrentFrame(); const o = interpolate(f, [0, 6], [0, 1], {extrapolateRight: 'clamp'});
  return (<div style={{position: 'absolute', left: 160, right: 160, bottom: 34, textAlign: 'center', opacity: o}}>
    <span style={{fontFamily: 'PatrickHand', fontSize: 34, color: '#fff', background: 'rgba(20,18,16,0.72)', padding: '6px 16px', borderRadius: 8, lineHeight: 1.5, boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone'}}>{text}</span>
  </div>);
};

export const Episode = ({captions = !VOICED}) => (
  <AbsoluteFill style={{background: C.paper}}>
    {TIMED.map((b, i) => (
      <Sequence key={i} from={Math.round(b.start * FPS)} durationInFrames={Math.round(b.dur * FPS)}>
        <Scene v={b.v} dur={b.dur} />
        {captions && <Caption text={b.text} />}
        {b.audio && <Audio src={staticFile(b.audio)} volume={1} />}
        <Sfx type={b.v.type} i={i} dur={b.dur} />
      </Sequence>
    ))}
    <div style={{position: 'absolute', left: 40, top: 30, fontFamily: 'PatrickHand', fontSize: 24, color: '#8a7f72', letterSpacing: 3}}>THE REAL ODDS</div>
  </AbsoluteFill>
);
