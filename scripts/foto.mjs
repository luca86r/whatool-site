// Le foto intere di ogni pagina costruita, a tre larghezze: computer, tablet e iPhone. Girano nella pipeline
// (.github/workflows/controlli.yml) e si scaricano da Artifacts («foto»), per guardare una modifica prima di unirla.
import { chromium } from '@playwright/test';
import { readdir, mkdir } from 'node:fs/promises';
import { servi } from './servi.mjs';

const DIST = 'dist', OUT = 'foto';
const WINDOWS = [[1440, 900], [768, 1024], [390, 844]];
const pages = (await readdir(DIST, { recursive: true }))
  .filter((f) => f === '404.html' || (f.endsWith('/index.html')))
  .map((f) => '/' + f.replace(/index\.html$/, '')).sort();

await mkdir(OUT, { recursive: true });
const { base, server } = await servi(DIST);
const browser = await chromium.launch();
for (const [width, height] of WINDOWS) {
  const context = await browser.newContext({ viewport: { width, height }, reducedMotion: 'reduce' });
  const page = await context.newPage();
  for (const path of pages) {
    await page.goto(base + path, { waitUntil: 'load' });
    await page.evaluate(async () => {
      await document.fonts.ready;
      document.querySelectorAll('img').forEach((i) => { i.loading = 'eager'; });
      await Promise.all([...document.images].map((i) => i.decode().catch(() => {})));
    });
    await page.waitForTimeout(1000);   // l'entrata del titolo (700 ms) è finita
    const name = path.replace(/^\/|\/$|\.html$/g, '').replaceAll('/', '-');
    await page.screenshot({ path: `${OUT}/${name}-${width}.png`, fullPage: true });
  }
  await context.close();
}
// Ciò che una foto della pagina ferma non mostra, in ogni lingua: il menu della guida, il menu dell'iPhone e la barra
// in basso, anche su un iPhone piccolo, dove i testi più lunghi dell'inglese stanno stretti (#3).
const homes = pages.filter((p) => /^\/[a-z]{2}\/$/.test(p));
for (const path of homes) {
  const lang = path.slice(1, 3);
  for (const [width, height] of [[1440, 900], [390, 844], [320, 568]]) {
    const context = await browser.newContext({ viewport: { width, height }, reducedMotion: 'reduce' });
    const page = await context.newPage();
    await page.goto(base + path, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    const shot = async (what) => { await page.waitForTimeout(700); await page.screenshot({ path: `${OUT}/${what}-${lang}-${width}.png` }); };
    if (width > 1023) {
      await page.hover('.nav__item:has(.nav__menu)');
      await shot('menu');
    } else {
      await page.evaluate(() => scrollTo(0, innerHeight * 1.6));
      await shot('barra');
      await page.click('.nav__toggle');
      const more = page.locator('.nav__expand').first();
      if (await more.count()) await more.click();
      await shot('menu');
    }
    await context.close();
  }
}
await browser.close();
server.close();
console.log(`${pages.length} pagine fotografate a ${WINDOWS.map(([w]) => w).join(', ')} px, in ${OUT}/`);
if (!pages.length) process.exit(1);
