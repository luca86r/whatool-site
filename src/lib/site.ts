// I dati comuni del sito (#4): indirizzi delle pagine, link all'App Store, catture dell'app.
import { readFileSync } from 'node:fs';

/**
 * L'App Store, nella forma dei link di campagna di App Store Connect (#9): `pt` è il provider token dell'account (pubblico),
 * `ct` il token della posizione, «en-home-hero», «en-404-close»… Apple ammette al massimo 30 caratteri.
 */
export const store = (ct: string) => `https://apps.apple.com/app/apple-store/id818579485?pt=408708&ct=${ct}&mt=8`;

/** Gli indirizzi delle pagine, per lingua (docs/percorso.md; design/struttura.md §2). */
export const PAGES = {
  home: '/en/',
  guide: '/en/guide/',
  faq: '/en/faq/',
  news: '/en/news/',
  support: '/en/support/',
  privacy: '/en/privacy/',
  legal: '/en/legal/',
} as const;
export type PageKey = keyof typeof PAGES;

/**
 * Gli articoli della guida (#11): il nome del file in src/content/guida/<lingua>/ e lo slug di ogni lingua, nell'ordine
 * della guida (design/struttura.md §2). Una lingua nuova aggiunge qui i suoi slug tradotti.
 */
export const GUIDES = {
  export: 'export-whatsapp-chat-iphone',
  line: 'export-line-chat',
  open: 'open-exported-whatsapp-chat',
  search: 'search-whatsapp-chat',
  old: 'find-old-whatsapp-messages',
  merge: 'merge-whatsapp-chats',
  purchases: 'remove-ads-and-restore-purchases',
  help: 'troubleshooting',
} as const;
export type GuideKey = keyof typeof GUIDES;
export const guidePath = (key: GuideKey) => `/en/guide/${GUIDES[key]}/`;
/** Il token di campagna di un articolo: uno solo per tutta la pagina, così App Store Connect dice quale articolo porta download. */
export const guideToken = (key: GuideKey) => `en-guide-${key}`;

/** Il token di campagna del codice QR di una pagina (#9): /en/guide/… → en-guide-qr, /en/ → en-home-qr, /404 → en-404-qr. */
export const QR_PAGES = ['home', 'guide', 'faq', 'news', 'support', 'privacy', 'legal', '404'] as const;
export const qrToken = (pathname: string) => {
  const [lang, section = 'home'] = pathname.split('/').filter(Boolean);
  return lang.startsWith('404') ? 'en-404-qr' : `${lang}-${section}-qr`;
};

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
export const capture = (name: string, d: Device = 'iPhone18ProMax', ext = 'webp') => `/catture/${name}__${d}.${ext}`;


// Larghezza e altezza di un WebP, lette dalla sua intestazione (al momento della costruzione): VP8 (con perdita, quello
// che scrive catture.py), VP8L (senza perdita) o VP8X (esteso).
export function webpSize(path: string): { w: number; h: number } {
  const b = readFileSync(path);
  if (b.toString('ascii', 0, 4) !== 'RIFF' || b.toString('ascii', 8, 12) !== 'WEBP') throw new Error(`${path}: non è un WebP`);
  const chunk = b.toString('ascii', 12, 16);
  if (chunk === 'VP8 ') return { w: b.readUInt16LE(26) & 0x3fff, h: b.readUInt16LE(28) & 0x3fff };
  if (chunk === 'VP8L') { const v = b.readUInt32LE(21); return { w: (v & 0x3fff) + 1, h: ((v >> 14) & 0x3fff) + 1 }; }
  if (chunk === 'VP8X') return { w: b.readUIntLE(24, 3) + 1, h: b.readUIntLE(27, 3) + 1 };
  throw new Error(`${path}: dimensioni non trovate`);
}
