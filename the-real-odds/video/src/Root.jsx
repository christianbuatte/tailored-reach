import {Composition} from 'remotion';
import {Funnel} from './Funnel';
import {Sketch} from './Sketch';
import {Episode, TOTAL} from './ep01/Episode';
export const Root = () => (
  <>
  <Composition id="Ep01" component={Episode} durationInFrames={TOTAL} fps={30} width={1920} height={1080} />
  <Composition id="SketchTest" component={Sketch} durationInFrames={30 * 16} fps={30} width={1920} height={1080} />
  <Composition id="BurglaryOpen" component={Funnel} durationInFrames={30 * 34} fps={30} width={1920} height={1080} />
  </>
);
