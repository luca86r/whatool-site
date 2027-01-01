// La radice del sito è la home inglese, senza rimandi (#3). GitHub Pages non fa reindirizzamenti dal server: la pagina che
// Astro genera per `redirects` è bianca, con un link, e con una connessione lenta si vede prima che il browser cambi pagina.
// Qui / è la stessa pagina di /en/, copiata dopo la costruzione: l'indirizzo che conta per i motori di ricerca resta /en/
// (canonical e hreflang), e dalla home si naviga come sempre. Va dopo fogli(), che riscrive i fogli di stile della testa.
import { copyFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';

export default function radice() {
  return {
    name: 'whatool-radice',
    hooks: {
      // in sviluppo: / risponde con la pagina di /en/
      'astro:server:setup': ({ server }) => {
        server.middlewares.use((req, _res, next) => { req.url = req.url?.replace(/^\/(?=\?|$)/, '/en/'); next(); });
      },
      'astro:build:done': async ({ dir, logger }) => {
        const root = fileURLToPath(dir);
        await copyFile(`${root}en/index.html`, `${root}index.html`);
        logger.info('/ è la home inglese, uguale a /en/');
      },
    },
  };
}
