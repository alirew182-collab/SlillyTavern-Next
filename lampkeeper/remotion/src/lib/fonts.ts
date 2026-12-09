import {continueRender, delayRender, staticFile} from 'remotion';

/** Series fonts (same files as the long-form pipeline): Cinzel = titles, Kaushan = brush, Montserrat = subtitles. */
export const FONT = {title: 'LKCinzel', brush: 'LKBrush', sub: 'LKSans'};

let loaded = false;
export const loadSeriesFonts = () => {
  if (loaded || typeof window === 'undefined') return;
  loaded = true;
  const h = delayRender('series fonts');
  const faces = [
    new FontFace(FONT.title, `url(${staticFile('fonts/Cinzel.ttf')})`),
    new FontFace(FONT.brush, `url(${staticFile('fonts/Kaushan.ttf')})`),
    new FontFace(FONT.sub, `url(${staticFile('fonts/Montserrat.ttf')})`, {weight: '100 900'}),
  ];
  Promise.all(faces.map((f) => f.load()))
    .then((fs) => {
      fs.forEach((f) => (document.fonts as unknown as {add: (x: FontFace) => void}).add(f));
      continueRender(h);
    })
    .catch(() => continueRender(h));
};
