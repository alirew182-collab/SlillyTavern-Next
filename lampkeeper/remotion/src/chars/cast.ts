import {Look, REN_LOOK} from './Person';

/** The cast, from the series bible (fixed looks; keep identical across episodes). */
const SKIN = {skin: '#f6dccb', skinShade: '#d9a993', skinDeep: '#b98374'};
const BLACK_HAIR = {hair: '#151722', hairShade: '#0b0c14', hairHi: '#3e4f86'};

export const LOOKS: Record<string, Look> = {
  ren: REN_LOOK,
  // Hu Lan: tall, crimson high ponytail, golden eyes, small scar on the cheek, red-and-black hanfu, Red Kite sword on her back
  lan: {
    id: 'lan', ...SKIN,
    hair: '#b3202a', hairShade: '#6e1016', hairHi: '#ff6a5a',
    iris: '#ffcf4a', irisDeep: '#a8701a',
    robe: '#a3262e', robeShade: '#6d1a20', robeDeep: '#1a1216', robeHi: '#e0605a',
    inner: '#1d1a1f', innerShade: '#0e0c10', rope: '#151216', ropeShade: '#000', pants: '#1a1216', shoe: '#120e10',
    hairStyle: 'highTail', build: 'woman', swordBack: '#3a1c18', scar: true, lips: '#a5424a', hairpin: '#d9b45a',
  },
  // Lu Jun: lanky, messy brown hair, red headband, freckles, green robe stuffed with paper talismans
  jun: {
    id: 'jun', ...SKIN,
    hair: '#6b4426', hairShade: '#3e2614', hairHi: '#a8744a',
    iris: '#6aa05a', irisDeep: '#2f5a2a',
    robe: '#4f8a4e', robeShade: '#356038', robeDeep: '#203c24', robeHi: '#86c07a',
    inner: '#e9e6df', innerShade: '#b9b4ab', rope: '#c8a35a', ropeShade: '#7d6038', pants: '#2d3a2c', shoe: '#1b1c18',
    hairStyle: 'messy', build: 'boy', headband: '#c42a2a', freckles: true, talismans: true,
  },
  // Tao Ming: long straight black hair, jade hairpin, white-and-teal robe, BLACK GLOVES, gentle smile
  tao: {
    id: 'tao', ...SKIN, ...BLACK_HAIR,
    iris: '#4a6a62', irisDeep: '#20322e',
    robe: '#e8ecea', robeShade: '#a9c4c0', robeDeep: '#2f7d78', robeHi: '#ffffff',
    inner: '#3d9a92', innerShade: '#2a6a66', rope: '#2f7d78', ropeShade: '#1e5250', pants: '#2b3a3a', shoe: '#1b1c20',
    hairStyle: 'loose', build: 'man', hairpin: '#4fc49a', gloves: '#14151a',
  },
  // Yin Yu: Night Courier, white fox mask pushed up on the head, violet eyes, long black hair, black courier coat
  yinyu: {
    id: 'yinyu', ...SKIN, ...BLACK_HAIR,
    iris: '#b07cff', irisDeep: '#5a2aa8',
    robe: '#1e1f2a', robeShade: '#12131a', robeDeep: '#5a3aa0', robeHi: '#4a4c66',
    inner: '#6b4ab0', innerShade: '#43307a', rope: '#7a5ac8', ropeShade: '#43307a', pants: '#14151c', shoe: '#0e0e14',
    hairStyle: 'loose', build: 'woman', foxMask: true, lips: '#8a3a5a',
  },
  // Wu Shen, the Ferryman: grey hair tied back, stubble, straw rain cape, black robe
  wushen: {
    id: 'wushen', ...SKIN,
    hair: '#8e929c', hairShade: '#5c606a', hairHi: '#c8ccd6',
    iris: '#6c7480', irisDeep: '#363c46',
    robe: '#22242c', robeShade: '#15161c', robeDeep: '#0b0c10', robeHi: '#40434f',
    inner: '#3a3c44', innerShade: '#26282e', rope: '#6a5a3a', ropeShade: '#3e3420', pants: '#1a1b20', shoe: '#101014',
    hairStyle: 'tiedBack', build: 'man', strawCape: true, stubble: true,
  },
  // Feng Tai: Iron Crane heir, silver hair, cold blue eyes, white fur-collared cloak with silver trim
  feng: {
    id: 'feng', ...SKIN,
    hair: '#d9dee8', hairShade: '#9aa2b4', hairHi: '#ffffff',
    iris: '#6ab4ff', irisDeep: '#1e5aa8',
    robe: '#f1f3f8', robeShade: '#b8c0d4', robeDeep: '#8a94ac', robeHi: '#ffffff',
    inner: '#3a4a6a', innerShade: '#26324a', rope: '#c0c8da', ropeShade: '#7a849a', pants: '#3a4258', shoe: '#20242e',
    hairStyle: 'swept', build: 'man', furCollar: '#ffffff',
  },
  // Ah-Mei, 8: the Ferryman's daughter — round face, black hair in two little buns, faded blue fisher-girl clothes, red string bracelet
  ahmei: {
    id: 'ahmei', ...SKIN, ...BLACK_HAIR,
    iris: '#5a3a2a', irisDeep: '#2a1a12',
    robe: '#7d9cc4', robeShade: '#5a7aa4', robeDeep: '#3e5a80', robeHi: '#a8c4e6',
    inner: '#e9e6df', innerShade: '#b9b4ab', rope: '#c42a2a', ropeShade: '#7a1a1a', pants: '#4a5a78', shoe: '#2a2a30',
    hairStyle: 'buns', build: 'child',
  },
  // Su Qinghe ("Soo Ching-huh") — NEW (ep6): Golden Ledger swordswoman who never existed in Ren's first life.
  // Gold-and-ivory robes, black hair in a high tail with a gold ledger-pin, cool grey eyes, abacus beads on the sash.
  suqing: {
    id: 'suqing', ...SKIN, ...BLACK_HAIR,
    iris: '#9aa4b4', irisDeep: '#4a5262',
    robe: '#f3ead2', robeShade: '#d4bf8c', robeDeep: '#a87a22', robeHi: '#fffaf0',
    inner: '#c8932c', innerShade: '#8a6418', rope: '#c8932c', ropeShade: '#8a6418', pants: '#4a3a20', shoe: '#2a2216',
    hairStyle: 'highTail', build: 'woman', hairpin: '#f0c24a', lips: '#9a4a4a',
  },
  // Elder Gao Wen — Nine Peaks qualifier judge (Alliance grey-and-purple)
  judge: {
    id: 'judge', ...SKIN,
    hair: '#e6e6ea', hairShade: '#a4a4ae', hairHi: '#ffffff',
    iris: '#5a5a66', irisDeep: '#2a2a32',
    robe: '#4a3a6a', robeShade: '#33284a', robeDeep: '#1e1830', robeHi: '#7a66a0',
    inner: '#d8d4cc', innerShade: '#a8a49c', rope: '#c8a35a', ropeShade: '#7d6038', pants: '#2a2236', shoe: '#18141e',
    hairStyle: 'tiedBack', build: 'elder', stubble: true,
  },
};
