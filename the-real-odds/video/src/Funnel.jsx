import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig, Easing} from 'remotion';

const C = {bg: '#0c0d10', ink: '#f2ede3', dim: '#2a2c31', red: '#e5483f', mute: '#8c8a85'};
const FONT = 'Inter, "Inter Display", sans-serif';
const S = 30; // fps

// deterministic shuffle so the same dots survive each stage (nested funnel)
const rank = (() => {
  const a = [...Array(100).keys()];
  let s = 7;
  for (let i = 99; i > 0; i--) { s = (s * 9301 + 49297) % 233280; const j = Math.floor((s / 233280) * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
  const r = []; a.forEach((d, k) => (r[d] = k)); return r;
})();

// timeline (seconds)
const T = {
  line1: [0, 3.2], line2: [3.2, 6.6], gridIn: 6.6,
  stages: [
    {t: 10.0, n: 43, label: 'reported to police', src: 'BJS victimization survey, 2023'},
    {t: 14.5, n: 6, label: 'solved', src: 'FBI clearance rate ≈ 14%, 2023'},
    {t: 19.0, n: 4, label: 'convicted', src: 'BJS felony case data'},
    {t: 23.5, n: 2, label: 'sent to prison', src: 'BJS felony case data'},
  ],
  outro: 28.5, catch: 31.0,
};

const Fade = ({from, to, children, style}) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [from * S, from * S + 10, to * S - 10, to * S], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const y = interpolate(f, [from * S, from * S + 14], [24, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  return <div style={{opacity: o, transform: `translateY(${y}px)`, ...style}}>{children}</div>;
};

const BigLine = ({text, from, to, color = C.ink, size = 84}) => (
  <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center'}}>
    <Fade from={from} to={to} style={{fontFamily: FONT, fontWeight: 700, fontSize: size, color, letterSpacing: -1.5, textAlign: 'center', maxWidth: 1500, lineHeight: 1.1}}>{text}</Fade>
  </AbsoluteFill>
);

export const Funnel = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;

  // which stage are we in
  let alive = 100, stageIdx = -1;
  T.stages.forEach((s, i) => { if (t >= s.t) { alive = s.n; stageIdx = i; } });
  const prevAlive = stageIdx <= 0 ? 100 : T.stages[stageIdx - 1].n;
  const stageT = stageIdx >= 0 ? t - T.stages[stageIdx].t : 0;

  const gridOn = t >= T.gridIn && t < T.catch + 0.5;
  const gridFadeOut = interpolate(t, [T.outro, T.outro + 0.8], [1, 0.25], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const cell = 62, gap = 18, size = 10 * cell + 9 * gap;
  const gx = 230, gy = (1080 - size) / 2;

  // counter
  const shown = stageIdx < 0 ? 100 : Math.round(interpolate(stageT, [0, 0.9], [prevAlive, alive], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)}));
  const isFinal = stageIdx === T.stages.length - 1;

  return (
    <AbsoluteFill style={{background: C.bg}}>
      {/* subtle vignette */}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, rgba(255,255,255,0.035) 0%, rgba(0,0,0,0) 60%)'}} />

      <BigLine text="Someone breaks into your house tonight." from={T.line1[0]} to={T.line1[1]} />
      <BigLine text={<>What are the odds they end up <span style={{color: C.red}}>in prison</span>?</>} from={T.line2[0]} to={T.line2[1]} />

      {gridOn && (
        <AbsoluteFill style={{opacity: gridFadeOut}}>
          {[...Array(100).keys()].map((d) => {
            const r = Math.floor(d / 10), c = d % 10;
            const appear = spring({frame: f - (T.gridIn * S + (r + c) * 1.6), fps, config: {damping: 14, mass: 0.6}});
            const survivesNow = rank[d] < alive;
            const survivedPrev = rank[d] < prevAlive;
            // dots dying in current stage fade over 0.8s, staggered
            let o = survivesNow ? 1 : 0.13;
            if (!survivesNow && survivedPrev && stageIdx >= 0) {
              const stagger = (rank[d] % 25) * 0.025;
              o = interpolate(stageT, [stagger, stagger + 0.7], [1, 0.13], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
            }
            const red = isFinal && survivesNow;
            const pulse = red ? 1 + 0.08 * Math.sin(t * 5) : 1;
            return (
              <div key={d} style={{position: 'absolute', left: gx + c * (cell + gap), top: gy + r * (cell + gap), width: cell, height: cell, borderRadius: '50%',
                background: red ? C.red : C.ink, opacity: o * appear, transform: `scale(${appear * pulse})`,
                boxShadow: red ? `0 0 ${30 + 10 * Math.sin(t * 5)}px ${C.red}` : 'none'}} />
            );
          })}

          {/* right panel */}
          <div style={{position: 'absolute', left: 1130, top: 300, width: 650, fontFamily: FONT}}>
            <Fade from={T.gridIn + 0.6} to={99} style={{}}>
              <div style={{fontSize: 210, fontWeight: 800, color: isFinal ? C.red : C.ink, letterSpacing: -6, lineHeight: 1, fontVariantNumeric: 'tabular-nums'}}>{shown}</div>
              <div style={{fontSize: 44, fontWeight: 600, color: C.ink, marginTop: 10}}>
                {stageIdx < 0 ? 'burglaries' : T.stages[stageIdx].label}
              </div>
              <div style={{fontSize: 24, color: C.mute, marginTop: 18, height: 30}}>
                {stageIdx < 0 ? 'out of 100' : `source: ${T.stages[stageIdx].src}`}
              </div>
            </Fade>
            {/* stage breadcrumbs */}
            <div style={{display: 'flex', gap: 14, marginTop: 60}}>
              {['100', ...T.stages.map((s) => String(s.n))].map((n, i) => (
                <div key={i} style={{fontSize: 26, fontWeight: 700, color: i - 1 === stageIdx ? (isFinal ? C.red : C.ink) : C.dim, opacity: t > T.gridIn + 1 ? 1 : 0}}>
                  {n}{i < 4 ? <span style={{color: C.dim, margin: '0 0 0 14px'}}>→</span> : null}
                </div>
              ))}
            </div>
          </div>
        </AbsoluteFill>
      )}

      <BigLine text={<><span style={{color: C.red}}>2</span> out of 100.</>} from={T.outro + 0.6} to={T.catch} size={150} />
      <BigLine text="But there's a catch." from={T.catch} to={34} size={96} />

      {/* small brand mark */}
      <div style={{position: 'absolute', left: 60, bottom: 46, fontFamily: FONT, fontSize: 22, fontWeight: 700, letterSpacing: 4, color: C.mute}}>THE REAL ODDS</div>
    </AbsoluteFill>
  );
};
