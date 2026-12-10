import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame} from 'remotion';
import data from '../gen/ep10.json';
import {LINES} from '../gen/ep10_lines';
import {Episode6Scene} from '../ep6/Episode';
import {HideSystemWindows, SceneData, setActiveLines} from '../ep6/TalkScene';
import {FilmLook, Particles} from '../fx/Fx';
import {clamp, ramp} from '../lib/anim';
import {P} from '../lib/palette';
import {FONT} from '../lib/fonts';

const SCENES = (data as unknown as {scenes: SceneData[]}).scenes;

/** A beat of the vertical trailer: start at a line (by text) or a scene offset; `cx` = horizontal focus in the 1920 frame. */
type Beat = {line?: string; scene?: string; off?: number; dur: number; cx?: number; caption?: string; capTop?: number};

const BEATS: Beat[] = [
  {line: 'Keep your chin up, brat.', dur: 3.0, cx: 960, caption: 'SHE SAID THIS AN HOUR AFTER SHE DIED', capTop: 40},
  {line: 'A petition, received at the Alliance', dur: 4.4, cx: 1000, caption: 'HIS SECT ASKED TO DIE'},
  {line: 'Lu Jun. L, U. J, U, N.', dur: 3.2, cx: 640},
  {line: "Because I've seen this Hall dark.", dur: 3.4, cx: 760},
  {line: "Because you'd have done it.", dur: 4.4, cx: 760, caption: 'SHE PAID WITH HER OWN OIL'},
  {line: "It's the hand that taught mine.", dur: 2.6, cx: 800},
  {line: 'I only lent them, Gao.', dur: 3.8, cx: 1500, caption: 'THE SECT LEADER HAS SLEPT FOR 20 YEARS'},
  {line: 'Or. Give me your thirty-five days', dur: 4.2, cx: 1000},
  {line: "Don't you dare, brat.", dur: 2.6, cx: 1140, caption: 'TRADE DENIED'},
  {line: 'There you are, you stupid thing.', dur: 2.6, cx: 1080},
  {line: 'Keep the lamp, little Lan.', dur: 3.2, cx: 820},
  {line: "Chin up, brat. You weren't supposed", dur: 4.4, cx: 980, caption: 'WHO IS THE SYSTEM?'},
];

const resolve = (b: Beat) => {
  if (b.line) {
    const l = LINES.find((x) => x.text.startsWith(b.line!));
    if (l) return Math.max(0, l.from - 12);
  }
  const s = SCENES.find((x) => x.id === b.scene);
  return s ? s.from + Math.round((b.off ?? 0) * 60) : 0;
};

const PLAN = (() => {
  let at = 0;
  return BEATS.map((b) => {
    const src = resolve(b);
    const d = Math.round(b.dur * 60);
    const o = {...b, src, at, d};
    at += d;
    return o;
  });
})();
const TITLE = 150;
export const TRAILER_FRAMES = PLAN[PLAN.length - 1].at + PLAN[PLAN.length - 1].d + TITLE;

/** Renders the episode frame `src + f` (scene graph only, no UI) — the episode frame as a pure function of time. */
const At: React.FC<{src: number}> = ({src}) => {
  const s = SCENES.find((x) => src >= x.from && src < x.to);
  if (!s) return null;
  return (
    <HideSystemWindows.Provider value>
      <Sequence from={s.from - src} layout="none">
        <Episode6Scene s={s} />
      </Sequence>
    </HideSystemWindows.Provider>
  );
};

const Caption: React.FC<{text: string; age: number; dur: number; top?: number}> = ({text, age, dur, top = 250}) => (
  <div style={{position: 'absolute', left: 60, right: 60, top, textAlign: 'center', opacity: Math.min(ramp(age, 0, 8), 1 - ramp(age, dur - 8, dur))}}>
    <span style={{fontFamily: FONT.title, fontWeight: 700, fontSize: 74, lineHeight: 1.3, color: '#fff4dc', textShadow: `0 0 20px ${P.amber}, 3px 3px 0 #000`, background: 'rgba(4,5,12,0.72)', padding: '2px 22px', borderRadius: 14, boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone'}}>{text}</span>
  </div>
);

/** Ep8 vertical YouTube Short (1080×1920): the episode's best beats, re-framed, with the real episode audio. */
export const Trailer10: React.FC = () => {
  setActiveLines(LINES);
  const f = useCurrentFrame();
  const cur = PLAN.find((p) => f >= p.at && f < p.at + p.d);
  const line = cur ? LINES.find((l) => cur.src + (f - cur.at) >= l.from && cur.src + (f - cur.at) < l.to) : undefined;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {PLAN.map((p, i) => (
        <Sequence key={i} from={p.at} durationInFrames={p.d}>
          {/* the 1920×1080 frame scaled to 1920 high, cropped around cx */}
          <AbsoluteFill style={{width: 3413, height: 1920, left: clamp(540 - (p.cx ?? 960) * 1.7778, 1080 - 3413, 0), top: 0}}>
            <AbsoluteFill style={{width: 1920, height: 1080, transform: 'scale(1.7778)', transformOrigin: '0 0'}}>
              <At src={p.src} />
            </AbsoluteFill>
          </AbsoluteFill>
          <Audio src={staticFile('ep10/mix.wav')} startFrom={p.src} endAt={p.src + p.d} />
        </Sequence>
      ))}
      {PLAN.map((p, i) => p.caption && f >= p.at && f < p.at + p.d && <Caption key={`c${i}`} text={p.caption} age={f - p.at} dur={p.d} top={p.capTop} />)}
      {line && (
        <div style={{position: 'absolute', left: 50, right: 50, bottom: 420, textAlign: 'center'}}>
          <span style={{fontFamily: 'LKSans', fontWeight: 700, fontSize: 58, lineHeight: 1.32, color: '#fff', textShadow: '0 0 8px #000, 3px 3px 0 #000, -3px -3px 0 #000', background: 'rgba(4,5,12,0.62)', padding: '2px 18px', borderRadius: 12, boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone'}}>{line.text}</span>
        </div>
      )}
      {f >= TRAILER_FRAMES - TITLE && (
        <AbsoluteFill style={{background: '#04050c', opacity: ramp(f, TRAILER_FRAMES - TITLE, TRAILER_FRAMES - TITLE + 12)}}>
          <Particles t={f / 60} kind="embers" count={50} seed={3} area={[0, 400, 1080, 1400]} />
          <div style={{position: 'absolute', left: 40, right: 40, top: 700, textAlign: 'center'}}>
            <div style={{fontFamily: FONT.title, fontWeight: 700, fontSize: 96, color: '#fff4dc', textShadow: `0 0 26px ${P.amber}`}}>THE LAMP KEEPER RETURNS</div>
            <div style={{fontFamily: FONT.brush, fontSize: 70, color: P.amber, marginTop: 30}}>Episode 10 · The Operator</div>
            <div style={{fontFamily: FONT.title, fontWeight: 700, fontSize: 44, color: '#fff', marginTop: 60, letterSpacing: 4}}>FULL EPISODE ON THE CHANNEL</div>
          </div>
          <Audio src={staticFile('ep10/mix.wav')} startFrom={Math.max(0, (data as {frames: number}).frames - 900)} volume={0.8} />
        </AbsoluteFill>
      )}
      <FilmLook f={f} vignette={0.5} />
    </AbsoluteFill>
  );
};
