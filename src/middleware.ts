// Le parole corte con il trattino («WhatsApp-Chat», «quittent-elles», «in-app») non si spezzano a fine riga (#3).
// Nei titoli e nei paragrafi stanno in uno <span class="nw">, e il testo resta pulito per chi lo cerca o lo copia. Altrove
// (pulsanti, schede, elenchi, spesso in flex o in griglia) uno span diventerebbe un pezzo a sé: lì, dopo il trattino, c'è un
// U+2060, che non si vede e vieta l'a capo. Titolo della scheda, descrizioni, attributi e codice restano come sono scritti.
// Le parole oltre i 15 caratteri possono andare a capo: su un iPhone piccolo («WhatsApp-Nachrichten») uscirebbero dallo schermo.
// Nelle pagine da destra a sinistra (arabo) i pezzi latini si leggono come sullo schermo dell'iPhone: «.zip» e «.txt» con il
// punto davanti, il nome del file da sinistra a destra, e i nomi di due parole («App Store», «iCloud Drive») mai spezzati fra
// due righe, dove si leggerebbero al contrario.
import { defineMiddleware } from 'astro:middleware';

const PIECES = /<!--[\s\S]*?-->|<(script|style|code|pre|svg|textarea)\b[\s\S]*?<\/\1>|<[^>]+>|[^<]+/g;
const HYPHENATED = /[\p{L}\d.]+(?:-[\p{L}\d]+)+/gu;
const FILE = /WhatsApp Chat - [^<«»"]+?\.(?:zip|txt)\b|(?<![\p{L}\d])\.(?:zip|txt)\b/gu;
const NAMES = /\b(App|iCloud|Luca|Apple|WhatsApp) (Store|Drive|Rubin|Inc\.|Chat)/g;
const VOID = /^(area|br|col|embed|hr|img|input|link|meta|source|track|wbr)$/;

function join(body: string, rtl: boolean): string {
  const open: string[] = [];
  return body.replace(PIECES, (piece, whole) => {
    if (piece[0] !== '<') {
      const span = /^(h1|h2|p)$/.test(open.at(-1) ?? '');
      const text = piece.replace(HYPHENATED, (word) => word.length > 15 ? word
        : span ? `<span class="nw">${word}</span>` : word.replaceAll('-', '-\u2060'));
      return !rtl ? text : text.replace(FILE, (f) => `<bdi dir="ltr"${f[0] === '.' ? '' : ' class="nw"'}>${f.replace(NAMES, '$1\u00a0$2')}</bdi>`)
        .replace(/(<bdi[^>]*>[^<]*<\/bdi>)|[^<]+/g, (t, bdi) => bdi ?? t.replace(NAMES, '$1\u00a0$2'));
    }
    const tag = !whole && /^<(\/?)([a-z][\w-]*)/i.exec(piece);
    if (tag && tag[1]) open.splice(Math.max(open.lastIndexOf(tag[2]), 0));
    else if (tag && !VOID.test(tag[2]) && !piece.endsWith('/>')) open.push(tag[2]);
    return piece;
  });
}

export const onRequest = defineMiddleware(async (_, next) => {
  const response = await next();
  if (!response.headers.get('content-type')?.includes('text/html')) return response;
  const html = await response.text(), start = html.indexOf('<body');
  return new Response(start < 0 ? html : html.slice(0, start) + join(html.slice(start), /<html[^>]* dir="rtl"/.test(html.slice(0, start))), response);
});
