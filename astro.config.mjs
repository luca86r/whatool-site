// Il sito di Whatool (#4): HTML statico, una cartella per pagina, percorsi per lingua (/en/…, #3).
import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';
import fogli from './scripts/fogli.mjs';

export default defineConfig({
  site: 'https://whatool.lucarubin.com',
  trailingSlash: 'always',
  build: { format: 'directory' },
  i18n: { defaultLocale: 'en', locales: ['en'], routing: { prefixDefaultLocale: true, redirectToDefaultLocale: false } },
  // la radice porta alla lingua di partenza; la scelta della lingua del visitatore arriva con #3
  redirects: { '/': '/en/' },
  integrations: [mdx(), sitemap({ filter: (page) => !page.endsWith('/404/') }), fogli()],
});
