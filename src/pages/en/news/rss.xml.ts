// Il feed RSS delle novità (#6): una voce per versione, dalla più recente, con la riga dell'elenco e le note della pagina.
import type { APIRoute } from 'astro';
import { versioni } from '../../../lib/versioni';
import { PAGES, versionPath } from '../../../lib/site';

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

export const GET: APIRoute = async ({ site }) => {
  const url = (path: string) => new URL(path, site).href;
  const items = (await versioni()).map(({ data, rendered }) => {
    const title = data.title ?? `Whatool ${data.version}: ${data.line.replace(/\.$/, '')}`;
    // il mese di uscita: il primo giorno del mese, perché le note dicono solo il mese
    const pubDate = new Date(`${data.date}-01T12:00:00Z`).toUTCString();
    return `<item><title>${esc(title)}</title><link>${url(versionPath(data.version))}</link><guid>${url(versionPath(data.version))}</guid>` +
      `<pubDate>${pubDate}</pubDate><description>${esc(`<p>${data.intro}</p>${rendered?.html ?? ''}`)}</description></item>`;
  });
  const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>` +
    `<title>Whatool news</title><link>${url(PAGES.news)}</link><description>Every version of Whatool since its return in 2026, newest first.</description>` +
    `<language>en</language><atom:link href="${url('/en/news/rss.xml')}" rel="self" type="application/rss+xml"/>${items.join('')}</channel></rss>`;
  return new Response(xml, { headers: { 'Content-Type': 'application/rss+xml; charset=utf-8' } });
};
