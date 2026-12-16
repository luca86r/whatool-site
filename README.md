# whatool-site

Sito web di [Whatool](https://apps.apple.com/app/id818579485), l'app iOS per leggere e cercare le chat esportate da WhatsApp. Il lavoro è tracciato nelle [issue](https://github.com/luca86r/whatool-site/issues).

## Il sito

Il sito è fatto con [Astro](https://astro.build) e produce HTML statico in `dist/`. Serve Node 22 o più recente.

```sh
npm install
npm run dev        # il sito in locale, su http://localhost:4321/en/
npm run build      # costruisce dist/
npm run controlla  # controlla dist/: link, ancore, token di campagna, testi alternativi
npm run check      # controlla tipi e componenti
npm run rendering  # apre dist/ in Chromium, Firefox e WebKit: sovrapposizioni, scorrimento di lato, immagini, titolo fermo
```

Dove stanno le cose:

- `src/pages/en/`: le pagine in inglese, una per indirizzo (`/en/`, `/en/guide/`, `/en/faq/`…);
- `src/content/versioni/`: una nota di versione per file. **Una versione nuova dell'app è un file nuovo**, con il testo «Novità» pubblicato sull'App Store; la pagina e la riga nell'elenco delle novità si costruiscono da sole;
- `src/layouts/Base.astro` e `src/components/`: la struttura comune (barra, chiusura, piè di pagina) e i pezzi ripetuti (cattura, video, ritaglio, pulsante verso l'App Store);
- `src/lib/site.ts`: gli indirizzi delle pagine, il link all'App Store con il token di campagna, i testi alternativi delle catture;
- `public/catture/`: le catture e i video dell'app, presi dal suo piano di cattura (whatool-swift#537). Una cattura nuova con lo stesso nome entra nel sito senza toccare le pagine. Si rifanno con `python3 scripts/catture.py <cartella delle catture dell'app>`, che ricava anche i ritagli (`RITAGLI`, alla risoluzione delle catture);
- `public/css/`: i fogli del sito, ricavati dalle pagine approvate in `design/impianti/c/`;
- `public/assets/`: il kit di design (taste-skill), caricato così com'è;
- `design/`: i lavori di design approvati, da cui il sito è stato portato.

I controlli girano a ogni pull request (`.github/workflows/controlli.yml`). Il sito si pubblica su https://whatool.lucarubin.com a ogni unione in master (`pubblica.yml`, #18).

## Licenza

Il **codice** del sito è sotto licenza MIT. I **contenuti** (testi, traduzioni, screenshot, immagini, video) e il **marchio** Whatool sono di Luca Rubin, tutti i diritti riservati. Dettagli in [LICENSE](LICENSE).

## Il rendering nei browser

`tests/rendering.spec.ts` (Playwright) apre ogni pagina costruita in Chromium, Firefox e WebKit, il motore di Safari, a sei finestre da 1440×900 a 320×568. Controlla che nessun contenuto finisca sopra un altro o fuori dalla sua sezione, che niente scorra di lato, che ogni immagine arrivi e che il titolo dello hero resti fermo dopo l'entrata. Gira a ogni pull request, un motore per lavoro. In locale serve una volta `npx playwright install chromium firefox webkit`, poi `npm run build && npm run rendering`. WebKit è vicino a Safari ma non identico: una cosa vista solo in Safari va guardata anche lì.
