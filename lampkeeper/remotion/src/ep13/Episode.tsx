import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame} from 'remotion';
import data from '../gen/ep13.json';
import {LINES} from '../gen/ep13_lines';
import {FilmLook, Letterbox, Subtitle} from '../fx/Fx';
import {Episode6Scene} from '../ep6/Episode';
import {SceneData, setActiveLines} from '../ep6/TalkScene';
import {clamp, ramp} from '../lib/anim';

export const EP13_SCENES = (data as unknown as {frames: number; scenes: SceneData[]}).scenes;
export const EP13_FRAMES = (data as {frames: number}).frames;

/** Episode 13 — Heaven's Audit. Same scene engine as Ep6, its own timeline, voices and mix. */
export const Episode13: React.FC = () => {
  setActiveLines(LINES);
  const f = useCurrentFrame();
  const line = LINES.find((l) => f >= l.from - 3 && f < l.to + 10);
  const sc = EP13_SCENES.find((s) => f >= s.from && f < s.to);
  const isCard = sc && (sc.kind === 'card' || sc.set.kind === 'endcard');
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Audio src={staticFile('ep13/mix.wav')} />
      {EP13_SCENES.map((s) => (
        <Sequence key={s.id} from={s.from} durationInFrames={Math.max(1, s.to - s.from)}>
          <Episode6Scene s={s} />
        </Sequence>
      ))}
      <FilmLook f={f} />
      {!isCard && <Letterbox amount={1} />}
      {line && (
        <Subtitle
          text={line.text}
          speaker={line.speaker}
          bottom={isCard ? 90 : 150}
          opacity={Math.min(ramp(f, line.from - 3, line.from + 3), 1 - ramp(f, line.to + 4, line.to + 10))}
        />
      )}
      {sc && <AbsoluteFill style={{background: '#000', opacity: clamp(1 - Math.min(f - sc.from, sc.to - f) / 5, 0, 1) * (sc.kind === 'fight' ? 0 : 0.85)}} />}
    </AbsoluteFill>
  );
};
