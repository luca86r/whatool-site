// Controlli del sito costruito (#4), senza dipendenze: si lancia dopo `npm run build`.
// - ogni link interno porta a una pagina o a un file che esiste in dist/, e ogni #ancora a un id della pagina;
// - ogni link all'App Store porta il provider token e il token di campagna della sua posizione, di 30 caratteri al massimo (pt=…&ct=en-…, #9);
// - ogni immagine ha un testo alternativo (anche vuoto, per le immagini decorative);
// - nessuna pagina ha due volte lo stesso id.
import { readFileSync, readdirSync, statSync, existsSync } from 'node:fs';
import { join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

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
for (const p of pages) {
  const html = readFileSync(p, 'utf8');
  const where = '/' + relative(DIST, p);
  const own = ids.get(p);
  const dup = own.filter((id, i) => own.indexOf(id) !== i);
  if (dup.length) errors.push(`${where}: id ripetuti: ${[...new Set(dup)].join(', ')}`);
  for (const [, attr, url] of html.matchAll(/\s(href|src|poster)="([^"]*)"/g)) {
    if (/^(mailto:|tel:|data:)/.test(url)) continue;
    if (/^https?:\/\//.test(url)) {
      if (url.includes('apps.apple.com') && !/\?pt=408708&(amp;|#38;)?ct=en-[a-z0-9-]{1,27}&/.test(url)) errors.push(`${where}: link all'App Store senza i suoi token: ${url}`);
      continue;
    }
    const [path, hash] = url.split('#');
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

if (errors.length) {
  console.error(errors.join('\n'));
  console.error(`\n${errors.length} problemi in ${pages.length} pagine.`);
  process.exit(1);
}
console.log(`${pages.length} pagine controllate: link, ancore, token di campagna, testi alternativi e id a posto.`);
