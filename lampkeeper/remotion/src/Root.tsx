import React from 'react';
import {Composition} from 'remotion';
import {TestShot, TEST_FRAMES} from './test/TestShot';

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Test-RenKindle" component={TestShot} durationInFrames={TEST_FRAMES} fps={60} width={1920} height={1080} />
  </>
);
