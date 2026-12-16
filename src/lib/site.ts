// I dati comuni del sito (#4): indirizzi delle pagine, link all'App Store, catture dell'app.
import { readFileSync } from 'node:fs';

/** L'App Store, con il token di campagna della posizione (#9): «en-home-hero», «en-404-close»… */
export const store = (ct: string) => `https://apps.apple.com/app/id818579485?ct=${ct}&mt=8`;

/** Gli indirizzi delle pagine, per lingua (docs/percorso.md; design/struttura.md §2). */
export const PAGES = {
  home: '/en/',
  guide: '/en/guide/',
  article: '/en/guide/export-whatsapp-chat-iphone/',
  faq: '/en/faq/',
  news: '/en/news/',
  support: '/en/support/',
  privacy: '/en/privacy/',
  legal: '/en/legal/',
} as const;
export type PageKey = keyof typeof PAGES;

/** L'indirizzo della pagina di una versione: 2.5 → /en/news/whatool-2-5/ */
export const versionPath = (v: string) => `/en/news/whatool-${v.replace('.', '-')}/`;

/** Le dieci lingue dell'app, nella riga che scorre nella chiusura. */
export const LANGS = ['English', 'Italiano', 'Deutsch', 'Español', 'Français', 'Português', 'Türkçe', 'Tiếng Việt', 'Bahasa Indonesia', '<span lang="ar">العربية</span>'];

/** La freccia dei pulsanti verso l'App Store. */
export const ARROW = '<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/><path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>';

/**
 * Le catture dell'app (whatool-swift#537), prese da catture.py: ognuna ha il nome di ciò che mostra, e una cattura nuova
 * con lo stesso nome entra nella pagina senza toccare il layout (docs/percorso.md, «Il sito segue l'app»).
 */
export const DEVICES = {
  iPhone18ProMax: { kind: 'iphone', w: 780, h: 1694 },
  iPadPro13M5: { kind: 'ipad', w: 1200, h: 1600 },
} as const;
export type Device = keyof typeof DEVICES;
export const capture = (name: string, d: Device = 'iPhone18ProMax', ext = 'jpg') => `/catture/${name}__${d}.${ext}`;


// Larghezza e altezza di un JPEG, lette dal suo segmento SOF (al momento della costruzione).
export function jpegSize(path: string): { w: number; h: number } {
  const b = readFileSync(path);
  for (let i = 2; i < b.length; ) {
    const m = b[i + 1], len = b.readUInt16BE(i + 2);
    if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) return { h: b.readUInt16BE(i + 5), w: b.readUInt16BE(i + 7) };
    i += 2 + len;
  }
  throw new Error(`${path}: dimensioni non trovate`);
}
