// Cast registry: script.json refers to characters by name.
import kai from './kai.js';
import seren from './seren.js';
import vesper from './vesper.js';
import corvin from './corvin.js';
import lucien from './lucien.js';
import elsa from './elsa.js';
import hal from './hal.js';
import rook from './rook.js';
import pip from './pip.js';
import cassius from './cassius.js';

export const CAST = { Kai: kai, Seren: seren, Vesper: vesper, Corvin: corvin, Lucien: lucien, Elsa: elsa, Hal: hal, Rook: rook, Pip: pip, Cassius: cassius };
export const castOf = (name) => CAST[name] || CAST[String(name).replace(/(Casual|Editor)$/, '')] || null;
