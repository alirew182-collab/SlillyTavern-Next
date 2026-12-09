import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import recap from '../gen/recap6.json';
import {LINES} from '../gen/recap6_lines';
import {lerp, ramp, EASE} from '../lib/anim';
import {P} from '../lib/palette';
import {Particles, Subtitle} from '../fx/Fx';
import {LampTag, SystemWindow, TitleText} from '../fx/SystemUI';
import {FONT} from '../lib/fonts';

type Shot = {
  id: string;
  from: number;
  voice: number;
  to: number;
  v: (string | number | number[])[];
  src?: string;
  sys?: [string, string[]];
  lamp?: [string, string];
  beat?: boolean;
};
const SHOTS = (recap as {frames: number; shots: Shot[]}).shots;
export const RECAP_FRAMES = (recap as {frames: number}).frames;
const XF = 14; // crossfade frames

/** One recap shot: earlier-episode footage / frame with a "memory" grade, or an episode chapter card. */
const RecapShot: React.FC<{s: Shot; dur: number}> = ({s, dur}) => {
  const f = useCurrentFrame();
  const kind = s.v[0] as string;
  const fadeIn = ramp(f, 0, XF);
  let body: React.ReactNode = null;
  if (kind === 'still' && s.src) {
    const a = s.v[2] as number[];
    const b = s.v[3] as number[];
    const k = EASE(Math.min(1, f / Math.max(1, dur)));
    const z = lerp(a[2], b[2], k);
    const cx = lerp(a[0], b[0], k);
    const cy = lerp(a[1], b[1], k);
    const portrait = s.src.includes('refs_');
    body = (
      <AbsoluteFill style={{background: '#06070f'}}>
        {portrait && (
          // portraits are square: a blurred-free soft backdrop made of the same image, darkened
          <Img src={staticFile(s.src)} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', opacity: 0.25}} />
        )}
        <Img
          src={staticFile(s.src)}
          style={{
            position: 'absolute',
            width: '100%',
            height: '100%',
            objectFit: portrait ? 'contain' : 'cover',
            transform: `scale(${z}) translate(${(0.5 - cx) * 100}%, ${(0.5 - cy) * 100}%)`,
          }}
        />
      </AbsoluteFill>
    );
  } else if (kind === 'clip' && s.src) {
    body = (
      <AbsoluteFill style={{transform: `scale(${1.02 + f / 6000})`}}>
        <OffthreadVideo src={staticFile(s.src)} muted style={{width: '100%', height: '100%'}} />
      </AbsoluteFill>
    );
  } else if (kind === 'card') {
    const t = f / 60;
    body = (
      <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 55%, #2a2448 0%, ${P.skyTop} 70%)`}}>
        <Particles t={t} kind="embers" count={50} seed={s.id.length} area={[0, 200, 1920, 900]} power={0.7} />
        <svg width="100%" height="100%" viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0}}>
          {Array.from({length: 9}, (_, i) => {
            const x = 260 + i * 175;
            const y = 820 + Math.sin(t * 1.4 + i) * 8;
            return (
              <g key={i} opacity={0.75}>
                <circle cx={x} cy={y - 26} r={46} fill={P.amber} opacity={0.12} />
                <path d={`M${x - 20},${y} L${x + 20},${y} L${x + 14},${y - 18} L${x - 14},${y - 18} Z`} fill="#2a1a10" />
                <path d={`M${x},${y - 56} C${x + 8},${y - 44} ${x + 9},${y - 32} ${x},${y - 22} C${x - 9},${y - 32} ${x - 8},${y - 44} ${x},${y - 56} Z`} fill={P.amber} />
              </g>
            );
          })}
        </svg>
        <TitleText title={s.v[1] as string} sub={s.v[2] as string} age={f} dur={dur + XF} y={470} size={120} />
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{opacity: fadeIn}}>
      {body}
      {kind !== 'card' && (
        <>
          {/* memory grade: cool wash + vignette */}
          <AbsoluteFill style={{background: '#1a2350', opacity: 0.16}} />
          <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 50%, rgba(3,3,10,0.75) 100%)'}} />
        </>
      )}
      {s.sys && <SystemWindow title={s.sys[0]} lines={s.sys[1]} age={f - (s.voice - s.from) - 10} dur={dur - (s.voice - s.from) - 4} x={1360} y={250} w={820} scale={0.9} />}
      {s.lamp && <LampTag name={s.lamp[0]} oil={s.lamp[1]} age={f - 20} dur={dur - 24} x={420} y={170} red={s.lamp[1].includes('DAY') && parseInt(s.lamp[1]) < 10} />}
    </AbsoluteFill>
  );
};

export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  const line = LINES.find((l) => f >= l.from - 3 && f < l.to + 10);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Audio src={staticFile('recap6/mix.wav')} />
      {SHOTS.map((s, i) => {
        const start = i ? s.from - XF : 0;
        const dur = s.to - start;
        return (
          <Sequence key={s.id} from={start} durationInFrames={dur + (i < SHOTS.length - 1 ? XF : 0)}>
            <RecapShot s={s} dur={dur} />
          </Sequence>
        );
      })}
      {/* "previously" badge */}
      <div
        style={{
          position: 'absolute',
          left: 48,
          top: 40,
          fontFamily: FONT.title,
          fontWeight: 700,
          fontSize: 26,
          letterSpacing: 6,
          color: P.amberHot,
          opacity: 0.85 * (1 - ramp(f, RECAP_FRAMES - 40, RECAP_FRAMES)),
          textShadow: '0 0 8px #000',
        }}
      >
        PREVIOUSLY · THE LAMP KEEPER RETURNS
      </div>
      {line && <Subtitle text={line.text} speaker="Narrator" bottom={60} opacity={Math.min(ramp(f, line.from - 3, line.from + 3), 1 - ramp(f, line.to + 4, line.to + 10))} />}
      <AbsoluteFill style={{background: '#000', opacity: 1 - ramp(f, 0, 20) + ramp(f, RECAP_FRAMES - 30, RECAP_FRAMES)}} />
    </AbsoluteFill>
  );
};
