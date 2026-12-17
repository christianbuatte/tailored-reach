import {Composition} from 'remotion';
import {Funnel} from './Funnel';
import {Sketch} from './Sketch';
import {Episode, TOTAL} from './ep01/Episode';
import {Episode as Episode2, TOTAL as TOTAL2} from './ep02/Episode';
import {Episode as Episode3, TOTAL as TOTAL3} from './ep03/Episode';
import {Episode as Episode4, TOTAL as TOTAL4} from './ep04/Episode';
export const Root = () => (
  <>
  <Composition id="Ep01" component={Episode} durationInFrames={TOTAL} fps={30} width={1920} height={1080} />
  <Composition id="Ep02" component={Episode2} durationInFrames={TOTAL2} fps={30} width={1920} height={1080} />
  <Composition id="Ep03" component={Episode3} durationInFrames={TOTAL3} fps={30} width={1920} height={1080} />
      <Composition id="Ep04" component={Episode4} durationInFrames={TOTAL4} fps={30} width={1920} height={1080} />
  <Composition id="SketchTest" component={Sketch} durationInFrames={30 * 16} fps={30} width={1920} height={1080} />
  <Composition id="BurglaryOpen" component={Funnel} durationInFrames={30 * 34} fps={30} width={1920} height={1080} />
  </>
);
