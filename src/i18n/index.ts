// I testi del sito, per lingua (#3). L'originale è l'inglese (en.ts), approvato da Luca: una traduzione ha le stesse chiavi
// e lo stesso tipo, quindi un testo che manca ferma `npm run check`. Gli articoli della guida stanno in src/content/guida/.
import { guidePath, pagePath, whichPage, type GuideKey, type Lang, type Section } from '../lib/site';
import { en, type Strings, type To } from './en';
import { es } from './es';
import { it } from './it';
import { pt } from './pt';
import { de } from './de';
import { fr } from './fr';
import { id } from './id';
import { ar } from './ar';
import { tr } from './tr';

export const STRINGS: Record<Lang, Strings> = { en, es, it, pt, de, fr, id, ar, tr };

/** La lingua di una pagina e i suoi testi, dal suo indirizzo: `const { lang, t } = locale(Astro.url.pathname)`. */
export const locale = (pathname: string) => {
  const { lang } = whichPage(pathname);
  return { lang, t: STRINGS[lang] };
};

/** Una frase con un pezzo fra parentesi quadre (un link, un'evidenziazione): prima, dentro, dopo. */
export const parts = (text: string): [string, string, string] => {
  const [before, inside = '', after = ''] = text.split(/[[\]]/);
  return [before, inside, after];
};

/** L'indirizzo di un link scritto nei testi: «guide:export#ancora» un articolo, «privacy» una pagina. */
export const linkTo = (lang: Lang, to: To) => {
  if (!to.startsWith('guide:')) return pagePath(lang, to as Section);
  const [key, hash] = to.slice(6).split('#');
  return guidePath(lang, key as GuideKey) + (hash ? `#${hash}` : '');
};
