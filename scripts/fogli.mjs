// I fogli di stile della testa in uno o due file, alla costruzione (#6). Le pagine caricano una quindicina di fogli
// (il kit in public/assets, i fogli del sito in public/css): uno per richiesta, ognuno blocca la prima pittura, e sul
// telefono si sente. Dopo `astro build`, per ogni pagina di dist:
// - i fogli che tutte le pagine caricano per primi, nello stesso ordine, diventano un file solo, uguale per tutte, che il
//   browser tiene in cache passando da una pagina all'altra;
// - i fogli propri della pagina, che seguono, un secondo file.
// I file nuovi sono minificati e hanno nel nome l'impronta del contenuto (/css/f-<impronta>.css). L'ordine non cambia, e
// non si tocca nient'altro: i fogli in fondo al corpo (la regia, i fondi alternati) restano dove sono, perché devono venire
// dopo quelli che i momenti del kit aggiungono da soli. In sviluppo (npm run dev) le pagine caricano i fogli separati.
import { readFile, writeFile, readdir } from 'node:fs/promises';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';
import { transform } from 'lightningcss';

const LINK = /<link rel="stylesheet" href="(\/[^"]+\.css)">/g;

/** I fogli di sito della testa di una pagina: [tag, percorso], nell'ordine. */
const fogliDellaTesta = (html) => [...html.slice(0, html.indexOf('</head>')).matchAll(LINK)].map((m) => [m[0], m[1]]);

export default function fogli() {
  return {
    name: 'whatool-fogli',
    hooks: {
      'astro:build:done': async ({ dir, logger }) => {
        const root = fileURLToPath(dir);
        const pages = [];
        for (const file of await readdir(root, { recursive: true })) {
          if (!file.endsWith('.html')) continue;
          const html = await readFile(join(root, file), 'utf8');
          const links = fogliDellaTesta(html);
          if (links.length) pages.push({ file, html, links });
        }
        if (!pages.length) return;

        // i fogli comuni: il tratto iniziale uguale in tutte le pagine
        let common = pages[0].links.map(([, href]) => href);
        for (const { links } of pages) {
          let n = 0;
          while (n < common.length && links[n]?.[1] === common[n]) n++;
          common = common.slice(0, n);
        }

        const made = new Map();   // elenco di fogli → percorso del file unito
        const bundle = async (hrefs) => {
          const key = hrefs.join(' ');
          if (made.has(key)) return made.get(key);
          const css = (await Promise.all(hrefs.map((h) => readFile(join(root, h), 'utf8')))).join('\n');
          const { code } = transform({ filename: 'f.css', code: Buffer.from(css), minify: true });
          const href = `/css/f-${createHash('sha256').update(code).digest('hex').slice(0, 10)}.css`;
          await writeFile(join(root, href), code);
          made.set(key, href);
          logger.info(`${href}: ${hrefs.length} fogli, ${Math.round(css.length / 1024)} → ${Math.round(code.length / 1024)} KB`);
          return href;
        };

        for (const { file, html, links } of pages) {
          const groups = [links.slice(0, common.length), links.slice(common.length)].filter((g) => g.length);
          let out = html;
          for (const group of groups) {
            const href = await bundle(group.map(([, h]) => h));
            // il file unito al posto del primo foglio del gruppo; gli altri tolti, con l'a capo che li seguiva
            out = out.replace(group[0][0], `<link rel="stylesheet" href="${href}">`);
            for (const [tag] of group.slice(1)) out = out.replace(new RegExp(tag.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\n?'), '');
          }
          await writeFile(join(root, file), out);
        }
        logger.info(`${pages.length} pagine: fogli della testa uniti in ${made.size} file`);
      },
    },
  };
}
