import React from 'react';
import {Composition} from 'remotion';
import {TestShot, TEST_FRAMES} from './test/TestShot';
import {TestFight, TEST_FIGHT_FRAMES} from './test/TestFight';
import {Recap, RECAP_FRAMES} from './ep6/Recap';

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Test-RenKindle" component={TestShot} durationInFrames={TEST_FRAMES} fps={60} width={1920} height={1080} />
    <Composition id="Test-Fight" component={TestFight} durationInFrames={TEST_FIGHT_FRAMES} fps={60} width={1920} height={1080} />
    <Composition id="Recap-06" component={Recap} durationInFrames={RECAP_FRAMES} fps={60} width={1920} height={1080} />
  </>
);
