// Controlli del sito costruito (#4): si lancia dopo `npm run build`.
// - ogni link interno porta a una pagina o a un file che esiste in dist/, e ogni #ancora a un id della pagina;
// - ogni link all'App Store porta il provider token e il token di campagna della sua posizione, di 30 caratteri al massimo (pt=…&ct=en-…, #9),
//   nella lingua della pagina;
// - ogni pagina tradotta dichiara le sue traduzioni (hreflang), e quelle dichiarano lei (#3);
// - la radice è la home inglese, e nessuna pagina rimanda a un'altra passando da una pagina bianca (#3);
// - ogni codice QR si legge, e porta all'App Store con il token che ha nel nome (#9);
// - ogni immagine ha un testo alternativo (anche vuoto, per le immagini decorative);
// - nessuna pagina ha due volte lo stesso id.
import { readFileSync, readdirSync, statSync, existsSync } from 'node:fs';
import { join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
import jsQR from 'jsqr';

const DIST = fileURLToPath(new URL('../dist/', import.meta.url));
const pages = [];
const walk = (dir) => {
  for (const name of readdirSync(dir)) {
    const p = join(dir, name);
    if (statSync(p).isDirectory()) walk(p);
    else if (name.endsWith('.html')) pages.push(p);
  }
};
walk(DIST);

const ids = new Map();
for (const p of pages) ids.set(p, [...readFileSync(p, 'utf8').matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]));

const target = (path) => {
  const clean = decodeURI(path.split('?')[0]);
  const file = join(DIST, clean);
  if (clean.endsWith('/')) return existsSync(join(file, 'index.html')) ? join(file, 'index.html') : null;
  return existsSync(file) ? file : null;
};

const errors = [];
// la radice è la copia di /en/: se è uguale, i controlli di /en/ valgono anche per lei
const ROOT = join(DIST, 'index.html'), HOME = join(DIST, 'en/index.html');
if (!existsSync(ROOT) || readFileSync(ROOT, 'utf8') !== readFileSync(HOME, 'utf8')) errors.push('/index.html: la radice non è la home inglese');
const SITE = 'https://whatool.lucarubin.com';
/** Le traduzioni che una pagina dichiara: codice della lingua → indirizzo. */
const alternates = (html) => Object.fromEntries([...html.matchAll(/<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"/g)].map(([, l, url]) => [l, url]));
for (const p of pages) {
  const html = readFileSync(p, 'utf8');
  const where = '/' + relative(DIST, p);
  if (/http-equiv="refresh"/i.test(html)) errors.push(`${where}: rimanda a un'altra pagina, e intanto si vede una pagina bianca`);
  if (p === ROOT) continue;
  const lang = where.match(/^\/([a-z]{2})\//)?.[1] ?? 'en', declared = html.match(/<html\b[^>]*\slang="([^"]+)"/)?.[1];
  if (declared && declared.slice(0, 2) !== lang) errors.push(`${where}: la pagina dichiara la lingua ${declared}`);
  const own_alt = alternates(html), self = SITE + where.replace(/index\.html$/, '');
  if (Object.keys(own_alt).length) {
    if (own_alt[declared] !== self) errors.push(`${where}: hreflang senza la pagina stessa`);
    if (!own_alt['x-default']) errors.push(`${where}: hreflang senza x-default`);
    for (const [l, url] of Object.entries(own_alt)) {
      const file = url.startsWith(SITE) && target(url.slice(SITE.length));
      if (!file) errors.push(`${where}: hreflang ${l} verso una pagina che non c'è: ${url}`);
      else if (alternates(readFileSync(file, 'utf8'))[declared] !== self) errors.push(`${where}: hreflang ${l} non ricambiato da ${url}`);
    }
  }
  const own = ids.get(p);
  const dup = own.filter((id, i) => own.indexOf(id) !== i);
  if (dup.length) errors.push(`${where}: id ripetuti: ${[...new Set(dup)].join(', ')}`);
  for (const [, attr, url] of html.matchAll(/\s(href|src|poster)="([^"]*)"/g)) {
    if (/^(mailto:|tel:|data:)/.test(url)) continue;
    if (/^https?:\/\//.test(url)) {
      if (url.includes('apps.apple.com') && !new RegExp(`\\?pt=408708&(amp;|#38;)?ct=${lang}-[a-z0-9-]{1,27}&`).test(url)) errors.push(`${where}: link all'App Store senza i suoi token: ${url}`);
      continue;
    }
    const [path, rawHash] = url.split('#'), hash = rawHash && decodeURIComponent(rawHash);   // gli id accentati («límite») arrivano codificati
    if (!path) {
      if (hash && hash !== 'top' && !own.includes(hash)) errors.push(`${where}: ancora assente: #${hash}`);
      continue;
    }
    if (!path.startsWith('/')) { errors.push(`${where}: ${attr} relativo, si usano percorsi dalla radice: ${url}`); continue; }
    const file = target(path);
    if (!file) { errors.push(`${where}: ${attr} verso un file che non c'è: ${url}`); continue; }
    if (hash && file.endsWith('.html') && hash !== 'top' && !ids.get(file)?.includes(hash)) errors.push(`${where}: ancora assente in ${path}: #${hash}`);
  }
  for (const [img] of html.matchAll(/<img\b[^>]*>/g)) if (!/\salt(=|\s|>)/.test(img)) errors.push(`${where}: immagine senza alt: ${img.slice(0, 120)}`);
  // il titolo dello hero entra intero: con le parole in maschere, a fine entrata Safari sposta la prima riga di qualche pixel
  for (const [h1] of html.matchAll(/<h1\b[^>]*>/g)) if (/data-enter(\s|>|=)/.test(html) && !/data-enter-whole/.test(h1)) errors.push(`${where}: titolo senza data-enter-whole: ${h1}`);
}

// i codici QR: i quadretti dello SVG diventano punti, e si leggono come farebbe la fotocamera
const QR = join(DIST, 'qr');
for (const name of existsSync(QR) ? readdirSync(QR) : []) {
  const svg = readFileSync(join(QR, name), 'utf8'), n = +svg.match(/viewBox="0 0 (\d+)/)[1], k = 8, side = n * k;
  const px = new Uint8ClampedArray(side * side * 4).fill(255);
  for (const [, x, y] of svg.matchAll(/M(\d+) (\d+)h1v1h-1z/g))
    for (let i = 0; i < k; i++) for (let j = 0; j < k; j++) px.fill(0, ((+y * k + i) * side + +x * k + j) * 4, ((+y * k + i) * side + +x * k + j) * 4 + 3);
  const read = jsQR(px, side, side)?.data, want = `https://apps.apple.com/app/apple-store/id818579485?pt=408708&ct=${name.replace('.svg', '')}&mt=8`;
  if (read !== want) errors.push(`/qr/${name}: il codice porta a ${read ?? 'niente'}, non a ${want}`);
}

if (errors.length) {
  console.error(errors.join('\n'));
  console.error(`\n${errors.length} problemi in ${pages.length} pagine.`);
  process.exit(1);
}
console.log(`${pages.length} pagine controllate: link, ancore, token di campagna, codici QR, testi alternativi e id a posto.`);
