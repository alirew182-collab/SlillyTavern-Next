import React from 'react';
import {AbsoluteFill, Sequence} from 'remotion';
import data from '../gen/ep6.json';
import {Episode6Scene} from './Episode';
import {SceneData} from './TalkScene';
import {P} from '../lib/palette';
import {FONT} from '../lib/fonts';

const SCENES = (data as unknown as {scenes: SceneData[]}).scenes;

/** YouTube thumbnail (1280×720): one episode frame, re-cropped, plus 2–4 words of big text and a System badge. */
export type ThumbProps = {src: number; zoom: number; cx: number; cy: number; top: string; big: string; badge?: string; side: 'left' | 'right'; tint: string};

export const Thumb6: React.FC<ThumbProps> = ({src, zoom, cx, cy, top, big, badge, side, tint}) => {
  const s = SCENES.find((x) => src >= x.from && src < x.to)!;
  const k = (1280 / 1920) * zoom;
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
      <AbsoluteFill style={{width: 1920, height: 1080, transformOrigin: '0 0', transform: `translate(${640 - cx * k}px, ${360 - cy * k}px) scale(${k})`}}>
        <Sequence from={s.from - src} layout="none">
          <Episode6Scene s={s} />
        </Sequence>
      </AbsoluteFill>
      {/* readability: dark gradient on the text side + warm vignette */}
      <AbsoluteFill style={{background: `linear-gradient(${side === 'left' ? 90 : 270}deg, rgba(4,5,14,0.88) 0%, rgba(4,5,14,0.55) 34%, rgba(0,0,0,0) 58%)`}} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)'}} />
      <div style={{position: 'absolute', top: 70, [side]: 50, width: 560, textAlign: side}}>
        <div style={{fontFamily: FONT.brush, fontSize: 54, color: tint, textShadow: '3px 3px 0 #000, 0 0 18px #000'}}>{top}</div>
        <div style={{fontFamily: FONT.title, fontWeight: 900, fontSize: 104, lineHeight: 0.98, color: '#fff6e2', marginTop: 8, textShadow: `0 0 28px ${tint}, 5px 5px 0 #000, -2px -2px 0 #000`}}>{big}</div>
        {badge && (
          <div style={{display: 'inline-block', marginTop: 26, padding: '10px 22px', border: `3px solid ${P.amber}`, background: 'rgba(10,14,30,0.9)', fontFamily: FONT.sub, fontWeight: 800, fontSize: 34, color: '#ffe3a8', letterSpacing: 1, boxShadow: `0 0 22px ${P.amber}`}}>{badge}</div>
        )}
      </div>
    </AbsoluteFill>
  );
};

export const THUMBS: Record<string, ThumbProps> = {
  A: {src: 82740, zoom: 1.55, cx: 1060, cy: 470, top: 'Year 23 of his memory', big: 'HE CUT HEAVEN’S THREAD', badge: 'MEMORY OIL − 1 YEAR', side: 'left', tint: '#ffb347'},
  B: {src: 73200, zoom: 1.4, cx: 1250, cy: 560, top: 'She keeps every debt', big: 'BROOM VS LEDGER', badge: 'INTEREST APPLIES', side: 'right', tint: '#ffd36a'},
  C: {src: 29050, zoom: 1.6, cx: 1150, cy: 480, top: 'A janitor vs a dragon', big: 'BROOM FORM: MOPPING', badge: 'TECHNIQUE: UNKNOWN', side: 'right', tint: '#4fb6ff'},
};
