import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame} from 'remotion';
import data from '../gen/ep15.json';
import {LINES} from '../gen/ep15_lines';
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
  {line: 'Light, old man.', dur: 3.0, cx: 1100, caption: 'THE HEAVENLY DEMON IS IN THE SEA', capTop: 40},
  {line: 'Black, the way it always was.', dur: 3.2, cx: 960, caption: 'HIS FLAME LIT ITSELF'},
  {line: 'Young master of the chair.', dur: 3.0, cx: 1100, caption: 'THE DROWNED BOW TO HIM'},
  {line: 'The chair has two sons', dur: 3.2, cx: 1300, caption: 'WHO IS THE ELDER?'},
  {line: "And who's the old woman with the sword?", dur: 2.4, cx: 1260},
  {line: 'Old?', dur: 1.4, cx: 700, caption: 'WRONG QUESTION'},
  {line: 'Successor. One spark of black', dur: 2.8, cx: 960, caption: 'THE SYSTEM WANTS HIM TO BURN'},
  {line: 'To Gao Chen, my successor.', dur: 4.2, cx: 960, caption: 'A LETTER 300 YEARS LATE'},
  {line: "I'm sorry, Successor. I run on the black flame.", dur: 3.2, cx: 960, caption: 'THE TRAITOR IS IN HIS HEAD'},
  {line: 'System. Off.', dur: 1.8, cx: 760},
  {line: 'Somebody had to carry the flame', dur: 3.2, cx: 1190, caption: 'HIS ELDER BROTHER'},
  {line: 'His hand. That', dur: 3.0, cx: 1300, caption: 'RUN. DON’T WAIT.'},
  {line: "Ah. Somebody's paid for the light.", dur: 3.0, cx: 1000, caption: 'THE DEMON STANDS'},
  {line: 'Nobody. Nobody', dur: 3.0, cx: 1000, caption: 'NEXT: THE FIRST KEEPER'},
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
export const Trailer15: React.FC = () => {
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
          <Audio src={staticFile('ep15/mix.wav')} startFrom={p.src} endAt={p.src + p.d} />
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
            <div style={{fontFamily: FONT.brush, fontSize: 70, color: P.amber, marginTop: 30}}>Episode 15 · The Drowned Demon</div>
            <div style={{fontFamily: FONT.title, fontWeight: 700, fontSize: 44, color: '#fff', marginTop: 60, letterSpacing: 4}}>FULL EPISODE ON THE CHANNEL</div>
          </div>
          <Audio src={staticFile('ep15/mix.wav')} startFrom={Math.max(0, (data as {frames: number}).frames - 900)} volume={0.8} />
        </AbsoluteFill>
      )}
      <FilmLook f={f} vignette={0.5} />
    </AbsoluteFill>
  );
};
