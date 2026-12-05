// FX library, called by name from script.json: { "type": "speedLines", "at": 1.2, "dur": 0.6, ... }.
// stage: camera (modifies the view), screen (drawn over the shot), post (filters the finished frame),
// transition (composites outgoing + incoming shots).
import shake from './shake.js';
import zoomPunch from './zoomPunch.js';
import flash from './flash.js';
import speedLines from './speedLines.js';
import impactFrame from './impactFrame.js';
import sfxText from './sfxText.js';
import particles from './particles.js';
import panelSplit from './panelSplit.js';

export const FX = { shake, zoomPunch, flash, speedLines, impactFrame, sfxText, particles, panelSplit };
export const fxOf = (name) => FX[name] || null;
