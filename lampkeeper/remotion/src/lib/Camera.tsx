import React, {createContext, useContext} from 'react';
import {AbsoluteFill} from 'remotion';
import {PERF} from './perf';

/** Design space of every scene; vertical Shorts render the same scenes scaled + cropped. */
export const DW = 1920;
export const DH = 1080;

export type Cam = {x: number; y: number; zoom: number; rot: number};
const CamCtx = createContext<Cam>({x: 0, y: 0, zoom: 1, rot: 0});
export const CameraProvider = CamCtx.Provider;
export const useCam = () => useContext(CamCtx);

/**
 * A parallax plane. depth 0 = infinitely far (static), 1 = the action plane, >1 = foreground.
 * Camera pan/zoom/roll are scaled by depth, so stacked layers give real depth when the camera moves.
 */
export const Layer: React.FC<{
  depth: number;
  blur?: number;
  opacity?: number;
  blend?: React.CSSProperties['mixBlendMode'];
  children: React.ReactNode;
}> = ({depth, blur = 0, opacity = 1, blend, children}) => {
  const cam = useCam();
  const W = DW;
  const H = DH;
  const s = 1 + (cam.zoom - 1) * depth;
  const r = cam.rot * Math.min(1.2, depth);
  return (
    <AbsoluteFill
      style={{
        transformOrigin: '0 0',
        transform: `translate(${W / 2}px, ${H / 2}px) rotate(${r}deg) scale(${s}) translate(${-W / 2 - cam.x * depth}px, ${-H / 2 - cam.y * depth}px)`,
        filter: blur > 0.3 && !PERF.noBlur ? `blur(${blur}px)` : undefined,
        opacity,
        mixBlendMode: PERF.noBlend ? undefined : blend,
      }}
    >
      {children}
    </AbsoluteFill>
  );
};

/** Full-frame SVG canvas in 1920×1080 design units; content may extend past the edges for panning. */
export const Stage: React.FC<{children: React.ReactNode; w?: number; h?: number}> = ({children, w = 1920, h = 1080}) => (
  <svg width="100%" height="100%" viewBox={`0 0 ${w} ${h}`} preserveAspectRatio="xMidYMid slice" style={{overflow: 'visible'}}>
    {children}
  </svg>
);
