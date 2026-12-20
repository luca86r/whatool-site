// Il rendering del sito in Chromium, Firefox e WebKit (playwright.config.ts). Ogni pagina costruita, a più finestre:
// - nessun contenuto sopra un altro, né fuori dalla sua sezione (le lingue sui link del piè di pagina, #33);
// - niente che scorra di lato;
// - ogni immagine caricata;
// - il titolo dello hero fermo dopo l'entrata (la prima riga che in Safari saltava, #33).
import { test, expect, type Page } from '@playwright/test';
import { readdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

// le pagine di dist/, come indirizzi: /en/, /en/faq/, …, /404.html
function pages(dir = 'dist', base = ''): string[] {
  const out: string[] = [];
  for (const f of readdirSync(dir)) {
    const p = join(dir, f);
    if (statSync(p).isDirectory()) { if (!['_astro', 'assets', 'catture', 'comune', 'css'].includes(f)) out.push(...pages(p, `${base}/${f}`)); }
    else if (f === 'index.html' && base) out.push(`${base}/`);
    else if (f === '404.html') out.push('/404.html');
  }
  return out.sort();
}
const PAGES = pages();

// le finestre: un portatile con le barre del browser, uno schermo pieno, un 13 pollici, un tablet, iPhone, un iPhone piccolo
const WINDOWS = [
  { w: 1440, h: 900 }, { w: 1440, h: 780 }, { w: 1280, h: 700 }, { w: 1024, h: 700 }, { w: 390, h: 664 }, { w: 320, h: 568 },
];

async function open(page: Page, path: string, reduced: boolean) {
  await page.emulateMedia({ reducedMotion: reduced ? 'reduce' : 'no-preference' });
  await page.goto(path, { waitUntil: 'load' });
  await page.evaluate(async () => {
    await document.fonts.ready;
    // le immagini pigre: tutte subito, e si aspetta che arrivino
    document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; });
    await Promise.all([...document.images].map(i => i.complete ? null : new Promise(r => { i.onload = i.onerror = r; })));
  });
}

// ciò che sporge: una sezione il cui contenuto esce dal fondo, o un blocco che scende sopra quello che lo segue
function overlaps(): string[] {
  const out: string[] = [];
  const vis = (e: Element) => { const c = getComputedStyle(e); return c.display !== 'none' && c.visibility !== 'hidden' && c.position !== 'fixed' && c.position !== 'absolute'; };
  const nm = (e: Element) => e.id ? `#${e.id}` : (typeof e.className === 'string' && e.className.trim() ? `.${e.className.trim().split(/\s+/)[0]}` : e.tagName.toLowerCase());
  const low = (e: Element): number => {
    let b = e.getBoundingClientRect().bottom;
    const c = getComputedStyle(e);
    if (c.overflow !== 'visible' || c.overflowY !== 'visible') return b;
    for (const k of e.children) { if (!vis(k)) continue; const r = k.getBoundingClientRect(); if (r.width && r.height) b = Math.max(b, low(k)); }
    return b;
  };
  for (const s of document.querySelectorAll('main > section, main > .section, footer.closing')) {
    const sb = s.getBoundingClientRect(), lb = low(s);
    if (lb > sb.bottom + 1) out.push(`${nm(s)} sborda di ${Math.round(lb - sb.bottom)} px`);
    for (const p of [s, ...s.querySelectorAll('*')]) {
      const c = getComputedStyle(p);
      if (c.overflow !== 'visible' || c.display === 'none' || p.closest('.mo-mq, .device, .n-crop, .panel, svg')) continue;
      const kids = [...p.children].filter(k => vis(k) && k.getBoundingClientRect().height > 0);
      for (const A of kids) for (const B of kids) {
        if (A === B) continue;
        const a = A.getBoundingClientRect(), b = B.getBoundingClientRect();
        if (!(b.top >= a.top + 1) || a.right <= b.left + 1 || b.right <= a.left + 1) continue;
        // due pezzi di testo nella stessa frase (due link, per esempio): il rettangolo che racchiude un pezzo su più righe
        // copre anche la riga dove comincia l'altro, quindi si confrontano i pezzi riga per riga
        if (getComputedStyle(A).display === 'inline' && getComputedStyle(B).display === 'inline') {
          const cross = (x: DOMRect, y: DOMRect) => Math.min(x.right, y.right) - Math.max(x.left, y.left) > 1 ? Math.min(x.bottom, y.bottom) - Math.max(x.top, y.top) : 0;
          const px = Math.max(...[...A.getClientRects()].flatMap(x => [...B.getClientRects()].map(y => cross(x, y))));
          if (px > 2) out.push(`${nm(s)}: ${nm(A)} su ${nm(B)} di ${Math.round(px)} px`);
          continue;
        }
        const la = low(A);
        if (la > b.top + 2) out.push(`${nm(s)}: ${nm(A)} su ${nm(B)} di ${Math.round(la - b.top)} px`);
      }
    }
  }
  return [...new Set(out)];
}

for (const path of PAGES) {
  test.describe(path, () => {
    for (const { w, h } of WINDOWS) {
      test(`${w}x${h}: niente sovrapposizioni, niente di lato, immagini caricate`, async ({ page }) => {
        await page.setViewportSize({ width: w, height: h });
        await open(page, path, true);
        expect(await page.evaluate(overlaps), 'contenuti sovrapposti').toEqual([]);
        expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth), 'la pagina scorre di lato').toBeLessThanOrEqual(0);
        // la testata taglia ciò che sporge, quindi la pagina non scorre: il logo, il pulsante e il menu devono starci tutti
        const header = await page.evaluate(() => {
          // da sinistra a destra sullo schermo, anche dove la pagina si legge da destra (arabo): i pezzi ai due capi stanno ai margini
          const all = ['.nav__logo', '.nav__actions', '.nav__toggle'].map(c => document.querySelector(`header.nav ${c}`)!.getBoundingClientRect())
            .filter(r => r.width).sort((a, b) => a.left - b.left);
          const out = all.flatMap((r, i) => i && r.left < all[i - 1].right ? ['due pezzi si toccano'] : []);
          const end = innerWidth - all.at(-1)!.right, margin = all[0].left;
          if (Math.abs(end - margin) > 2) out.push(`a destra restano ${Math.round(end)} px, a sinistra ${Math.round(margin)}`);
          return out;
        });
        expect(header, 'la testata non ci sta').toEqual([]);
        const broken = await page.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.currentSrc || i.src));
        expect(broken, 'immagini non caricate').toEqual([]);
      });
    }

    for (const { w, h } of [{ w: 1440, h: 900 }, { w: 390, h: 844 }]) {
      test(`${w}x${h}: il titolo resta fermo dopo l'entrata`, async ({ page }) => {
        await page.setViewportSize({ width: w, height: h });
        // data-motion="live": l'entrata gira anche in un browser senza finestra (motion.js la salta per gli scatti)
        await page.addInitScript(() => { document.documentElement.dataset.motion = 'live'; });
        await page.emulateMedia({ reducedMotion: 'no-preference' });
        await page.goto(path, { waitUntil: 'domcontentloaded' });
        const top = () => page.evaluate(() => {
          const h1 = document.querySelector('main h1');
          if (!h1) return null;
          const r = document.createRange(); r.selectNodeContents(h1);
          return Math.round(r.getClientRects()[0].top * 2) / 2;
        });
        // l'entrata: le parole salgono per circa 1,1 s dopo i caratteri; il kit la chiude al più tardi a 2,4 s.
        // A 1,4 s le parole sono arrivate; a 3,2 s l'entrata è chiusa: la prima riga deve stare dove stava
        await page.waitForTimeout(1400);
        const during = await top();
        await page.waitForTimeout(1800);
        expect(await top(), 'la prima riga del titolo si è spostata').toBe(during);
      });
    }
  });
}
