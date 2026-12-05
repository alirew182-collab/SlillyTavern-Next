// Episode palette: every scene of the episode pulls its colours from here (one place to re-grade an episode).
export default {
  mood: 'morning lesson',
  sky: ['#8fc4f0', '#cfe6f7', '#fbeed8'],          // top -> horizon
  cloud: '#ffffff',
  far: '#9fb6cf',                                  // distant towers/trees (hazy)
  wall: '#e9dcc6', wallShade: '#c7b49a', wallDark: '#9d8a74',
  wood: '#8a5a3c', woodLight: '#b27a52', woodDark: '#5c3826',
  floor: '#a8714c', floorLight: '#c98e62', floorDark: '#6e4430',
  board: '#2f4a3e', chalk: '#eef2e8',
  curtain: '#8c3a46', curtainLight: '#b85664',
  rug: '#6b3a52', rugTrim: '#d8b067',
  books: ['#8c3a46', '#2f4f7a', '#c79a3e', '#3d6b4f', '#5a3f78', '#b85c38'],
  light: '#fff1cf',                                // sun colour (shafts, floor patches)
  haze: '#f6ead4',
  shadow: '#3a2f52',                               // cool shadow tint for contact shadows
  grade: { warm: 0.10, vignette: 0.32, bloom: 0.18 },
  subtitle: { fill: '#ffffff', stroke: '#141622', name: { Kai: '#7fd8ff', Seren: '#ffd678' } },
};
