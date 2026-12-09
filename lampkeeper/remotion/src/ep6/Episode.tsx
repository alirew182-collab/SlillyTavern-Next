import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame} from 'remotion';
import data from '../gen/ep6.json';
import {LINES} from '../gen/ep6_lines';
import {FilmLook, Letterbox, Particles, Subtitle} from '../fx/Fx';
import {TitleText} from '../fx/SystemUI';
import {Mountains, Sky} from '../bg/Night';
import {FightEel} from './FightEel';
import {FightScene} from './FightScene';
import {SceneData, setActiveLines, TalkScene} from './TalkScene';
import {clamp, FPS, ramp} from '../lib/anim';
import {P} from '../lib/palette';
import {FONT, loadSeriesFonts} from '../lib/fonts';

loadSeriesFonts();

const SCENES = (data as unknown as {frames: number; scenes: SceneData[]}).scenes;
export const EP6_FRAMES = (data as {frames: number}).frames;

const Lamps: React.FC<{t: number; y?: number; n?: number; out?: number}> = ({t, y = 820, n = 9, out = 0}) => (
  <svg width="100%" height="100%" viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0}}>
    {Array.from({length: n}, (_, i) => {
      const x = 960 + (i - (n - 1) / 2) * 175;
      const yy = y + Math.sin(t * 1.4 + i) * 8;
      const lit = i >= Math.floor(out * n);
      return (
        <g key={i} opacity={0.8}>
          {lit && <circle cx={x} cy={yy - 26} r={46} fill={P.amber} opacity={0.14} />}
          <path d={`M${x - 20},${yy} L${x + 20},${yy} L${x + 14},${yy - 18} L${x - 14},${yy - 18} Z`} fill="#2a1a10" />
          {lit && <path d={`M${x},${yy - 56} C${x + 8},${yy - 44} ${x + 9},${yy - 32} ${x},${yy - 22} C${x - 9},${yy - 32} ${x - 8},${yy - 44} ${x},${yy - 56} Z`} fill={P.amber} />}
        </g>
      );
    })}
  </svg>
);

const Card: React.FC<{s: SceneData}> = ({s}) => {
  const f = useCurrentFrame();
  const dur = s.to - s.from;
  const t = f / FPS;
  const spec = s.set as unknown as {card: string; title: string; sub?: string};
  if (spec.card === 'tbc')
    return (
      <AbsoluteFill style={{background: '#04050c'}}>
        <Particles t={t} kind="embers" count={30} seed={5} area={[0, 300, 1920, 800]} power={0.6} />
        <div style={{position: 'absolute', left: 0, right: 0, top: 470, textAlign: 'center', opacity: Math.min(ramp(f, 0, 20), 1 - ramp(f, dur - 20, dur))}}>
          <span style={{fontFamily: FONT.brush, fontSize: 110, color: P.amberHot, textShadow: `0 0 26px ${P.amber}`}}>{spec.title}</span>
        </div>
      </AbsoluteFill>
    );
  return (
    <AbsoluteFill style={{background: '#04050c'}}>
      <Sky t={t} moonX={960} moonY={250} moonR={120} />
      <AbsoluteFill>
        <Mountains tone="far" t={t} />
      </AbsoluteFill>
      <AbsoluteFill style={{background: 'rgba(4,5,12,0.45)'}} />
      <Particles t={t} kind="embers" count={60} seed={6} area={[0, 200, 1920, 900]} power={0.8} />
      <Lamps t={t} />
      <TitleText title={spec.title} sub={spec.sub} age={f} dur={dur} y={500} size={112} />
    </AbsoluteFill>
  );
};

const EndCard: React.FC<{s: SceneData}> = ({s}) => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const dur = s.to - s.from;
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 55%, #2a2448 0%, ${P.skyTop} 70%)`}}>
      <Particles t={t} kind="embers" count={50} seed={9} area={[0, 200, 1920, 900]} power={0.7} />
      <Lamps t={t} y={860} />
      <TitleText title="NEXT TIME" sub={(s.set as unknown as {next?: string}).next ?? 'Nine Peaks: Finals'} age={f} dur={dur} y={400} size={96} />
      <div style={{position: 'absolute', left: 0, right: 0, top: 620, textAlign: 'center', opacity: ramp(f, 90, 120) * (1 - ramp(f, dur - 20, dur))}}>
        <span style={{fontFamily: FONT.title, fontWeight: 700, fontSize: 40, letterSpacing: 6, color: '#fff4dc'}}>SUBSCRIBE · AND MIND THE FLAME</span>
      </div>
    </AbsoluteFill>
  );
};

export const Episode6Scene: React.FC<{s: SceneData}> = ({s}) => {
  if (s.kind === 'card') return <Card s={s} />;
  if (s.kind === 'eelfight') return <FightEel />;
  if (s.kind === 'fight') return <FightScene s={s} />;
  if (s.set.kind === 'endcard') return <EndCard s={s} />;
  return <TalkScene s={s} />;
};

/** The 25-minute episode body (the recap is a separate composition, joined in Episode-06). */
export const Episode6Body: React.FC = () => {
  setActiveLines(LINES);
  const f = useCurrentFrame();
  const line = LINES.find((l) => f >= l.from - 3 && f < l.to + 10);
  const sc = SCENES.find((s) => f >= s.from && f < s.to);
  const isCard = sc && (sc.kind === 'card' || sc.set.kind === 'endcard');
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Audio src={staticFile('ep6/mix.wav')} />
      {SCENES.map((s) => (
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
      {/* scene-change dips: a 6-frame blink between scenes keeps cuts from feeling like jumps */}
      {sc && <AbsoluteFill style={{background: '#000', opacity: clamp(1 - Math.min(f - sc.from, sc.to - f) / 5, 0, 1) * (sc.kind === 'fight' || sc.kind === 'eelfight' ? 0 : 0.85)}} />}
    </AbsoluteFill>
  );
};
