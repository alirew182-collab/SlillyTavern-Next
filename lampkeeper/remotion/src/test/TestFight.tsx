import React from 'react';
import {AbsoluteFill, Audio, staticFile, useCurrentFrame} from 'remotion';
import {FightEel, FIGHT_FRAMES} from '../ep6/FightEel';
import {FilmLook, Letterbox, Subtitle} from '../fx/Fx';
import {ramp} from '../lib/anim';
import {loadSeriesFonts} from '../lib/fonts';
import {LINES} from '../gen/ep6_lines';

loadSeriesFonts();

/** Test fight = the Ep6 cliff fight with its slice of the Ep6 sound mix (8.5 s → 14.5 s). */
export const TEST_FIGHT_FRAMES = FIGHT_FRAMES;
const AUDIO_FROM = 510;

export const TestFight: React.FC = () => {
  const f = useCurrentFrame();
  const g = f + AUDIO_FROM;
  const line = LINES.find((l) => g >= l.from - 3 && g < l.to + 12);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <FightEel />
      <FilmLook f={f} />
      <Letterbox amount={1} />
      {line && (
        <Subtitle text={line.text} speaker={line.speaker} bottom={150} opacity={Math.min(ramp(g, line.from - 3, line.from + 3), 1 - ramp(g, line.to + 6, line.to + 12))} />
      )}
      <AbsoluteFill style={{background: '#000', opacity: 1 - ramp(f, 0, 8) + ramp(f, FIGHT_FRAMES - 14, FIGHT_FRAMES)}} />
      <Audio src={staticFile('ep6/mix.wav')} startFrom={AUDIO_FROM} endAt={AUDIO_FROM + FIGHT_FRAMES} />
    </AbsoluteFill>
  );
};
