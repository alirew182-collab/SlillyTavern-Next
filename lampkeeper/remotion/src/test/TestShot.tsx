import React from 'react';
import {AbsoluteFill, Audio, staticFile, useCurrentFrame} from 'remotion';
import {Cam, CameraProvider, Layer} from '../lib/Camera';
import {FPS, onTwos, OUT, ramp, shake, springStep, track, sumShake, BACK} from '../lib/anim';
import {Cliff, Foreground, Haze, LampHall, Mountains, Sky} from '../bg/Night';
import {Ren, REN_IDLE, RenPose, renHand} from '../chars/Ren';
import {DashLines, FilmLook, Flash, GodRays, LensFlare, Letterbox, Particles, QiFlame, SpeedLines, Subtitle} from '../fx/Fx';
import {loadSeriesFonts} from '../lib/fonts';
import {LINES} from '../gen/test_lines';

loadSeriesFonts();

export const TEST_FRAMES = 540;
const REN_X = 1100;
const REN_Y = 890;
const BURST = 200;

/** Project a point on a parallax plane (depth d) to screen space for the current camera. */
const project = (cam: Cam, x: number, y: number, d = 1) => {
  const s = 1 + (cam.zoom - 1) * d;
  return {x: 960 + (x - 960 - cam.x * d) * s, y: 540 + (y - 540 - cam.y * d) * s};
};

const mouthAt = (cf: number) => {
  const l = LINES.find((x) => x.speaker === 'Ren' && cf >= x.from && cf < x.to);
  if (!l) return 0;
  const v = l.mouth[Math.floor((cf - l.from) / 5)] ?? 0;
  return v === 2 ? 0.75 : v === 1 ? 0.35 : 0;
};

const renPose = (cf: number): RenPose => {
  const raise = track(cf, [120, 175], [0, 1], BACK);
  const burst = ramp(cf, BURST, BURST + 10);
  return {
    ...REN_IDLE,
    lean: 2 + raise * 3 - burst * 2,
    crouch: burst * 0.25,
    headTilt: track(cf, [120, 170, BURST, BURST + 20], [0, 9, 9, 2]),
    look: track(cf, [0, 120, 170], [0.4, 0.4, 0.9]),
    armN: [6 + raise * 64 + burst * 12, 8 + raise * 34 - burst * 10],
    armF: [-4 - burst * 18, 6 + burst * 20],
    handN: raise > 0.5 ? 'palm' : 'relaxed',
    handF: burst > 0.5 ? 'fist' : 'relaxed',
    blink: (cf >= 60 && cf < 70) || (cf >= 395 && cf < 405) ? 1 : 0,
    mouth: mouthAt(cf),
    brow: track(cf, [0, 150, BURST], [0, 0.2, -0.8]),
    eyeGlow: track(cf, [BURST - 5, BURST + 5, 540], [0, 1, 0.7]),
    narrow: track(cf, [BURST, BURST + 10], [0, 0.35]),
  };
};

export const TestShot: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS; // smooth time: camera + FX (60 fps)
  const cf = onTwos(f); // character frame on twos (12 drawings/s)
  const tc = cf / FPS;

  // ── camera: slow pan → push-in on the raised palm → impact shake → slow drift back
  const push = track(f, [110, 200], [0, 1]);
  const settle = track(f, [230, 540], [0, 1], OUT);
  const sh = sumShake(shake(f, BURST, 38, 30), shake(f, BURST + 6, 14, 40));
  const cam: Cam = {
    x: track(f, [0, 110], [-150, 0]) + push * 170 - settle * 40 + sh.x,
    y: push * -40 + settle * 10 + sh.y,
    zoom: 1.02 + track(f, [0, 110], [0, 0.05]) + push * 0.5 - settle * 0.1 + Math.max(0, 1 - Math.abs(f - BURST) / 8) * 0.06,
    rot: track(f, [0, 200, 540], [-0.6, 0.4, -0.3]) + sh.r,
  };
  const dof = push * 4; // background goes softer as we push in (depth of field)

  const pose = renPose(cf);
  const hand = renHand(pose, 'N');
  const handW = {x: REN_X + hand.x, y: REN_Y + hand.y - 18};
  const handS = project(cam, handW.x, handW.y);

  const ignite = springStep(f, 150, 16, 0.22); // flame pops in with overshoot
  const flameS = f < 150 ? 0 : Math.max(0, ignite) * 0.45 + ramp(f, BURST - 2, BURST + 8, OUT) * 0.55 - settle * 0.1;
  const burst = Math.max(0, 1 - Math.abs(f - BURST - 3) / 22);
  const windAmt = 1 + ramp(f, BURST, BURST + 6) * 1.6 - settle * 0.9;
  const flash = f >= BURST && f < BURST + 3 ? 0.9 - (f - BURST) * 0.25 : 0;

  const line = LINES.find((l) => f >= l.from - 3 && f < l.to + 12);
  const sub = line ? {text: line.text, a: Math.min(ramp(f, line.from - 3, line.from + 3), 1 - ramp(f, line.to + 6, line.to + 12)), who: line.speaker} : {text: '', a: 0, who: ''};

  return (
    <AbsoluteFill style={{background: '#04050c', overflow: 'hidden'}}>
      <CameraProvider value={cam}>
        <Layer depth={0.04}>
          <Sky t={t} moonHot={burst} />
        </Layer>
        <Layer depth={0.04}>
          <GodRays x={1320} y={250} t={t} power={0.8} />
        </Layer>
        <Layer depth={0.14} blur={1 + dof * 0.8}>
          <Mountains tone="far" t={t} />
        </Layer>
        <Layer depth={0.28} blur={0.6 + dof * 0.6}>
          <Mountains tone="mid" t={t} />
        </Layer>
        <Layer depth={0.45} blur={0.8 + dof * 0.5}>
          <LampHall t={t} glow={1 + burst * 0.6} />
        </Layer>
        {/* atmospheric depth instead of per-frame blur */}
        <Haze amount={0.05 + dof * 0.035} />
        <Layer depth={0.62} blur={dof * 0.3}>
          <Particles t={t} kind="fireflies" count={26} seed={4} area={[-100, 380, 2100, 420]} />
        </Layer>
        <Layer depth={1}>
          <Cliff t={tc} rim={flameS * 0.8} />
        </Layer>
        <Layer depth={1}>
          <svg width="100%" height="100%" viewBox="0 0 1920 1080" style={{overflow: 'visible'}}>
            {/* qi aura behind Ren when the flame bursts */}
            <defs>
              <radialGradient id="auraG">
                <stop offset="0%" stopColor="#ffb347" stopOpacity={0.55} />
                <stop offset="55%" stopColor="#ff9a2e" stopOpacity={0.18} />
                <stop offset="100%" stopColor="#ff9a2e" stopOpacity={0} />
              </radialGradient>
            </defs>
            {flameS > 0.3 && (
              <ellipse cx={REN_X + 10} cy={REN_Y - 330} rx={300} ry={420} fill="url(#auraG)" opacity={(flameS - 0.3) * 1.2} />
            )}
            <Ren pose={pose} t={tc} x={REN_X} y={REN_Y} windAmt={windAmt} />
            <QiFlame x={handW.x} y={handW.y} s={flameS} t={t} power={1 + burst * 0.6} />
          </svg>
        </Layer>
        <Layer depth={1}>
          <Particles t={(f - BURST) / FPS} kind="sparks" count={70} seed={9} origin={handW} />
        </Layer>
        <Layer depth={1}>
          <Particles t={t} kind="embers" count={f > BURST ? 60 : 18} seed={2} area={[700, 300, 900, 700]} power={0.6 + flameS * 0.6} />
        </Layer>
        <Layer depth={1.35}>
          <Particles t={t} kind="petals" count={22} seed={5} />
        </Layer>
        <Layer depth={1.7} blur={9}>
          <Foreground t={t} />
        </Layer>
      </CameraProvider>

      {/* screen-space effects */}
      <SpeedLines cx={handS.x} cy={handS.y} f={f} amount={ramp(f, BURST, BURST + 2) * (1 - ramp(f, BURST + 18, BURST + 40))} inner={220} />
      <DashLines f={f} amount={ramp(f, 112, 124) * (1 - ramp(f, 140, 160)) * 0.5} dir={1} />
      <LensFlare x={handS.x} y={handS.y} power={flameS * 0.5 + burst * 0.8} t={t} />
      <Flash amount={flash} />
      <FilmLook f={f} />
      <Letterbox amount={1} />
      <Subtitle text={sub.text} speaker={sub.who} opacity={sub.a} bottom={150} />
      <AbsoluteFill style={{background: '#000', opacity: ramp(f, 520, 540) + (1 - ramp(f, 0, 12))}} />
      <Audio src={staticFile('test/mix.wav')} />
    </AbsoluteFill>
  );
};
