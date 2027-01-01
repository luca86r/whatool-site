// Il sito di Whatool (#4): HTML statico, una cartella per pagina, percorsi per lingua (/en/…, #3).
import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';
import fogli from './scripts/fogli.mjs';
import radice from './scripts/radice.mjs';
import { LANG_LIST, SITE_LANGS, translations } from './src/lib/site.ts';

const site = 'https://whatool.lucarubin.com';
// nella sitemap ogni pagina elenca le sue traduzioni: gli slug sono tradotti, quindi le coppie le dà il sito (src/lib/site.ts)
const serialize = (item) => {
  const links = translations(new URL(item.url).pathname).map((a) => ({ lang: SITE_LANGS[a.lang].html, url: site + a.path }));
  return links.length ? { ...item, links } : item;
};

export default defineConfig({
  site,
  trailingSlash: 'always',
  build: { format: 'directory' },
  i18n: { defaultLocale: 'en', locales: LANG_LIST, routing: { prefixDefaultLocale: true, redirectToDefaultLocale: false } },
  // la radice è sempre la home inglese, senza rimandi e senza guardare la lingua del browser: la lingua si cambia nel piè di
  // pagina (#3). La fa radice(), dopo fogli()
  integrations: [mdx(), sitemap({ filter: (page) => !page.endsWith('/404/'), serialize }), fogli(), radice()],
});
