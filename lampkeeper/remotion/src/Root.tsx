import React from 'react';
import {Composition, Series} from 'remotion';
import {TestShot, TEST_FRAMES} from './test/TestShot';
import {TestFight, TEST_FIGHT_FRAMES} from './test/TestFight';
import {Recap, RECAP_FRAMES} from './ep6/Recap';
import {Episode6Body, EP6_FRAMES} from './ep6/Episode';
import {Trailer6, TRAILER_FRAMES} from './ep6/Trailer';
import {Thumb6, THUMBS} from './ep6/Thumb';
import {Episode7, EP7_FRAMES} from './ep7/Episode';
import {Trailer7, TRAILER_FRAMES as TRAILER7_FRAMES} from './ep7/Trailer';
import {Thumb7, THUMBS7} from './ep7/Thumb';
import {Episode8, EP8_FRAMES} from './ep8/Episode';
import {Trailer8, TRAILER_FRAMES as TRAILER8_FRAMES} from './ep8/Trailer';
import {Thumb8, THUMBS8} from './ep8/Thumb';
import {Episode9, EP9_FRAMES} from './ep9/Episode';
import {Trailer9, TRAILER_FRAMES as TRAILER9_FRAMES} from './ep9/Trailer';
import {Thumb9, THUMBS9} from './ep9/Thumb';
import {Episode10, EP10_FRAMES} from './ep10/Episode';
import {Trailer10, TRAILER_FRAMES as TRAILER10_FRAMES} from './ep10/Trailer';
import {Thumb10, THUMBS10} from './ep10/Thumb';
import {Episode11, EP11_FRAMES} from './ep11/Episode';
import {Trailer11, TRAILER_FRAMES as TRAILER11_FRAMES} from './ep11/Trailer';
import {Thumb11, THUMBS11} from './ep11/Thumb';
import {Episode12, EP12_FRAMES} from './ep12/Episode';
import {Trailer12, TRAILER_FRAMES as TRAILER12_FRAMES} from './ep12/Trailer';
import {Thumb12, THUMBS12} from './ep12/Thumb';
import {Episode13, EP13_FRAMES} from './ep13/Episode';
import {Trailer13, TRAILER_FRAMES as TRAILER13_FRAMES} from './ep13/Trailer';
import {Thumb13, THUMBS13} from './ep13/Thumb';
import {Episode14, EP14_FRAMES} from './ep14/Episode';
import {Trailer14, TRAILER_FRAMES as TRAILER14_FRAMES} from './ep14/Trailer';
import {Thumb14, THUMBS14} from './ep14/Thumb';
import {Episode15, EP15_FRAMES} from './ep15/Episode';
import {Trailer15, TRAILER_FRAMES as TRAILER15_FRAMES} from './ep15/Trailer';
import {Thumb15, THUMBS15} from './ep15/Thumb';

/** Episode 6 as one video: the ~10-minute "previously" recap, then the ~25-minute episode. */
const Episode06: React.FC = () => (
  <Series>
    <Series.Sequence durationInFrames={RECAP_FRAMES}>
      <Recap />
    </Series.Sequence>
    <Series.Sequence durationInFrames={EP6_FRAMES}>
      <Episode6Body />
    </Series.Sequence>
  </Series>
);

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Episode-06" component={Episode06} durationInFrames={RECAP_FRAMES + EP6_FRAMES} fps={60} width={1920} height={1080} />
    <Composition id="Episode-06-Body" component={Episode6Body} durationInFrames={EP6_FRAMES} fps={60} width={1920} height={1080} />
    <Composition id="Episode-08" component={Episode8} durationInFrames={EP8_FRAMES} fps={60} width={1920} height={1080} />
    <Composition id="Trailer-08-Shorts" component={Trailer8} durationInFrames={TRAILER8_FRAMES} fps={60} width={1080} height={1920} />
    <Composition id="Thumb-08-A" component={Thumb8} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS8.A} />
    <Composition id="Thumb-08-B" component={Thumb8} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS8.B} />
    <Composition id="Thumb-08-C" component={Thumb8} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS8.C} />
    <Composition id="Episode-09" component={Episode9} durationInFrames={EP9_FRAMES} fps={60} width={1920} height={1080} />
    <Composition id="Trailer-09-Shorts" component={Trailer9} durationInFrames={TRAILER9_FRAMES} fps={60} width={1080} height={1920} />
    <Composition id="Thumb-09-A" component={Thumb9} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS9.A} />
    <Composition id="Thumb-09-B" component={Thumb9} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS9.B} />
    <Composition id="Thumb-09-C" component={Thumb9} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS9.C} />
    <Composition id="Episode-10" component={Episode10} durationInFrames={EP10_FRAMES} fps={60} width={1920} height={1080} />
    <Composition id="Trailer-10-Shorts" component={Trailer10} durationInFrames={TRAILER10_FRAMES} fps={60} width={1080} height={1920} />
    <Composition id="Thumb-10-A" component={Thumb10} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS10.A} />
    <Composition id="Thumb-10-B" component={Thumb10} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS10.B} />
    <Composition id="Thumb-10-C" component={Thumb10} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS10.C} />
    <Composition id="Episode-11" component={Episode11} durationInFrames={EP11_FRAMES} fps={60} width={1920} height={1080} />
    <Composition id="Trailer-11-Shorts" component={Trailer11} durationInFrames={TRAILER11_FRAMES} fps={60} width={1080} height={1920} />
    <Composition id="Thumb-11-A" component={Thumb11} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS11.A} />
    <Composition id="Thumb-11-B" component={Thumb11} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS11.B} />
    <Composition id="Thumb-11-C" component={Thumb11} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS11.C} />
    <Composition id="Episode-12" component={Episode12} durationInFrames={EP12_FRAMES} fps={60} width={1920} height={1080} />
    <Composition id="Trailer-12-Shorts" component={Trailer12} durationInFrames={TRAILER12_FRAMES} fps={60} width={1080} height={1920} />
    <Composition id="Thumb-12-A" component={Thumb12} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS12.A} />
    <Composition id="Thumb-12-B" component={Thumb12} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS12.B} />
    <Composition id="Thumb-12-C" component={Thumb12} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS12.C} />
    <Composition id="Episode-13" component={Episode13} durationInFrames={EP13_FRAMES} fps={60} width={1920} height={1080} />
    <Composition id="Trailer-13-Shorts" component={Trailer13} durationInFrames={TRAILER13_FRAMES} fps={60} width={1080} height={1920} />
    <Composition id="Thumb-13-A" component={Thumb13} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS13.A} />
    <Composition id="Thumb-13-B" component={Thumb13} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS13.B} />
    <Composition id="Thumb-13-C" component={Thumb13} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS13.C} />
    <Composition id="Episode-14" component={Episode14} durationInFrames={EP14_FRAMES} fps={60} width={1920} height={1080} />
    <Composition id="Trailer-14-Shorts" component={Trailer14} durationInFrames={TRAILER14_FRAMES} fps={60} width={1080} height={1920} />
    <Composition id="Thumb-14-A" component={Thumb14} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS14.A} />
    <Composition id="Thumb-14-B" component={Thumb14} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS14.B} />
    <Composition id="Thumb-14-C" component={Thumb14} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS14.C} />
    <Composition id="Episode-15" component={Episode15} durationInFrames={EP15_FRAMES} fps={60} width={1920} height={1080} />
    <Composition id="Trailer-15-Shorts" component={Trailer15} durationInFrames={TRAILER15_FRAMES} fps={60} width={1080} height={1920} />
    <Composition id="Thumb-15-A" component={Thumb15} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS15.A} />
    <Composition id="Thumb-15-B" component={Thumb15} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS15.B} />
    <Composition id="Thumb-15-C" component={Thumb15} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS15.C} />
    <Composition id="Episode-07" component={Episode7} durationInFrames={EP7_FRAMES} fps={60} width={1920} height={1080} />
    <Composition id="Trailer-07-Shorts" component={Trailer7} durationInFrames={TRAILER7_FRAMES} fps={60} width={1080} height={1920} />
    <Composition id="Thumb-07-A" component={Thumb7} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS7.A} />
    <Composition id="Thumb-07-B" component={Thumb7} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS7.B} />
    <Composition id="Thumb-07-C" component={Thumb7} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS7.C} />
    <Composition id="Thumb-06-A" component={Thumb6} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS.A} />
    <Composition id="Thumb-06-B" component={Thumb6} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS.B} />
    <Composition id="Thumb-06-C" component={Thumb6} durationInFrames={1} fps={60} width={1280} height={720} defaultProps={THUMBS.C} />
    <Composition id="Trailer-06-Shorts" component={Trailer6} durationInFrames={TRAILER_FRAMES} fps={60} width={1080} height={1920} />
    <Composition id="Recap-06" component={Recap} durationInFrames={RECAP_FRAMES} fps={60} width={1920} height={1080} />
    <Composition id="Test-RenKindle" component={TestShot} durationInFrames={TEST_FRAMES} fps={60} width={1920} height={1080} />
    <Composition id="Test-Fight" component={TestFight} durationInFrames={TEST_FIGHT_FRAMES} fps={60} width={1920} height={1080} />
  </>
);
