import React from 'react';
import {P} from '../lib/palette';
import {rand} from '../lib/anim';

/** Ep14 sets: the Golden Ledger (the Murim's bank, where Heaven sells the debts it can't collect) — its auction hall,
 *  and its vault under the sea wall, which floods at high tide. */
const svg = (c: React.ReactNode) => (
  <svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" style={{overflow: 'visible'}}>
    {c}
  </svg>
);

const Abacus: React.FC<{x: number; y: number; w: number; t: number; rows?: number}> = ({x, y, w, t, rows = 7}) => (
  <g transform={`translate(${x},${y})`}>
    <rect x={-w / 2} y={-14} width={w} height={rows * 34 + 28} fill="#5a3418" stroke={P.line} strokeWidth={5} />
    <rect x={-w / 2 + 12} y={0} width={w - 24} height={rows * 34} fill="#2a1a0e" />
    <rect x={-w / 2 + 12} y={70} width={w - 24} height={8} fill="#7a4a24" />
    {Array.from({length: rows}, (_, r) => (
      <g key={r}>
        <line x1={-w / 2 + 12} y1={17 + r * 34} x2={w / 2 - 12} y2={17 + r * 34} stroke="#8a6a3a" strokeWidth={2} opacity={0} />
      </g>
    ))}
    {Array.from({length: Math.floor((w - 40) / 46)}, (_, c) => {
      const cx = -w / 2 + 34 + c * 46;
      return (
        <g key={c}>
          <line x1={cx} y1={0} x2={cx} y2={rows * 34} stroke="#8a6a3a" strokeWidth={3} />
          {Array.from({length: 5}, (_, b) => {
            const up = rand(c * 7 + b + Math.floor(t * 0.5)) > 0.5;
            const by = b === 0 ? (up ? 22 : 50) : 96 + (b - 1) * 34 + (up ? -16 : 0);
            return <ellipse key={b} cx={cx} cy={by} rx={18} ry={11} fill={b === 0 ? '#e8c060' : '#c8932c'} stroke={P.line} strokeWidth={2} />;
          })}
        </g>
      );
    })}
  </g>
);

/** The auction hall: gold walls, a giant wall abacus, balconies of bidders' lanterns, the podium with Lot Nine on a
 *  stand. lot (0..1): the lot's paper glowing on its stand; bids: how many bidding lanterns are raised. */
export const GoldenLedgerHall: React.FC<{t: number; night?: boolean; lot?: number; bids?: number; flood?: number}> = ({t, night, lot = 0, bids = 0, flood = 0}) =>
  svg(
    <>
      <defs>
        <linearGradient id="glWall" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={night ? '#2a1a10' : '#4a2a14'} />
          <stop offset="60%" stopColor={night ? '#5a3818' : '#8a5a24'} />
          <stop offset="100%" stopColor={night ? '#3a2410' : '#6a4218'} />
        </linearGradient>
      </defs>
      <rect x={-700} y={0} width={3320} height={1080} fill="url(#glWall)" />
      {/* lattice panels */}
      {Array.from({length: 18}, (_, i) => (
        <g key={i} transform={`translate(${-640 + i * 190},120)`} opacity={0.5}>
          <rect x={0} y={0} width={160} height={520} fill="none" stroke="#c8932c" strokeWidth={4} />
          {Array.from({length: 6}, (_, k) => (
            <path key={k} d={`M0,${k * 86 + 40} L80,${k * 86} L160,${k * 86 + 40} L80,${k * 86 + 80} Z`} fill="none" stroke="#c8932c" strokeWidth={2.5} />
          ))}
        </g>
      ))}
      {/* the great wall abacus */}
      <Abacus x={960} y={130} w={760} t={t} />
      <text x={960} y={98} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={36} fill="#ffe0a0" letterSpacing={8}>THE GOLDEN LEDGER</text>
      {/* balconies with bidders' lanterns */}
      {[-1, 1].map((side) => (
        <g key={side}>
          <rect x={side < 0 ? -700 : 1500} y={420} width={1120} height={36} fill="#7a4a24" stroke={P.line} strokeWidth={4} />
          {Array.from({length: 7}, (_, i) => {
            const lx = side < 0 ? -560 + i * 150 : 1580 + i * 150;
            const up = i + (side > 0 ? 7 : 0) < bids;
            const ly = up ? 330 + Math.sin(t * 2 + i) * 5 : 380;
            return (
              <g key={i}>
                <path d={`M${lx},420 L${lx},${ly + 30}`} stroke="#2a1a0e" strokeWidth={4} />
                {up && <circle cx={lx} cy={ly} r={44} fill="#ffb84a" opacity={0.22} />}
                <ellipse cx={lx} cy={ly} rx={20} ry={26} fill={up ? '#ffb84a' : '#7a3a1a'} stroke={P.line} strokeWidth={3} />
                <text x={lx} y={ly + 8} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={20} fill="#3a1a08">{(i + (side > 0 ? 8 : 1))}</text>
              </g>
            );
          })}
        </g>
      ))}
      {/* the podium and the lot */}
      <g transform="translate(1500,0)">
        <path d="M-140,880 L-110,640 L110,640 L140,880 Z" fill="#6a3a18" stroke={P.line} strokeWidth={5} />
        <rect x={-160} y={620} width={320} height={30} fill="#c8932c" stroke={P.line} strokeWidth={4} />
        <text x={0} y={760} textAnchor="middle" fontFamily="LKCinzel" fontWeight={700} fontSize={30} fill="#e8c060">LOT IX</text>
        {lot > 0 && <circle cx={0} cy={540} r={120} fill="#6fe0d0" opacity={0.18 * lot + 0.05 * Math.sin(t * 3)} />}
        <path d="M-4,620 L-4,520 M4,620 L4,520" stroke="#c8932c" strokeWidth={5} />
        <g transform={`translate(0,${470 + Math.sin(t * 1.4) * 4})`} opacity={lot > 0 ? 1 : 0.4}>
          <rect x={-70} y={-60} width={140} height={110} fill="#efe4cc" stroke={P.line} strokeWidth={3} />
          <path d="M-50,-34 L50,-34 M-50,-14 L40,-14 M-50,6 L46,6" stroke="#8a7a5a" strokeWidth={3} />
          <circle cx={38} cy={30} r={14} fill="#c83a2a" />
          <circle cx={-34} cy={30} r={12} fill="#3fb8a8" opacity={lot} />
        </g>
      </g>
      {/* hanging gold lanterns */}
      {[220, 640, 1280].map((lx, i) => (
        <g key={lx}>
          <path d={`M${lx},0 L${lx},${150 + Math.sin(t + i) * 4}`} stroke="#2a1a0e" strokeWidth={3} />
          <circle cx={lx} cy={180} r={70} fill="#ffd08a" opacity={0.16} />
          <ellipse cx={lx} cy={180} rx={30} ry={36} fill="#e8c060" stroke={P.line} strokeWidth={3} />
        </g>
      ))}
      {flood > 0 && (
        <path d={`M-700,${880 - flood * 120} Q960,${860 - flood * 120 + Math.sin(t * 1.5) * 10} 2620,${880 - flood * 120} L2620,1080 L-700,1080 Z`} fill="#1e6a7a" opacity={0.45 * flood} />
      )}
    </>,
  );

export const BankFloor: React.FC<{t: number; flood?: number}> = ({t, flood = 0}) =>
  svg(
    <>
      <rect x={-700} y={870} width={3320} height={700} fill="#5a3418" />
      {Array.from({length: 22}, (_, i) => (
        <line key={i} x1={-700 + i * 170} y1={870} x2={-1500 + i * 260} y2={1300} stroke="#3a1f0e" strokeWidth={3} />
      ))}
      <rect x={-200} y={890} width={2320} height={90} fill="#8a1e1e" opacity={0.7} />
      <rect x={-700} y={866} width={3320} height={8} fill="#c8932c" />
      {flood > 0 && (
        <path d={`M-700,${900 - flood * 10} Q960,${890 - flood * 20 + Math.sin(t * 2) * 6} 2620,${900 - flood * 10} L2620,1300 L-700,1300 Z`} fill="#1e6a7a" opacity={0.5 * flood} />
      )}
    </>,
  );

/** The vault under the sea wall: drawers of promissory notes to the ceiling, chains, a sluice gate, and water.
 *  ember (0..1): a red-black light somewhere in the dark (the Demon's last ember); notes: green seals glowing. */
export const DebtVault: React.FC<{t: number; flood?: number; ember?: number}> = ({t, flood = 0, ember = 0}) =>
  svg(
    <>
      <rect x={-700} y={0} width={3320} height={1080} fill="#0a0e12" />
      {/* drawers */}
      {[-560, -120, 320, 1600, 2040, 2480].map((sx, i) => (
        <g key={sx} transform={`translate(${sx},0)`}>
          <rect x={-200} y={40} width={400} height={840} fill="#1e1a16" stroke={P.line} strokeWidth={5} />
          {Array.from({length: 9}, (_, r) =>
            Array.from({length: 5}, (_, c) => {
              const seal = rand(i * 41 + r * 7 + c) > 0.72;
              return (
                <g key={`${r}-${c}`}>
                  <rect x={-188 + c * 76} y={56 + r * 92} width={68} height={80} fill="#2e2620" stroke="#0a0806" strokeWidth={3} />
                  <circle cx={-154 + c * 76} cy={96 + r * 92} r={6} fill="#8a6a3a" />
                  {seal && <circle cx={-154 + c * 76} cy={74 + r * 92} r={7} fill="#3fb8a8" opacity={0.5 + 0.4 * Math.sin(t * 2 + r + c)} />}
                </g>
              );
            }),
          )}
        </g>
      ))}
      {/* the sluice gate to the sea, centre */}
      <g transform="translate(960,0)">
        <path d="M-260,880 L-260,200 Q0,60 260,200 L260,880 Z" fill="#14202a" stroke={P.line} strokeWidth={6} />
        {Array.from({length: 9}, (_, k) => (
          <rect key={k} x={-250} y={220 + k * 70} width={500} height={14} fill="#2a3a44" />
        ))}
        {Array.from({length: 7}, (_, k) => (
          <rect key={k} x={-230 + k * 76} y={200} width={14} height={680} fill="#2a3a44" />
        ))}
        {/* sea light through the bars */}
        <path d="M-240,880 L-240,240 Q0,110 240,240 L240,880 Z" fill="#3fb8a8" opacity={0.08 + 0.05 * Math.sin(t * 1.3)} />
        {Array.from({length: 10}, (_, i) => {
          const ph = (t * 0.4 + rand(i * 3)) % 1;
          return <circle key={i} cx={-200 + rand(i * 7) * 400} cy={860 - ph * 600} r={3 + rand(i) * 5} fill="#9ff0ff" opacity={0.6 * (1 - ph)} />;
        })}
      </g>
      {/* chains */}
      {[600, 1320].map((cx, i) => (
        <g key={cx}>
          {Array.from({length: 14}, (_, k) => (
            <ellipse key={k} cx={cx + Math.sin(t * 0.8 + i) * 4} cy={k * 30 + 10} rx={8} ry={14} fill="none" stroke="#4a4a52" strokeWidth={4} />
          ))}
        </g>
      ))}
      {ember > 0 && (
        <g transform={`translate(${1420 + Math.sin(t * 0.7) * 20},${300 + Math.sin(t * 1.1) * 12})`}>
          <circle r={160 * ember} fill="#ff2a4a" opacity={0.12} />
          <circle r={60 * ember} fill="#ff2a4a" opacity={0.25 + 0.1 * Math.sin(t * 7)} />
          <circle r={14} fill="#ffb0b8" opacity={ember} />
        </g>
      )}
      {flood > 0 && (
        <path d={`M-700,${880 - flood * 220} Q960,${860 - flood * 220 + Math.sin(t * 1.4) * 12} 2620,${880 - flood * 220} L2620,1080 L-700,1080 Z`} fill="#123e4a" opacity={0.55 * flood} />
      )}
    </>,
  );

export const VaultFloor: React.FC<{t: number; flood?: number}> = ({t, flood = 0}) =>
  svg(
    <>
      <rect x={-700} y={870} width={3320} height={700} fill="#14181c" />
      {Array.from({length: 18}, (_, i) => (
        <line key={i} x1={-700 + i * 200} y1={870} x2={-1400 + i * 300} y2={1300} stroke="#00000066" strokeWidth={3} />
      ))}
      <rect x={-700} y={866} width={3320} height={8} fill="#2a3a44" />
      {Array.from({length: 10}, (_, i) => (
        <rect key={i} x={-500 + rand(i * 9) * 2800} y={900 + rand(i * 5) * 120} width={40} height={26} fill="#d8ccb0" opacity={0.35}
          transform={`rotate(${rand(i) * 60 - 30},${-480 + rand(i * 9) * 2800},${913 + rand(i * 5) * 120})`} />
      ))}
      {flood > 0 && (
        <g opacity={Math.min(1, flood * 1.4)}>
          <path d={`M-700,${905 - flood * 14} Q960,${885 - flood * 26 + Math.sin(t * 2) * 6} 2620,${905 - flood * 14} L2620,1300 L-700,1300 Z`} fill="#1e5a6a" opacity={0.6} />
          {Array.from({length: 10}, (_, i) => (
            <ellipse key={i} cx={-300 + rand(i * 5) * 2500} cy={930 + rand(i * 7) * 100} rx={60 + rand(i) * 80} ry={6} fill="#9ff0ff" opacity={0.2 + 0.2 * Math.sin(t * 2.4 + i)} />
          ))}
        </g>
      )}
    </>,
  );

/** Darkness over the whole frame (actors included) with a pool of light in the middle: the vault before anyone has a
 *  lamp. light: radius scale of the lit pool; c: the colour of the light. */
export const DarkOverlay: React.FC<{dark: number; light?: number; c?: string; t: number}> = ({dark, light = 1, c = '#ffd08a', t}) => {
  const r = 34 * light + Math.sin(t * 6) * 0.6;
  return (
    <svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" style={{position: 'absolute', inset: 0}}>
      <defs>
        <radialGradient id="dkPool" cx="50%" cy="55%" r={`${r}%`}>
          <stop offset="0%" stopColor="#000" stopOpacity={0} />
          <stop offset="55%" stopColor="#000" stopOpacity={0.25 * dark} />
          <stop offset="100%" stopColor="#000" stopOpacity={0.9 * dark} />
        </radialGradient>
      </defs>
      <rect x={-700} y={0} width={3320} height={1080} fill="url(#dkPool)" />
      <rect x={-700} y={0} width={3320} height={1080} fill={c} opacity={0.04 * light} style={{mixBlendMode: 'screen'}} />
    </svg>
  );
};
