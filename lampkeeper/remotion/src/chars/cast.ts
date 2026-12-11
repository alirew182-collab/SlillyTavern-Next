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
  // Qiao Bai — Azure Tide heir (ep6): sea-blue robe with white waves, silver crown pin, sneer
  qiao: {
    id: 'qiao', ...SKIN, ...BLACK_HAIR,
    iris: '#4a8ad0', irisDeep: '#1e4a88',
    robe: '#2f68b4', robeShade: '#1f4a86', robeDeep: '#132e58', robeHi: '#7ab0ea',
    inner: '#f2f6fa', innerShade: '#b8c4d4', rope: '#d8e4f2', ropeShade: '#8a9ab0', pants: '#1a2a44', shoe: '#10182a',
    hairStyle: 'tiedBack', build: 'man', hairpin: '#dfe8f4',
  },
  // Niu Da — Iron Ox Hall brute (ep6): huge, shaven sides, brown leather vest
  ox: {
    id: 'ox', ...SKIN, skin: '#e2b896', skinShade: '#b8876a', skinDeep: '#8e6450',
    hair: '#2a1e16', hairShade: '#140e0a', hairHi: '#5a4430',
    iris: '#3a2a1a', irisDeep: '#1a120a',
    robe: '#7a4a2a', robeShade: '#5a3418', robeDeep: '#3a200e', robeHi: '#a87048',
    inner: '#c8b48a', innerShade: '#9a865e', rope: '#3a2a1a', ropeShade: '#1a120a', pants: '#3a2e24', shoe: '#1a1410',
    hairStyle: 'messy', build: 'man', stubble: true, headband: '#8a6a3a',
  },
  // Alliance guard (ep6): grey-violet uniform, black headband
  guard: {
    id: 'guard', ...SKIN, ...BLACK_HAIR,
    iris: '#3a3a44', irisDeep: '#1a1a22',
    robe: '#5a5070', robeShade: '#3e3654', robeDeep: '#26203a', robeHi: '#8a80a8',
    inner: '#2a2436', innerShade: '#1a1624', rope: '#c8a35a', ropeShade: '#7d6038', pants: '#22202c', shoe: '#14121a',
    hairStyle: 'tiedBack', build: 'man', headband: '#1a1624',
  },
  // Black Undertow cultist (ep7): wet black-teal robe, loose hair, sea-green headband
  cultist: {
    id: 'cultist', ...SKIN, skin: '#e8d6cc', skinShade: '#b8a49c', skinDeep: '#8a7a74',
    hair: '#0e1a1e', hairShade: '#060c0e', hairHi: '#2a5a60',
    iris: '#6fe0d0', irisDeep: '#1e6a64',
    robe: '#14302f', robeShade: '#0c201f', robeDeep: '#061212', robeHi: '#2f6a66',
    inner: '#2a4a48', innerShade: '#1a3230', rope: '#3fb8a8', ropeShade: '#1e6a60', pants: '#0c1a1a', shoe: '#060c0c',
    hairStyle: 'loose', build: 'man', headband: '#3fb8a8',
  },
  // Feng Wuji — Patriarch of the Iron Crane (ep7): white-and-silver robe, fur collar, white hair
  crane: {
    id: 'crane', ...SKIN,
    hair: '#eceff4', hairShade: '#b4bac8', hairHi: '#ffffff',
    iris: '#6a7a9a', irisDeep: '#2a3450',
    robe: '#d8dee8', robeShade: '#a8b0c4', robeDeep: '#5a6278', robeHi: '#ffffff',
    inner: '#2a3048', innerShade: '#1a2034', rope: '#c8a35a', ropeShade: '#7d6038', pants: '#3a4058', shoe: '#1a1e2c',
    hairStyle: 'swept', build: 'elder', furCollar: '#f4f4f8', stubble: true,
  },
  // Elder Gao unmasked — the Tide Lord of the Drowned Moon (ep7): sea-black robe, white loose hair, drowned eyes
  tidelord: {
    id: 'tidelord', ...SKIN, skin: '#dfe6ea', skinShade: '#aab8c0', skinDeep: '#7a8a94',
    hair: '#f2f8fa', hairShade: '#a8c8d0', hairHi: '#ffffff',
    iris: '#9ff0ff', irisDeep: '#2a8a9a',
    robe: '#0f2a36', robeShade: '#081c26', robeDeep: '#030c12', robeHi: '#2f7a8a',
    inner: '#5fd6e8', innerShade: '#2a8a9a', rope: '#9ff0ff', ropeShade: '#3a8a9a', pants: '#081c26', shoe: '#030c12',
    hairStyle: 'loose', build: 'elder', stubble: true, rim: '#5fd6e8',
  },
  // Qiao Bai after the Undertow pill (ep7): the Azure robe gone ink-dark, veins of black water
  qiao_dark: {
    id: 'qiao_dark', ...SKIN, skin: '#e4dcd8', skinShade: '#b0a6a4', skinDeep: '#7e7674',
    ...BLACK_HAIR,
    iris: '#6fe0d0', irisDeep: '#0e4a44',
    robe: '#16304e', robeShade: '#0e2038', robeDeep: '#060e1c', robeHi: '#3a6a8a',
    inner: '#1e3a3a', innerShade: '#122424', rope: '#3fb8a8', ropeShade: '#1e6a60', pants: '#0e1828', shoe: '#060a12',
    hairStyle: 'loose', build: 'man', hairpin: '#3fb8a8',
  },
  // Gu Sheng — young inspector of the Alliance's Enforcement Hall (ep8): violet-and-gold official robe, gold hairpin, high tail
  gu: {
    id: 'gu', ...SKIN, ...BLACK_HAIR,
    iris: '#8a6a3a', irisDeep: '#4a3414',
    robe: '#5a2a7a', robeShade: '#3e1c56', robeDeep: '#1e0e2c', robeHi: '#8a5ab0',
    inner: '#d9b45a', innerShade: '#a8842a', rope: '#d9b45a', ropeShade: '#8a6a2a', pants: '#2a1a34', shoe: '#140c1a',
    hairStyle: 'highTail', build: 'man', hairpin: '#f0cf6a',
  },
  // Mo Shou — Moonwell's Sect Leader (ep9): ninety, asleep for twenty years; faded slate robe embroidered with a silver moon, salt in his hair
  moshou: {
    id: 'moshou', ...SKIN, skin: '#eed8c8', skinShade: '#c8a898', skinDeep: '#9a7a6c',
    hair: '#e8ecee', hairShade: '#aab4ba', hairHi: '#ffffff',
    iris: '#5a7a8a', irisDeep: '#1e3a44',
    robe: '#3e4c5e', robeShade: '#2a3442', robeDeep: '#141a24', robeHi: '#7a8aa0',
    inner: '#e8e0cc', innerShade: '#b8b09c', rope: '#c8ccd4', ropeShade: '#7a8090', pants: '#232a36', shoe: '#12161e',
    hairStyle: 'tiedBack', build: 'elder', stubble: true,
  },
  // Registrar Shen Ji — Heaven's collector of ascensions (ep10): black-and-gold court robes, black winged cap, gold eyes, calm
  registrar: {
    id: 'registrar', ...SKIN, skin: '#f4e6dc', skinShade: '#d2b8a8', skinDeep: '#a88a7c',
    hair: '#1a1a22', hairShade: '#0c0c12', hairHi: '#4a4a5e',
    iris: '#e8c060', irisDeep: '#8a6a1a',
    robe: '#262a3c', robeShade: '#181a28', robeDeep: '#0a0b12', robeHi: '#5a6284',
    inner: '#e8c060', innerShade: '#a8822a', rope: '#e8c060', ropeShade: '#8a6a1a', pants: '#14161e', shoe: '#0c0c10',
    hairStyle: 'tiedBack', build: 'man', officialHat: '#e8c060', lips: '#a06a60',
  },
  // ═══ ep11 — the Forgotten Seat ═══
  // The Heavenly Demon (no name — Heaven scraped it out): long white hair, black-and-crimson robe, red eyes, erasure scratches on the face
  tianmo: {
    id: 'tianmo', ...SKIN, skin: '#eee4dc', skinShade: '#c2b0a6', skinDeep: '#8e7a72',
    hair: '#eeeae6', hairShade: '#b0aaa6', hairHi: '#ffffff',
    iris: '#ff3a4e', irisDeep: '#7a0a1a',
    robe: '#16101a', robeShade: '#0c080e', robeDeep: '#050305', robeHi: '#4a2a3a',
    inner: '#9a1a2c', innerShade: '#5e0e1a', rope: '#c8283c', ropeShade: '#6e1420', pants: '#0c080e', shoe: '#050305',
    hairStyle: 'loose', build: 'man', demonCrown: '#ff2a4a', scraped: true, rim: '#ff2a4a', lips: '#7a4a52',
  },
  // Ren after he cultivates the black flame / takes the Seat: same Keeper robes, crimson eyes, a red streak, the Seat's mark
  ren_demon: {
    ...REN_LOOK, id: 'ren_demon', iris: '#ff3a4e', irisDeep: '#7a0a1a', streak: '#c8283c', markRed: '#ff2a4a', rim: '#ff2a4a',
  },
  // Elder Ye Hua — Hidden Flame Sect (demonic), three hundred years in hiding: grey-violet robe, black veil-shawl, crimson lips, silver hair bun
  yehua: {
    id: 'yehua', ...SKIN, skin: '#ecdcd4', skinShade: '#bca69c', skinDeep: '#8a7068',
    hair: '#b8b4c4', hairShade: '#7c788a', hairHi: '#e6e2f0',
    iris: '#d03a5a', irisDeep: '#6a0e24',
    robe: '#3a2a44', robeShade: '#251a2e', robeDeep: '#120c18', robeHi: '#6a5478',
    inner: '#14090c', innerShade: '#060304', rope: '#c8283c', ropeShade: '#6e1420', pants: '#120c18', shoe: '#08060a',
    hairStyle: 'buns', build: 'woman', lips: '#a0203a', hairpin: '#c8283c',
  },
  // Hei Lang — the Free Roads (unorthodox): bandit-merchant, wild black hair, eyepatch-less grin, brown leather coat over red, gold earring
  heilang: {
    id: 'heilang', ...SKIN, skin: '#e2c2a8', skinShade: '#b48e74', skinDeep: '#86624e',
    hair: '#1a1210', hairShade: '#0c0806', hairHi: '#5a3a2a',
    iris: '#e0a040', irisDeep: '#7a4a10',
    robe: '#6a4228', robeShade: '#4a2c18', robeDeep: '#24140a', robeHi: '#a07050',
    inner: '#a8302a', innerShade: '#6e1c18', rope: '#e0b050', ropeShade: '#8a6a1a', pants: '#2a1c14', shoe: '#140c08',
    hairStyle: 'messy', build: 'man', stubble: true, headband: '#a8302a',
  },
  // Young Master Nangong Che — Nangong clan (orthodox): white-and-gold brocade, jade crown-pin, very clean shoes
  nangong: {
    id: 'nangong', ...SKIN, ...BLACK_HAIR,
    iris: '#4a5aa0', irisDeep: '#1e2a5a',
    robe: '#f4f0e6', robeShade: '#d4c8b0', robeDeep: '#a8946a', robeHi: '#ffffff',
    inner: '#2a4aa0', innerShade: '#1a3070', rope: '#e0b050', ropeShade: '#8a6a1a', pants: '#2a3458', shoe: '#ffffff',
    hairStyle: 'tiedBack', build: 'boy', hairpin: '#7ae0b0',
  },
  // ═══ ep12 — the Conclave ═══
  // Abbot Kong Jian of Shaolin: shaved head with ordination dots, saffron-and-brown kasaya, dark prayer beads, white brows. His hem is always damp.
  kongjian: {
    id: 'kongjian', ...SKIN, skin: '#eed4c0', skinShade: '#c8a690', skinDeep: '#9a7866',
    hair: '#eed4c0', hairShade: '#c8a690', hairHi: '#ffffff',
    iris: '#5a4a3a', irisDeep: '#2a2018',
    robe: '#c8782a', robeShade: '#9a5418', robeDeep: '#5a2e0c', robeHi: '#f0a04a',
    inner: '#6a4a2a', innerShade: '#4a321a', rope: '#8a2a1a', ropeShade: '#5a1a10', pants: '#4a321a', shoe: '#2a1c10',
    hairStyle: 'bald', build: 'elder', monkDots: true, beads: '#3a2418', stubble: true,
  },
  // The silent novice: a small shaved-headed boy in a grey novice robe. He leaves wet footprints.
  novice: {
    id: 'novice', ...SKIN, skin: '#e6dcd8', skinShade: '#b8aca8', skinDeep: '#8a7e7a',
    hair: '#e6dcd8', hairShade: '#b8aca8', hairHi: '#ffffff',
    iris: '#5a7a8a', irisDeep: '#1e3a44',
    robe: '#8a8e96', robeShade: '#62666e', robeDeep: '#3a3e46', robeHi: '#b8bcc4',
    inner: '#d8d4cc', innerShade: '#a8a49c', rope: '#c8782a', ropeShade: '#9a5418', pants: '#4a4e56', shoe: '#2a2c30',
    hairStyle: 'bald', build: 'child', wet: true,
  },
  // Drowned monks — the sea's congregation: grey-teal kasaya, sea-green eyes, dripping
  drowned: {
    id: 'drowned', ...SKIN, skin: '#d4e0e0', skinShade: '#a0b0b2', skinDeep: '#6e8082',
    hair: '#d4e0e0', hairShade: '#a0b0b2', hairHi: '#ffffff',
    iris: '#6fe0d0', irisDeep: '#1e6a64',
    robe: '#3a5a5a', robeShade: '#243e3e', robeDeep: '#0e1e1e', robeHi: '#6a9090',
    inner: '#1e3232', innerShade: '#122020', rope: '#3fb8a8', ropeShade: '#1e6a60', pants: '#122020', shoe: '#060c0c',
    hairStyle: 'bald', build: 'man', beads: '#1e3a3a', wet: true,
  },
  // Sword Saint Mei Ruyi of Mount Hua: plum-blossom pink over white, black hair in a high tail with a plum pin, calm dark eyes
  meiruyi: {
    id: 'meiruyi', ...SKIN, ...BLACK_HAIR,
    iris: '#4a2a3a', irisDeep: '#20101a',
    robe: '#f6eef0', robeShade: '#d8c4cc', robeDeep: '#c25a7a', robeHi: '#ffffff',
    inner: '#c25a7a', innerShade: '#8a3a54', rope: '#c25a7a', ropeShade: '#8a3a54', pants: '#3a2a34', shoe: '#1e161c',
    hairStyle: 'highTail', build: 'woman', hairpin: '#f08aa8', lips: '#a04a5a',
  },
  // Lord Nangong Ao: Nangong Che's father — the same white-and-gold, heavier, a gold-trimmed fur collar, iron-grey hair
  nangong_lord: {
    id: 'nangong_lord', ...SKIN,
    hair: '#4a4e5a', hairShade: '#2a2e38', hairHi: '#8a90a0',
    iris: '#3a4a8a', irisDeep: '#1a2450',
    robe: '#f4f0e6', robeShade: '#d4c8b0', robeDeep: '#a8946a', robeHi: '#ffffff',
    inner: '#2a4aa0', innerShade: '#1a3070', rope: '#e0b050', ropeShade: '#8a6a1a', pants: '#2a3458', shoe: '#14182a',
    hairStyle: 'tiedBack', build: 'elder', hairpin: '#e0b050', stubble: true, furCollar: '#e8dcc0',
  },
  // ═══ ep13 — Heaven's Audit ═══
  // Auditor Heng Yue of the Court of the Ledger: white-and-gold court robes, silver hair in buns, a gold-banded court cap, a thin halo. Fair. Terrifyingly fair.
  auditor: {
    id: 'auditor', ...SKIN, skin: '#f8ece4', skinShade: '#d8c2b4', skinDeep: '#ae9484',
    hair: '#e8e4ec', hairShade: '#a8a2b4', hairHi: '#ffffff',
    iris: '#f0c860', irisDeep: '#8a6a1a',
    robe: '#f8f4ea', robeShade: '#dcd2bc', robeDeep: '#b89a5a', robeHi: '#ffffff',
    inner: '#e8c060', innerShade: '#a8822a', rope: '#e8c060', ropeShade: '#8a6a1a', pants: '#d8ccb4', shoe: '#8a6a1a',
    hairStyle: 'buns', build: 'woman', officialHat: '#e8c060', halo: '#ffe8a0', lips: '#b0706a', hairpin: '#e8c060',
  },
  // Heaven's Scrapers: grey-white clerks' robes, a blank porcelain mask, a brush-staff that erases what it touches
  scraper: {
    id: 'scraper', ...SKIN, skin: '#e8e4dc', skinShade: '#bcb6ac', skinDeep: '#8a847a',
    hair: '#2a2a32', hairShade: '#16161c', hairHi: '#4a4a56',
    iris: '#c8c8d0', irisDeep: '#6a6a74',
    robe: '#d8d6d0', robeShade: '#aeaaa2', robeDeep: '#6a665e', robeHi: '#f4f2ec',
    inner: '#8a867e', innerShade: '#5a564e', rope: '#e8c060', ropeShade: '#8a6a1a', pants: '#6a665e', shoe: '#3a3832',
    hairStyle: 'tiedBack', build: 'man', blankMask: '#f6f2ea',
  },
  // Song Lian, "the Pure Sword of Wudang": blue-and-white Taoist robes, silver crown-pin, high tail, perfect posture, no sense of humour
  songlian: {
    id: 'songlian', ...SKIN, ...BLACK_HAIR,
    iris: '#3a7a8a', irisDeep: '#163a44',
    robe: '#eef4f6', robeShade: '#c8d4d8', robeDeep: '#3a6a7a', robeHi: '#ffffff',
    inner: '#3a6a7a', innerShade: '#24485a', rope: '#c8ccd4', ropeShade: '#7a8090', pants: '#24485a', shoe: '#ffffff',
    hairStyle: 'highTail', build: 'boy', hairpin: '#d8dee8',
  },
  // the Registrar, after the truth comes out: the same court robes, soaked — Gao's ink, all the way through
  registrar_wet: {
    id: 'registrar_wet', ...SKIN, skin: '#e4e2dc', skinShade: '#b4b2aa', skinDeep: '#8a8882',
    hair: '#1a1a22', hairShade: '#0c0c12', hairHi: '#4a4a5e',
    iris: '#6fe0d0', irisDeep: '#1e6a64',
    robe: '#1e2e3a', robeShade: '#142028', robeDeep: '#0a1014', robeHi: '#4a6a7a',
    inner: '#3fb8a8', innerShade: '#1e6a60', rope: '#3fb8a8', ropeShade: '#1e6a60', pants: '#14161e', shoe: '#0c0c10',
    hairStyle: 'tiedBack', build: 'man', officialHat: '#3fb8a8', wet: true, lips: '#7a8a8a',
  },
  // ═══ ep14 — The Debt ═══
  // Collector Wen of the Court of the Ledger: iron-grey bailiff's robes, a black court cap with an iron band, a ring of
  // iron abacus beads round the neck, a dim grey halo. Four hundred years of collecting. Has never once been rude.
  collector: {
    id: 'collector', ...SKIN, skin: '#e8dcd0', skinShade: '#bcae9e', skinDeep: '#8a7a6a',
    hair: '#9a9aa4', hairShade: '#6a6a74', hairHi: '#d8d8e0',
    iris: '#b8b8c8', irisDeep: '#4a4a5a',
    robe: '#5a5e66', robeShade: '#3e4148', robeDeep: '#24262c', robeHi: '#8a8e98',
    inner: '#c8a35a', innerShade: '#8a6a2a', rope: '#2a2c32', ropeShade: '#141518', pants: '#2a2c32', shoe: '#14151a',
    hairStyle: 'tiedBack', build: 'man', officialHat: '#7a7e88', halo: '#b8bcc8', beads: '#4a4c54', stubble: true,
  },
  // Madam Qian, auctioneer of the Golden Ledger: gold-and-crimson brocade, gold pins, a smile that charges interest
  auctioneer: {
    id: 'auctioneer', ...SKIN, ...BLACK_HAIR,
    iris: '#c8932c', irisDeep: '#5a3a0a',
    robe: '#e8b84a', robeShade: '#b8882a', robeDeep: '#8a1e1e', robeHi: '#fff0c0',
    inner: '#a82a2a', innerShade: '#6a1414', rope: '#e8c060', ropeShade: '#8a6a1a', pants: '#6a1414', shoe: '#3a0a0a',
    hairStyle: 'buns', build: 'woman', hairpin: '#ffd860', lips: '#c83a3a',
  },
  // ═══ ep15 — the Drowned Demon ═══
  // Qian Bao, heir of the Golden Ledger: Madam Qian's son. Gold brocade over crimson, a gold hairpin, an iron abacus he
  // fights with. Has never once paid for anything himself.
  qianbao: {
    id: 'qianbao', ...SKIN, ...BLACK_HAIR,
    iris: '#c8932c', irisDeep: '#5a3a0a',
    robe: '#f0c850', robeShade: '#c89a2a', robeDeep: '#8a1e1e', robeHi: '#fff4c8',
    inner: '#b02a2a', innerShade: '#7a1414', rope: '#8a1e1e', ropeShade: '#5a0a0a', pants: '#7a1414', shoe: '#2a0a0a',
    hairStyle: 'tiedBack', build: 'boy', hairpin: '#ffd860',
  },
};
