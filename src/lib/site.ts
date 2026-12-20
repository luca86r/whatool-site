// I dati comuni del sito (#4): indirizzi delle pagine, link all'App Store, catture dell'app.
import { existsSync, readFileSync } from 'node:fs';

/**
 * L'App Store, nella forma dei link di campagna di App Store Connect (#9): `pt` è il provider token dell'account (pubblico),
 * `ct` il token della posizione, «en-home-hero», «en-404-close»… Apple ammette al massimo 30 caratteri.
 */
export const store = (ct: string) => `https://apps.apple.com/app/apple-store/id818579485?pt=408708&ct=${ct}&mt=8`;

/**
 * Le lingue del sito (#3), nell'ordine del selettore. La chiave, due lettere, è il prefisso degli indirizzi e dei token di
 * campagna; `html` è il codice che la pagina dichiara (per il portoghese, quello del Brasile); `name` è il nome della lingua scritto nella lingua stessa.
 * Una lingua nuova: la sua riga qui, i suoi indirizzi in SLUGS, i testi in src/i18n/ e gli articoli in src/content/guida/.
 */
export const SITE_LANGS = {
  en: { html: 'en', name: 'English', dir: 'ltr' },
  es: { html: 'es', name: 'Español', dir: 'ltr' },
  it: { html: 'it', name: 'Italiano', dir: 'ltr' },
  pt: { html: 'pt-BR', name: 'Português', dir: 'ltr' },
  de: { html: 'de', name: 'Deutsch', dir: 'ltr' },
  fr: { html: 'fr', name: 'Français', dir: 'ltr' },
  id: { html: 'id', name: 'Bahasa Indonesia', dir: 'ltr' },
  ar: { html: 'ar', name: 'العربية', dir: 'rtl' },
  tr: { html: 'tr', name: 'Türkçe', dir: 'ltr' },
} as const;
export type Lang = keyof typeof SITE_LANGS;
export const LANG_LIST = Object.keys(SITE_LANGS) as Lang[];

/**
 * Gli indirizzi delle pagine e degli articoli della guida, per lingua (design/struttura.md §2): gli slug si traducono.
 * Gli articoli (#11) hanno come chiave il nome del file in src/content/guida/<lingua>/, e stanno nell'ordine della guida.
 */
export const SLUGS: Record<Lang, Slugs> = {
  en: {
    guide: 'guide', faq: 'faq', support: 'support', privacy: 'privacy', legal: 'legal',
    articles: {
      export: 'export-whatsapp-chat-iphone',
      line: 'export-line-chat',
      open: 'open-exported-whatsapp-chat',
      search: 'search-whatsapp-chat',
      old: 'find-old-whatsapp-messages',
      merge: 'merge-whatsapp-chats',
      purchases: 'remove-ads-and-restore-purchases',
      help: 'troubleshooting',
    },
  },
  es: {
    guide: 'guia', faq: 'preguntas-frecuentes', support: 'soporte', privacy: 'privacidad', legal: 'aviso-legal',
    articles: {
      export: 'exportar-chat-whatsapp-iphone',
      line: 'exportar-chat-line',
      open: 'abrir-chat-whatsapp-exportado',
      search: 'buscar-en-chat-whatsapp',
      old: 'encontrar-mensajes-antiguos-whatsapp',
      merge: 'combinar-chats-whatsapp',
      purchases: 'eliminar-publicidad-y-restaurar-compras',
      help: 'solucion-de-problemas',
    },
  },
  it: {
    guide: 'guida', faq: 'domande-frequenti', support: 'assistenza', privacy: 'privacy', legal: 'note-legali',
    articles: {
      export: 'esportare-chat-whatsapp-iphone',
      line: 'esportare-chat-line',
      open: 'aprire-chat-whatsapp-esportata',
      search: 'cercare-in-chat-whatsapp',
      old: 'trovare-vecchi-messaggi-whatsapp',
      merge: 'unire-chat-whatsapp',
      purchases: 'rimuovere-pubblicita-e-ripristinare-acquisti',
      help: 'risoluzione-problemi',
    },
  },
  pt: {
    guide: 'guia', faq: 'perguntas-frequentes', support: 'suporte', privacy: 'privacidade', legal: 'aviso-legal',
    articles: {
      export: 'exportar-conversa-whatsapp-iphone',
      line: 'exportar-conversa-line',
      open: 'abrir-conversa-exportada-whatsapp',
      search: 'buscar-em-conversa-whatsapp',
      old: 'encontrar-mensagens-antigas-whatsapp',
      merge: 'juntar-conversas-whatsapp',
      purchases: 'remover-anuncios-e-restaurar-compras',
      help: 'solucao-de-problemas',
    },
  },
  de: {
    guide: 'anleitung', faq: 'haeufige-fragen', support: 'support', privacy: 'datenschutz', legal: 'rechtliches',
    articles: {
      export: 'whatsapp-chat-exportieren-iphone',
      line: 'line-chat-exportieren',
      open: 'exportierten-whatsapp-chat-oeffnen',
      search: 'whatsapp-chat-durchsuchen',
      old: 'alte-whatsapp-nachrichten-finden',
      merge: 'whatsapp-chats-zusammenfuehren',
      purchases: 'werbung-entfernen-und-kaeufe-wiederherstellen',
      help: 'probleme-loesen',
    },
  },
  fr: {
    guide: 'guide', faq: 'questions-frequentes', support: 'assistance', privacy: 'confidentialite', legal: 'informations-legales',
    articles: {
      export: 'exporter-discussion-whatsapp-iphone',
      line: 'exporter-discussion-line',
      open: 'ouvrir-discussion-whatsapp-exportee',
      search: 'rechercher-dans-discussion-whatsapp',
      old: 'retrouver-anciens-messages-whatsapp',
      merge: 'fusionner-discussions-whatsapp',
      purchases: 'supprimer-publicites-et-restaurer-achats',
      help: 'resolution-de-problemes',
    },
  },
  id: {
    guide: 'panduan', faq: 'pertanyaan-umum', support: 'dukungan', privacy: 'privasi', legal: 'informasi-hukum',
    articles: {
      export: 'ekspor-chat-whatsapp-iphone',
      line: 'ekspor-chat-line',
      open: 'buka-chat-whatsapp-yang-diekspor',
      search: 'cari-pesan-di-chat-whatsapp',
      old: 'cari-pesan-lama-whatsapp',
      merge: 'gabungkan-chat-whatsapp',
      purchases: 'hapus-iklan-dan-pulihkan-pembelian',
      help: 'pemecahan-masalah',
    },
  },
  // in arabo gli indirizzi restano in lettere latine, con le parole inglesi: un indirizzo in caratteri arabi, copiato in un
  // messaggio o in una mail, diventa una lunga fila di %D8%… (#3)
  ar: {
    guide: 'guide', faq: 'faq', support: 'support', privacy: 'privacy', legal: 'legal',
    articles: {
      export: 'export-whatsapp-chat-iphone',
      line: 'export-line-chat',
      open: 'open-exported-whatsapp-chat',
      search: 'search-whatsapp-chat',
      old: 'find-old-whatsapp-messages',
      merge: 'merge-whatsapp-chats',
      purchases: 'remove-ads-and-restore-purchases',
      help: 'troubleshooting',
    },
  },
  tr: {
    guide: 'rehber', faq: 'sss', support: 'destek', privacy: 'gizlilik', legal: 'yasal-bilgiler',
    articles: {
      export: 'whatsapp-sohbetini-disa-aktarma-iphone',
      line: 'line-sohbetini-disa-aktarma',
      open: 'disa-aktarilan-whatsapp-sohbetini-acma',
      search: 'whatsapp-sohbetinde-arama',
      old: 'eski-whatsapp-mesajlarini-bulma',
      merge: 'whatsapp-sohbetlerini-birlestirme',
      purchases: 'reklamlari-kaldirma-ve-satin-alimlari-geri-yukleme',
      help: 'sorun-giderme',
    },
  },
};
export const GUIDE_KEYS = ['export', 'line', 'open', 'search', 'old', 'merge', 'purchases', 'help'] as const;
export type GuideKey = (typeof GUIDE_KEYS)[number];
export const SECTIONS = ['guide', 'faq', 'support', 'privacy', 'legal'] as const;
export type Section = (typeof SECTIONS)[number];
type Slugs = Record<Section, string> & { articles: Record<GuideKey, string> };
/** Le pagine del sito. Le novità ci sono solo in inglese (#3): le cerca chi ha già l'app. */
export type PageKey = 'home' | 'news' | Section;

export const pagePath = (lang: Lang, key: PageKey) => key === 'news' ? NEWS : key === 'home' ? `/${lang}/` : `/${lang}/${SLUGS[lang][key]}/`;
export const guidePath = (lang: Lang, key: GuideKey) => `${pagePath(lang, 'guide')}${SLUGS[lang].articles[key]}/`;
export const NEWS = '/en/news/';

/** Il token di campagna di un articolo: uno solo per tutta la pagina, così App Store Connect dice quale articolo porta download. */
export const guideToken = (lang: Lang, key: GuideKey) => `${lang}-guide-${key}`;

/** Che pagina è un indirizzo: la lingua, la pagina e, nella guida, l'articolo. La 404 è una sola, in inglese. */
export function whichPage(pathname: string): { lang: Lang; page: PageKey | '404'; article?: GuideKey } {
  const [first = '', section, sub] = pathname.split('/').filter(Boolean);
  if (!(first in SITE_LANGS)) return { lang: 'en', page: '404' };
  const lang = first as Lang;
  if (!section) return { lang, page: 'home' };
  if (section === 'news') return { lang, page: 'news' };
  const page = SECTIONS.find((k) => SLUGS[lang][k] === section);
  if (!page) return { lang, page: '404' };
  return { lang, page, article: page === 'guide' && sub ? GUIDE_KEYS.find((k) => SLUGS[lang].articles[k] === sub) : undefined };
}

/** La stessa pagina nelle altre lingue, la sua compresa: per hreflang e per il selettore. Vuoto dove la pagina ha una lingua sola. */
export function translations(pathname: string): { lang: Lang; path: string }[] {
  const { page, article } = whichPage(pathname);
  if (page === '404' || page === 'news' || LANG_LIST.length < 2) return [];
  return LANG_LIST.map((lang) => ({ lang, path: article ? guidePath(lang, article) : pagePath(lang, page) }));
}

/** Il token di campagna del codice QR di una pagina (#9): /en/guide/… → en-guide-qr, /en/ → en-home-qr, /404 → en-404-qr. */
export const QR_TOKENS = [...LANG_LIST.flatMap((lang) => ['home', ...SECTIONS].map((p) => `${lang}-${p}-qr`)), 'en-news-qr', 'en-404-qr'];
export const qrToken = (pathname: string) => {
  const { lang, page } = whichPage(pathname);
  return `${lang}-${page}-qr`;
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
/** Un file di public/catture/ nella lingua della pagina: se quella lingua non ha ancora le sue catture, vale quello inglese. */
export const captureFile = (file: string, lang: Lang) => lang !== 'en' && existsSync(`public/catture/${lang}/${file}`) ? `/catture/${lang}/${file}` : `/catture/${file}`;
export const capture = (lang: Lang, name: string, d: Device = 'iPhone18ProMax', ext = 'webp') => captureFile(`${name}__${d}.${ext}`, lang);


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
