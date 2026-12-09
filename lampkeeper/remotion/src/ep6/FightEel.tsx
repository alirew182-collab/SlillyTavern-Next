import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {Cam, CameraProvider, Layer} from '../lib/Camera';
import {BACK, EASE, FPS, IN, onTwos, OUT, ramp, shake, sumShake, track} from '../lib/anim';
import {Cliff, Foreground, Haze, LampHall, Mountains, Sky} from '../bg/Night';
import {Ren, REN_IDLE, RenPose, renHand} from '../chars/Ren';
import {Eel, EEL_IDLE, EelPose, eelHand} from '../chars/Eel';
import {DashLines, Flash, GodRays, LensFlare, Particles, QiFlame, SpeedLines} from '../fx/Fx';
import {Crack, Debris, Droplets, Shockwave, WaterWhip, whipPoints} from '../fx/Combat';

/**
 * Fight: Ren vs the Eel on the Moonwell cliff (360 frames = 6 s @60).
 *  0–44   Lash 1 (Black Undertow) — Ren vanishes with Wick Step, the whip splits the rock
 * 90–130  Lash 2, horizontal — Ren ducks under it and lights Kindle in his palm
 * 130–200 slow motion: the whip's "wick point" shows; Ren reaches for it
 * 200     SNUFF — impact frame; the whip freezes and bursts into black water + silver
 * 250–280 Ren closes the distance; Kindle palm to the chest → shockwave
 * 280–360 the Eel is thrown down the ledge, kneels
 */
export const FIGHT_FRAMES = 360;
const GY = 890;
const T_LASH1 = 20;
const T_HIT1 = 44;
const T_LASH2 = 95;
const T_SLOW = 130;
const T_SNUFF = 200;
const T_DASH2 = 250;
const T_PALM = 280;

const project = (cam: Cam, x: number, y: number, d = 1) => {
  const s = 1 + (cam.zoom - 1) * d;
  return {x: 960 + (x - 960 - cam.x * d) * s, y: 540 + (y - 540 - cam.y * d) * s};
};

const renX = (f: number) => track(f, [0, 34, 42, 70, T_DASH2, T_PALM - 4, 360], [640, 640, 860, 900, 900, 1235, 1250], EASE);

const renPose = (f: number): RenPose => {
  const dash1 = ramp(f, 32, 42, OUT) * (1 - ramp(f, 46, 70));
  const duck = ramp(f, 100, 112, OUT) * (1 - ramp(f, T_SLOW + 10, 190));
  const reach = ramp(f, T_SLOW + 10, 196, EASE) * (1 - ramp(f, 236, 250));
  const dash2 = ramp(f, T_DASH2, T_DASH2 + 10, OUT);
  const strike = ramp(f, T_PALM - 10, T_PALM, IN) * (1 - ramp(f, 320, 360));
  return {
    ...REN_IDLE,
    lean: 4 + dash1 * 26 - duck * 2 + dash2 * 22 - strike * 8,
    crouch: 0.15 + dash1 * 0.3 + duck * 0.85 + dash2 * 0.25 - strike * 0.2,
    headTilt: -duck * 6 + reach * 4,
    look: 0.9,
    armN: [10 + dash1 * -30 + duck * 40 + reach * 52 + dash2 * -20 + strike * 70, 10 + duck * 50 - reach * 40 + strike * -10],
    armF: [-6 + dash1 * -40 + duck * -20 + dash2 * -40 - strike * 10, 20 + dash1 * 30 + dash2 * 40],
    handN: f >= T_SNUFF - 4 && f < 240 ? 'pinch' : duck > 0.4 || strike > 0.3 ? 'palm' : 'relaxed',
    handF: dash1 > 0.3 || dash2 > 0.3 ? 'fist' : 'relaxed',
    brow: -0.9,
    eyeGlow: 0.4 + ramp(f, T_SLOW, T_SLOW + 20) * 0.6,
    narrow: 0.3,
    mouth: f >= T_SNUFF - 22 && f < T_SNUFF - 2 ? 0.55 : 0,
  };
};

const eelX = (f: number) => track(f, [0, T_PALM, T_PALM + 30, 340], [1380, 1380, 1600, 1620], OUT);
const eelPose = (f: number): EelPose => {
  const coil1 = ramp(f, 0, T_LASH1, EASE) * (1 - ramp(f, T_LASH1, T_LASH1 + 8));
  const lash1 = ramp(f, T_LASH1, T_LASH1 + 10, OUT) * (1 - ramp(f, 60, 80));
  const coil2 = ramp(f, 78, T_LASH2, EASE) * (1 - ramp(f, T_LASH2, T_LASH2 + 6));
  const lash2 = ramp(f, T_LASH2, T_LASH2 + 12, OUT) * (1 - ramp(f, T_SNUFF + 10, 240));
  const stagger = ramp(f, T_SNUFF, T_SNUFF + 12) * (1 - ramp(f, T_PALM - 6, T_PALM));
  const hit = ramp(f, T_PALM, T_PALM + 8, OUT);
  const kneel = ramp(f, 316, 340, BACK);
  return {
    ...EEL_IDLE,
    lean: 10 + coil1 * -12 + lash1 * 18 + coil2 * -10 + lash2 * 12 - stagger * 16 - hit * 34 + kneel * 30,
    crouch: 0.45 + coil1 * 0.2 + lash1 * 0.1 - hit * 0.3,
    kneel,
    head: -4 + hit * 20 - kneel * 14,
    armF: [40 + coil1 * -90 + lash1 * 70 + coil2 * -80 + lash2 * 52 - stagger * 60 - hit * 80 + kneel * 60, 30 + coil1 * 60 - lash1 * 30 + coil2 * 50 - lash2 * 30],
    armB: [-20 + coil1 * -20 + lash1 * -40 - hit * 60, 40],
    maskCrack: ramp(f, T_PALM, T_PALM + 4),
    eyeGlow: 0.8 + lash1 * 0.2,
  };
};

export const FightEel: React.FC<{showUI?: boolean}> = () => {
  const f = useCurrentFrame();
  const cf = onTwos(f);
  // time dilation: 130–200 plays at ~0.3 speed for the FX (whip wave, sparks)
  const slow = (x: number) => (x < T_SLOW ? x : x < T_SNUFF ? T_SLOW + (x - T_SLOW) * 0.3 : T_SLOW + (T_SNUFF - T_SLOW) * 0.3 + (x - T_SNUFF));
  const t = slow(f) / FPS;
  const tc = slow(cf) / FPS;

  const sh = sumShake(shake(f, T_HIT1, 34, 26), shake(f, T_SNUFF, 26, 20), shake(f, T_PALM, 60, 40), shake(f, T_PALM + 8, 20, 50));
  const punch = Math.max(0, 1 - Math.abs(f - T_PALM) / 10) * 0.12 + Math.max(0, 1 - Math.abs(f - T_SNUFF) / 8) * 0.08;
  const cam: Cam = {
    x: track(f, [0, 36, 60, T_SLOW, 196, 240, T_DASH2, T_PALM, 360], [60, 60, 180, 170, 90, 140, 160, 300, 420]) + sh.x,
    y: track(f, [0, T_SLOW, 196, 240, 360], [-10, -30, -100, -40, -20]) + sh.y,
    zoom: track(f, [0, 36, 60, T_SLOW, 196, 240, T_PALM, 360], [1.0, 1.02, 1.12, 1.15, 1.62, 1.18, 1.3, 1.12]) + punch,
    rot: track(f, [0, 60, 200, 280, 360], [-2.5, 1.5, -1, 2, 0.5]) + sh.r,
  };
  const dof = (cam.zoom - 1) * 6;

  const rp = renPose(cf);
  const rx = renX(cf);
  const ep = eelPose(cf);
  const ex = eelX(cf);
  const rh = renHand(rp, 'N');
  const rHand = {x: rx + rh.x, y: GY + rh.y - 14};
  const eh = eelHand(ep, 'F');
  const eHand = {x: ex + eh.x, y: GY + eh.y + 40};

  // whip 1: toward Ren, then into the rock where he stood
  let whip: {x: number; y: number}[] = [];
  let whipFrozen = 0;
  const w1 = f >= T_LASH1 && f < 76 ? ramp(f, T_LASH1, T_HIT1, IN) * (1 - ramp(f, 56, 76, IN)) : 0;
  if (w1 > 0) whip = whipPoints(eHand, {x: 660, y: 880}, w1, t, 50, -220);
  // whip 2: horizontal sweep at chest height; freezes in slow-mo; Snuff breaks it
  const w2 = f >= T_LASH2 && f < T_SNUFF + 6 ? ramp(f, T_LASH2, T_LASH2 + 22, OUT) : 0;
  if (w2 > 0) {
    whipFrozen = ramp(f, T_SLOW, T_SLOW + 30);
    whip = whipPoints(eHand, {x: 600, y: 470}, w2, t, 70 * (1 - whipFrozen * 0.7), -60, 28, whipFrozen * 0.5);
  }
  const brokenWhip = whipPoints(eHand, {x: 600, y: 470}, 1, T_SNUFF / FPS, 21, -60, 28, 0.5);
  // the wick point = the point of the whip closest to Ren's reaching hand
  let wickIdx = -1;
  if (whip.length && f >= T_SLOW + 20) {
    let best = 1e9;
    whip.forEach((p, i) => {
      const d = Math.hypot(p.x - rHand.x, p.y - rHand.y);
      if (d < best) {
        best = d;
        wickIdx = i;
      }
    });
  }
  const wick = ramp(f, T_SLOW + 20, T_SLOW + 40);

  const flameS = track(f, [118, 132, T_SNUFF - 4, T_SNUFF + 30, T_DASH2, T_PALM, T_PALM + 30, 360], [0, 0.55, 0.55, 0.3, 0.6, 1.1, 0.5, 0.3]);
  const palm = {x: rHand.x + 20, y: rHand.y};
  const ageHit1 = (f - T_HIT1) / FPS;
  const agePalm = (f - T_PALM) / FPS;
  const ageSnuff = (f - T_SNUFF) / FPS;

  // impact frames: black/white inverted for a few frames at Snuff and the palm strike
  const impactFrame = (f >= T_SNUFF && f < T_SNUFF + 5) || (f >= T_PALM + 2 && f < T_PALM + 7);
  const flash = f >= T_PALM && f < T_PALM + 2 ? 1 : f >= T_HIT1 && f < T_HIT1 + 2 ? 0.5 : 0;

  const ghosts = [6, 12, 18].map((k) => ({x: renX(onTwos(Math.max(0, cf - k))), o: 0.35 - k * 0.015}));
  const dashing = (cf >= 34 && cf < 50) || (cf >= T_DASH2 && cf < T_PALM);

  const rS = project(cam, rHand.x, rHand.y);
  const wickS = wickIdx >= 0 ? project(cam, whip[wickIdx].x, whip[wickIdx].y) : rS;

  return (
    <AbsoluteFill style={{background: '#04050c', overflow: 'hidden', filter: impactFrame ? 'grayscale(1) invert(1) contrast(3.2) brightness(1.1)' : undefined}}>
      <CameraProvider value={cam}>
        <Layer depth={0.04}>
          <Sky t={t} moonHot={ramp(f, T_PALM, T_PALM + 4) * (1 - ramp(f, T_PALM + 4, T_PALM + 40))} />
        </Layer>
        <Layer depth={0.04}>
          <GodRays x={1320} y={250} t={t} power={0.6} />
        </Layer>
        <Layer depth={0.14} blur={1 + dof * 0.6}>
          <Mountains tone="far" t={t} />
        </Layer>
        <Layer depth={0.28} blur={0.6 + dof * 0.5}>
          <Mountains tone="mid" t={t} />
        </Layer>
        <Layer depth={0.45} blur={0.8 + dof * 0.4}>
          <LampHall t={t} x={320} />
        </Layer>
        {/* atmospheric depth instead of per-frame blur */}
        <Haze amount={0.05 + dof * 0.035} />
        <Layer depth={1}>
          <Cliff t={tc} rim={flameS * 0.5} />
        </Layer>
        <Layer depth={1}>
          <svg width="100%" height="100%" viewBox="0 0 1920 1080" style={{overflow: 'visible'}}>
            <Crack x={660} y={884} k={ramp(f, T_HIT1, T_HIT1 + 6, OUT)} />
            {dashing &&
              ghosts.map((g, i) => (
                <g key={i} opacity={g.o} style={{mixBlendMode: 'screen'}}>
                  <Ren pose={rp} t={tc} x={g.x} y={GY} windAmt={2} />
                </g>
              ))}
            <Eel pose={ep} t={tc} x={ex} y={GY} />
            <Ren pose={rp} t={tc} x={rx} y={GY} windAmt={1.4 + (dashing ? 1.5 : 0)} />
            <WaterWhip pts={whip} t={t} wick={wickIdx >= 0 ? wick : 0} frozen={whipFrozen} />
            <Droplets pts={whipPoints(eHand, {x: 660, y: 880}, 1, T_HIT1 / FPS, 50, -220).slice(18)} age={ageHit1} seed={4} />
            <Droplets pts={brokenWhip} age={ageSnuff - 0.05} seed={8} />
            <Debris x={660} y={884} age={ageHit1} />
            <QiFlame x={palm.x} y={palm.y} s={flameS} t={t} power={1 + ramp(f, T_PALM - 4, T_PALM) * 0.8 * (1 - ramp(f, T_PALM, T_PALM + 30))} id="fqf" />
            <Shockwave x={rHand.x + 40} y={rHand.y} age={agePalm} size={1.1} squash={0.9} />
            <Shockwave x={wickIdx >= 0 ? whip[wickIdx].x : rHand.x} y={wickIdx >= 0 ? whip[wickIdx].y : rHand.y} age={ageSnuff} size={0.5} color="#cfe0ff" squash={1} />
          </svg>
        </Layer>
        <Layer depth={1}>
          <Particles t={agePalm} kind="sparks" count={90} seed={11} origin={{x: rHand.x + 40, y: rHand.y}} />
        </Layer>
        <Layer depth={1}>
          <Particles t={ageSnuff} kind="sparks" count={40} seed={3} origin={wickIdx >= 0 ? whip[wickIdx] : rHand} />
        </Layer>
        <Layer depth={1}>
          <Particles t={t} kind="embers" count={30} seed={6} area={[500, 300, 1200, 700]} power={0.5 + flameS * 0.5} />
        </Layer>
        <Layer depth={1.7} blur={10}>
          <Foreground t={t} side="right" />
        </Layer>
      </CameraProvider>
      <DashLines f={f} amount={dashing ? 0.8 : 0} dir={1} />
      <SpeedLines cx={wickS.x} cy={wickS.y} f={f} amount={ramp(f, T_SLOW + 30, T_SLOW + 50) * (1 - ramp(f, T_SNUFF + 6, T_SNUFF + 20)) * 0.7} inner={260} />
      <SpeedLines cx={rS.x} cy={rS.y} f={f} amount={ramp(f, T_PALM, T_PALM + 2) * (1 - ramp(f, T_PALM + 16, T_PALM + 40))} inner={180} />
      <LensFlare x={rS.x} y={rS.y} power={flameS * 0.35 + Math.max(0, 1 - Math.abs(f - T_PALM - 2) / 20) * 0.9} t={t} />
      {/* slow-motion tint */}
      <AbsoluteFill style={{background: '#4a5cff', mixBlendMode: 'color', opacity: ramp(f, T_SLOW, T_SLOW + 20) * (1 - ramp(f, T_SNUFF, T_SNUFF + 4)) * 0.25}} />
      <Flash amount={flash} />
    </AbsoluteFill>
  );
};
