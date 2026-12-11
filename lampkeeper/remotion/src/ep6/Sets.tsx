import React from 'react';
import {Layer} from '../lib/Camera';
import {Cliff, Foreground, Haze, Mountains, Sky} from '../bg/Night';
import {ArenaGround, DaySky, NinePeaks, SkyLanterns, Stands, TOD, Tod, TodTint} from '../bg/Arena';
import {BalconyBack, CourtyardBack, CourtyardFloor, Railing} from '../bg/Courtyard';
import {GodRays, Particles} from '../fx/Fx';
import {CaveFloor, ChamberFloor, HallFloor, HallPillars, LampShelves, LeaderChamber, LowTideFlats, MoonwellFloor, MoonwellYard, NorthStairs, Rain, SacredWell, SandFloor, SeaCave, StairLanding} from '../bg/Moonwell';
import {P} from '../lib/palette';
import {GapFloor, GapVoid, Sanctuary, SanctuaryFloor} from '../bg/Seat';
import {ConclaveFloor, ConclaveHall, FreeRoads, RoadFloor} from '../bg/Conclave';
import {DuckPond, HeavenCourt, HeavenFloor, LedgerStacks, StacksFloor} from '../bg/Heaven';
import {BankFloor, DarkOverlay, DebtVault, GoldenLedgerHall, VaultFloor} from '../bg/Bank';
import {DrownedCourt, FerryDeck, FerrySea, SeabedFloor, TideRoad, UnderwaterWash} from '../bg/Sea';

export type SetSpec = {kind: string; tod?: Tod; view?: string; lanterns?: boolean; thread?: boolean; threads?: boolean; after?: boolean; next?: string; rain?: boolean; well?: number; drowned?: number; seal?: boolean; out?: number; tide?: number; flood?: number; salt?: number; lit?: number; votes?: string; draped?: number; crate?: boolean; brush?: boolean; margin?: number; witnesses?: number; ducks?: boolean; lot?: number; bids?: number; ember?: number; dark?: number; light?: number; green?: number; chained?: number; low?: number; rows?: number};

const svg = (c: React.ReactNode) => (
  <svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" style={{overflow: 'visible'}}>
    {c}
  </svg>
);

/** Heaven's Lantern lowering a white thread onto a palm (the harvest). k = how far down it has come, cut = snapped. */
export const MoonThread: React.FC<{t: number; x: number; y: number; k: number; cut?: number}> = ({t, x, y, k, cut = 0}) => {
  if (k <= 0) return null;
  const top = -900;
  const len = (y - top) * k;
  const snap = cut > 0 ? Math.min(1, cut) : 0;
  const w = 6 + Math.sin(t * 7) * 1.5;
  return svg(
    <>
      <defs>
        <linearGradient id="thrG" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#ffffff" stopOpacity={0.9} />
          <stop offset="100%" stopColor="#dfe8ff" stopOpacity={0.95} />
        </linearGradient>
      </defs>
      {snap === 0 ? (
        <>
          <rect x={x - 40} y={top} width={80} height={len} fill="#cfe0ff" opacity={0.12} />
          <rect x={x - w / 2} y={top} width={w} height={len} fill="url(#thrG)" />
          {Array.from({length: 14}, (_, i) => {
            const yy = top + ((t * 260 + i * 140) % Math.max(1, len));
            return <circle key={i} cx={x + Math.sin(i * 3 + t * 4) * 10} cy={yy} r={4} fill="#ffffff" opacity={0.8} />;
          })}
          <circle cx={x} cy={top + len} r={60 + Math.sin(t * 6) * 8} fill="#eef4ff" opacity={0.3} />
        </>
      ) : (
        <>
          <rect x={x - w / 2} y={top - snap * 900} width={w} height={len * 0.5} fill="url(#thrG)" opacity={1 - snap} />
          <rect x={x - w / 2} y={top + len * 0.55 + snap * 300} width={w} height={len * 0.45 * (1 - snap)} fill="url(#thrG)" opacity={1 - snap} />
        </>
      )}
    </>,
  );
};

/** All background planes of a set (rendered inside a CameraProvider). */
/** Ep7 finale: three thousand household threads coming down over the stands (k grows over the scene; cut snaps them all). */
const THREAD_X = [-420, -120, 180, 470, 1480, 1760, 2050, 2340];
export const MassThreads: React.FC<{t: number; cut: number}> = ({t, cut}) => (
  <>
    {THREAD_X.map((x, i) => (
      <div key={i} style={{position: 'absolute', inset: 0}}>
        <MoonThread t={t + i * 0.7} x={x} y={560 + (i % 3) * 40} k={Math.min(1, Math.max(0, (t - 0.4 - (i % 4) * 0.35) / 3.5))} cut={cut} />
      </div>
    ))}
  </>
);

export const SetBack: React.FC<{set: SetSpec; t: number; tc: number; rise?: number; drain?: number; crack?: number; cut?: number}> = ({set, t, tc, rise = 0, drain = 0, crack = 0, cut = 0}) => {
  const tod: Tod = set.tod ?? 'night';
  if (set.kind === 'cliff')
    return (
      <>
        <Layer depth={0.04}>
          <Sky t={t} />
        </Layer>
        <Layer depth={0.04}>
          <GodRays x={1320} y={250} t={t} power={0.6} />
        </Layer>
        <Layer depth={0.14}>
          <Mountains tone="far" t={t} />
        </Layer>
        <Layer depth={0.28}>
          <Mountains tone="mid" t={t} />
        </Layer>
        <Haze amount={0.05} />
        <Layer depth={0.62}>
          <Particles t={t} kind="fireflies" count={22} seed={4} area={[-100, 380, 2100, 420]} />
        </Layer>
        <Layer depth={1}>
          <Cliff t={tc} />
        </Layer>
      </>
    );
  if (set.kind === 'courtyard') {
    const balcony = set.view === 'balcony';
    return (
      <>
        <Layer depth={0.04}>
          <Sky t={t} moonX={balcony ? 1500 : 1240} moonY={200} moonR={120} />
        </Layer>
        <Layer depth={0.15}>
          <Mountains tone="far" t={t} />
        </Layer>
        {balcony ? (
          <>
            <Layer depth={0.3}>
              <NinePeaks t={t} tod="night" tone="mid" />
            </Layer>
            <Layer depth={0.45}>
              <BalconyBack t={t} />
            </Layer>
            <Haze amount={0.06} />
          </>
        ) : (
          <>
            <Layer depth={0.55}>
              <CourtyardBack t={t} />
            </Layer>
            <Layer depth={1}>
              <CourtyardFloor t={t} />
            </Layer>
          </>
        )}
        <Layer depth={0.7}>
          <Particles t={t} kind="petals" count={14} seed={8} />
        </Layer>
      </>
    );
  }
  if (set.kind === 'endcard') return null;
  if (set.kind === 'conclave') {
    const night = tod === 'night' || tod === 'dusk';
    if (set.view === 'road')
      return (
        <>
          <Layer depth={0.03}>{night ? <Sky t={t} moonX={1300} moonY={180} moonR={100} /> : <DaySky t={t} tod={tod} />}</Layer>
          <Layer depth={0.12}>{night ? <Mountains tone="far" t={t} /> : <NinePeaks t={t} tod={tod} tone="far" />}</Layer>
          <Haze amount={0.05} color={TOD[tod].mist} />
          <Layer depth={0.55}>
            <FreeRoads t={t} night={night} />
          </Layer>
          <Layer depth={1}>
            <RoadFloor t={tc} />
          </Layer>
        </>
      );
    return (
      <>
        <Layer depth={0.5}>
          <ConclaveHall t={t} night={tod === 'night'} votes={set.votes} flood={set.flood ?? 0} draped={set.draped ?? -1} crate={set.crate} />
        </Layer>
        <Layer depth={1}>
          <ConclaveFloor t={tc} flood={set.flood ?? 0} night={tod === 'night'} />
        </Layer>
      </>
    );
  }
  if (set.kind === 'sea') {
    if (set.view === 'ferry')
      return (
        <>
          <Layer depth={0.2}>
            <FerrySea t={t} />
          </Layer>
          <Layer depth={1}>
            <FerryDeck t={tc} />
          </Layer>
        </>
      );
    if (set.view === 'road')
      return (
        <>
          <Layer depth={0.45}>
            <TideRoad t={t} low={set.low ?? 1} />
          </Layer>
          <Layer depth={1}>
            <SeabedFloor t={tc} />
          </Layer>
        </>
      );
    return (
      <>
        <Layer depth={0.5}>
          <DrownedCourt t={t} green={set.green ?? 0} lit={set.lit ?? 0} rows={set.rows ?? 1} chained={set.chained ?? 1} />
        </Layer>
        <Layer depth={1}>
          <SeabedFloor t={tc} green={set.green ?? 0} />
        </Layer>
      </>
    );
  }
  if (set.kind === 'bank') {
    if (set.view === 'vault')
      return (
        <>
          <Layer depth={0.5}>
            <DebtVault t={t} flood={set.flood ?? 0} ember={set.ember ?? 0} />
          </Layer>
          <Layer depth={1}>
            <VaultFloor t={tc} flood={set.flood ?? 0} />
          </Layer>
        </>
      );
    return (
      <>
        <Layer depth={0.5}>
          <GoldenLedgerHall t={t} night={tod === 'night'} lot={set.lot ?? 0} bids={set.bids ?? 0} flood={set.flood ?? 0} />
        </Layer>
        <Layer depth={1}>
          <BankFloor t={tc} flood={set.flood ?? 0} />
        </Layer>
      </>
    );
  }
  if (set.kind === 'heaven') {
    if (set.view === 'stacks')
      return (
        <>
          <Layer depth={0.5}>
            <LedgerStacks t={t} />
          </Layer>
          <Layer depth={1}>
            <StacksFloor t={tc} />
          </Layer>
        </>
      );
    return (
      <>
        <Layer depth={0.5}>
          <HeavenCourt t={t} brush={set.brush} margin={set.margin ?? 0} witnesses={set.witnesses ?? 0} flood={set.flood ?? 0} />
        </Layer>
        <Layer depth={1}>
          <HeavenFloor t={tc} flood={set.flood ?? 0} />
        </Layer>
      </>
    );
  }
  if (set.kind === 'seat') {
    if (set.view === 'sanctuary')
      return (
        <>
          <Layer depth={0.5}>
            <Sanctuary t={t} lit={set.lit ?? 1} />
          </Layer>
          <Layer depth={1}>
            <SanctuaryFloor t={tc} />
          </Layer>
        </>
      );
    return (
      <>
        <Layer depth={0.45}>
          <GapVoid t={t} lit={set.lit ?? 0} />
        </Layer>
        <Layer depth={1}>
          <GapFloor t={tc} />
        </Layer>
      </>
    );
  }
  if (set.kind === 'lowtide') {
    const night = tod === 'night' || tod === 'dusk';
    if (set.view === 'cave')
      return (
        <>
          <Layer depth={0.5}>
            <SeaCave t={t} glow={1 + (set.flood ?? 0)} />
          </Layer>
          <Layer depth={1}>
            <CaveFloor t={tc} flood={set.flood ?? 0} />
          </Layer>
        </>
      );
    return (
      <>
        <Layer depth={0.03}>{night ? <Sky t={t} moonX={1240} moonY={190} moonR={110} /> : <DaySky t={t} tod={tod} />}</Layer>
        <Layer depth={0.12}>{night ? <Mountains tone="far" t={t} /> : <NinePeaks t={t} tod={tod} tone="far" />}</Layer>
        <Haze amount={0.06} color={TOD[tod].mist} />
        <Layer depth={0.5}>
          <LowTideFlats t={t} tod={tod} tide={set.tide ?? 0} />
        </Layer>
        {set.rain && (
          <Layer depth={0.7}>
            <Rain t={t} power={0.7} />
          </Layer>
        )}
        <Layer depth={1}>
          <SandFloor t={tc} tod={tod} tide={set.tide ?? 0} />
        </Layer>
      </>
    );
  }
  if (set.kind === 'moonwell') {
    const night = tod === 'night';
    if (set.view === 'chamber')
      return (
        <>
          <Layer depth={0.55}>
            <LeaderChamber t={t} salt={set.salt ?? 1} />
          </Layer>
          <Layer depth={1}>
            <ChamberFloor t={tc} />
          </Layer>
        </>
      );
    if (set.view === 'hall')
      return (
        <>
          <Layer depth={0.55}>
            <LampShelves t={t} out={set.out ?? 0} />
          </Layer>
          <Layer depth={1}>
            <HallFloor t={t} />
          </Layer>
        </>
      );
    const wet = set.rain ? 1 : 0;
    return (
      <>
        <Layer depth={0.03}>{night ? <Sky t={t} moonX={1300} moonY={200} moonR={120} /> : <DaySky t={t} tod={tod} />}</Layer>
        <Layer depth={0.12}>{night ? <Mountains tone="far" t={t} /> : <NinePeaks t={t} tod={tod} tone="far" />}</Layer>
        <Layer depth={0.22}>{night ? <Mountains tone="mid" t={t} /> : <NinePeaks t={t} tod={tod} tone="mid" />}</Layer>
        <Haze amount={night ? 0.05 : 0.06} color={TOD[tod].mist} />
        {set.view === 'stairs' ? (
          <>
            <Layer depth={0.4}>
              <NorthStairs t={t} tod={tod} />
            </Layer>
            {set.rain && (
              <Layer depth={0.7}>
                <Rain t={t} power={0.8} />
              </Layer>
            )}
            <Layer depth={1}>
              <StairLanding t={tc} tod={tod} wet={wet} />
            </Layer>
          </>
        ) : (
          <>
            <Layer depth={0.55}>
              <MoonwellYard t={t} tod={tod} seal={set.seal} />
            </Layer>
            {set.threads && (
              <Layer depth={0.6}>
                <MassThreads t={t} cut={0} />
              </Layer>
            )}
            {set.rain && (
              <Layer depth={0.7}>
                <Rain t={t} power={0.8} />
              </Layer>
            )}
            <Layer depth={1}>
              <MoonwellFloor t={tc} tod={tod} wet={wet} />
            </Layer>
            <Layer depth={1}>
              {svg(
                <>
                  <SacredWell t={t} tod={tod} rise={set.well ?? 0} drowned={set.drowned ?? 0} />
                  {set.ducks && <DuckPond t={t} />}
                </>,
              )}
            </Layer>
          </>
        )}
        {(tod === 'day' || tod === 'noon' || tod === 'morning') && (
          <Layer depth={0.04}>
            <GodRays x={1450} y={150} t={t} power={0.3} color="#fff6d8" />
          </Layer>
        )}
        {night && !set.rain && (
          <Layer depth={0.7}>
            <Particles t={t} kind="fireflies" count={14} seed={5} area={[-100, 380, 2100, 420]} />
          </Layer>
        )}
      </>
    );
  }
  // arena
  const night = tod === 'night';
  return (
    <>
      <Layer depth={0.03}>{night ? <Sky t={t} moonX={1240} moonY={230} moonR={set.thread ? 170 : 140} moonHot={set.thread ? 0.5 : 0} /> : <DaySky t={t} tod={tod} />}</Layer>
      {set.lanterns && (
        <Layer depth={0.08}>
          <SkyLanterns t={t} rise={rise} count={110} drain={drain} />
        </Layer>
      )}
      <Layer depth={0.12}>
        <NinePeaks t={t} tod={tod} tone="far" />
      </Layer>
      <Layer depth={0.24}>
        <NinePeaks t={t} tod={tod} tone="mid" />
      </Layer>
      <Haze amount={night ? 0.04 : 0.06} color={TOD[tod].mist} />
      {set.view !== 'plaza' && set.view !== 'desk' && (
        <Layer depth={0.5}>
          <Stands t={t} tod={tod} crowd={set.view === 'ring' ? 1 : 0.4} lanterns={night || tod === 'dusk'} />
        </Layer>
      )}
      {set.threads && (
        <Layer depth={0.55}>
          <MassThreads t={t} cut={cut} />
        </Layer>
      )}
      {set.lanterns && (
        <Layer depth={0.6}>
          <SkyLanterns t={t + 7} rise={rise} count={36} drain={drain} />
        </Layer>
      )}
      <Layer depth={1}>
        <ArenaGround t={tc} tod={tod} view={set.view ?? 'ring'} crack={crack} />
      </Layer>
      {tod === 'dusk' && (
        <Layer depth={0.7}>
          <Particles t={t} kind="petals" count={16} seed={3} />
        </Layer>
      )}
      {(tod === 'day' || tod === 'noon' || tod === 'morning') && (
        <Layer depth={0.04}>
          <GodRays x={1450} y={150} t={t} power={0.35} color="#fff6d8" />
        </Layer>
      )}
    </>
  );
};

/** Planes in front of the action (desk, railing, out-of-focus sprites, lanterns near camera) + colour grade. */
export const SetFront: React.FC<{set: SetSpec; t: number; rise?: number; drain?: number; deskX?: number}> = ({set, t, rise = 0, drain = 0, deskX = 1180}) => {
  const tod: Tod = set.tod ?? 'night';
  return (
    <>
      {set.view === 'desk' && (
        <Layer depth={1}>
          {svg(
            <g transform={`translate(${deskX},900)`}>
              <rect x={-230} y={-210} width={460} height={210} fill="#5a3418" stroke={P.line} strokeWidth={4} />
              <rect x={-250} y={-226} width={500} height={24} fill="#7a4a24" stroke={P.line} strokeWidth={4} />
              <rect x={-200} y={-180} width={400} height={150} fill="#4a2a12" opacity={0.6} />
              <circle cx={0} cy={-104} r={44} fill="#e0b24a" stroke={P.line} strokeWidth={3} />
              <text x={0} y={-92} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={34} fill="#5a3418">
                ¥
              </text>
              {/* the ledger, abacus, ink stone */}
              <rect x={-170} y={-250} width={150} height={26} fill="#f3ead2" stroke={P.line} strokeWidth={2.5} />
              <rect x={60} y={-252} width={130} height={30} fill="#3a2410" stroke={P.line} strokeWidth={2.5} />
              {Array.from({length: 7}, (_, i) => (
                <circle key={i} cx={74 + i * 17} cy={-237} r={6} fill="#c8932c" />
              ))}
            </g>,
          )}
        </Layer>
      )}
      {set.kind === 'courtyard' && set.view === 'balcony' && (
        <Layer depth={1.15}>
          <Railing />
        </Layer>
      )}
      {set.lanterns && (
        <Layer depth={1.5}>
          <SkyLanterns t={t + 13} rise={rise} count={8} near drain={drain} />
        </Layer>
      )}
      {set.kind === 'moonwell' && set.view === 'hall' && (
        <Layer depth={1.3}>
          <HallPillars />
        </Layer>
      )}
      {set.rain && (
        <Layer depth={1.6}>
          <Rain t={t + 3} near />
        </Layer>
      )}
      {set.kind === 'cliff' && (
        <Layer depth={1.7}>
          <Foreground t={t} />
        </Layer>
      )}
      {set.kind === 'arena' && tod !== 'night' && set.view === 'ring' && (
        <Layer depth={1.4}>
          <Particles t={t} kind={tod === 'dusk' ? 'petals' : 'embers'} count={tod === 'dusk' ? 14 : 6} seed={11} power={0.5} />
        </Layer>
      )}
      {set.kind === 'sea' && set.view !== 'ferry' && <UnderwaterWash t={t} green={set.green ?? 0} />}
      {(set.dark ?? 0) > 0 && <DarkOverlay dark={set.dark ?? 0} light={set.light ?? 1} c={(set.ember ?? 0) > 0 ? '#ff6a7a' : '#ffd08a'} t={t} />}
      <TodTint tod={tod} />
    </>
  );
};
