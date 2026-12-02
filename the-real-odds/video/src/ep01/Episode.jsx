import React from 'react';
import {Sequence, AbsoluteFill, Audio, staticFile, useCurrentFrame, interpolate} from 'remotion';
import {FPS, W, C} from './lib';
import {Scene} from './scenes';
import {BEATS, withTiming} from './timeline';

export const TIMED = withTiming(BEATS);
export const TOTAL = Math.ceil(TIMED[TIMED.length - 1].start * FPS + TIMED[TIMED.length - 1].dur * FPS) + FPS;

const Caption = ({text}) => {
  const f = useCurrentFrame(); const o = interpolate(f, [0, 6], [0, 1], {extrapolateRight: 'clamp'});
  return (<div style={{position: 'absolute', left: 160, right: 160, bottom: 34, textAlign: 'center', opacity: o}}>
    <span style={{fontFamily: 'PatrickHand', fontSize: 34, color: '#fff', background: 'rgba(20,18,16,0.72)', padding: '6px 16px', borderRadius: 8, lineHeight: 1.5, boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone'}}>{text}</span>
  </div>);
};

export const Episode = ({captions = true, audio = null}) => (
  <AbsoluteFill style={{background: C.paper}}>
    {TIMED.map((b, i) => (
      <Sequence key={i} from={Math.round(b.start * FPS)} durationInFrames={Math.round(b.dur * FPS)}>
        <Scene v={b.v} dur={b.dur} />
        {captions && <Caption text={b.text} />}
        {b.audio && <Audio src={staticFile(b.audio)} />}
      </Sequence>
    ))}
    <div style={{position: 'absolute', left: 40, top: 30, fontFamily: 'PatrickHand', fontSize: 24, color: '#8a7f72', letterSpacing: 3}}>THE REAL ODDS</div>
  </AbsoluteFill>
);
