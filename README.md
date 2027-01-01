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
```

Dove stanno le cose:

- `src/views/`: il modello di ogni pagina, uno solo per tutte le lingue. `src/pages/[lang]/[...path].astro` lo costruisce per ogni lingua, agli indirizzi di `src/lib/site.ts` (`SLUGS`). Hanno una lingua sola le novità (`src/pages/en/news/`) e la 404;
- `src/i18n/<lingua>.ts`: i testi delle pagine. L'originale è `en.ts`; una traduzione ha lo stesso tipo, quindi una chiave che manca ferma `npm run check`;
- `src/content/guida/<lingua>/`: un articolo della guida per file, in MDX. Lo impagina `src/views/Article.astro`, con i componenti di `src/components/guida/` (la card dell'app, le figure, i passi). I link fra articoli si scrivono `guide:<articolo>`, quello all'App Store `store:`;
- `src/content/versioni/`: una nota di versione per file. **Una versione nuova dell'app è un file nuovo**, con il testo «Novità» pubblicato sull'App Store; la pagina e la riga nell'elenco delle novità si costruiscono da sole;
- `src/layouts/Base.astro` e `src/components/`: la struttura comune (barra, chiusura, piè di pagina) e i pezzi ripetuti (cattura, video, ritaglio, pulsante verso l'App Store);
- `src/lib/site.ts`: gli indirizzi delle pagine, il link all'App Store con il token di campagna, i testi alternativi delle catture;
- `public/catture/`: le catture e i video dell'app, presi dal suo piano di cattura (whatool-swift#537). Una cattura nuova con lo stesso nome entra nel sito senza toccare le pagine. Si rifanno con `python3 scripts/catture.py <cartella delle catture dell'app>`, che ricava anche i ritagli (`RITAGLI`, alla risoluzione delle catture). Le immagini sono WebP: serve `cwebp` (`brew install webp`);
- `public/css/`: i fogli del sito, ricavati dalle pagine approvate in `design/impianti/c/`;
- `public/assets/`: il kit di design (taste-skill), caricato così com'è;
- `design/`: i lavori di design approvati, da cui il sito è stato portato.

I controlli girano a ogni pull request (`.github/workflows/controlli.yml`). Il sito si pubblica su https://whatool.lucarubin.com a ogni unione in master (`pubblica.yml`, #18).

## Licenza

Il **codice** del sito è sotto licenza MIT. I **contenuti** (testi, traduzioni, screenshot, immagini, video) e il **marchio** Whatool sono di Luca Rubin, tutti i diritti riservati. Dettagli in [LICENSE](LICENSE).

## Il rendering nei browser

`tests/rendering.spec.ts` (Playwright) apre ogni pagina costruita in Chromium, Firefox e WebKit, il motore di Safari, a sei finestre da 1440×900 a 320×568. Controlla che nessun contenuto finisca sopra un altro o fuori dalla sua sezione, che niente scorra di lato, che ogni immagine arrivi e che il titolo dello hero resti fermo dopo l'entrata. Gira nella pipeline, a ogni pull request e a ogni push su master, un motore per lavoro (`controlli.yml`): i browser li scarica la CI, sul proprio computer non serve installare niente. Se un controllo fallisce, il rapporto con le tracce si scarica dalla pagina del lavoro (Artifacts). WebKit è vicino a Safari ma non identico: una cosa vista solo in Safari va guardata anche lì.

## Aggiungere una lingua

1. Una riga in `SITE_LANGS` e i suoi indirizzi in `SLUGS` (`src/lib/site.ts`).
2. I testi in `src/i18n/<lingua>.ts` (e la riga in `src/i18n/index.ts`) e gli otto articoli in `src/content/guida/<lingua>/`, dall'inglese approvato, con il glossario di `design/testi/glossario.md` e il revisore (`docs/percorso.md`, «Lingue e traduzioni»).
3. Le catture in quella lingua, con gli stessi nomi: `python3 scripts/catture.py <cartella delle catture>/<lingua> <lingua>` le mette in `public/catture/<lingua>/`. Quelle che mancano restano in inglese. Le altezze dei ritagli vanno riguardate: dove un testo più lungo sposta le righe, si correggono in `RITAGLI_LINGUA`.

Il selettore nel piè di pagina, `hreflang`, la sitemap e i codici QR seguono da soli; `npm run controlla` verifica che ogni pagina e le sue traduzioni si dichiarino a vicenda.

## Motori di ricerca e condivisione

- `public/robots.txt` dichiara la sitemap (`sitemap-index.xml`, generata da `@astrojs/sitemap`); `public/manifest.webmanifest` e le icone stanno accanto.
- `public/google231bc40605041302.html` prova a Google Search Console che il sito è di Luca: non si toglie, altrimenti si perde l'accesso ai dati (#6).
- Dati strutturati: `MobileApplication` nella home, `FAQPage` nella FAQ, `BreadcrumbList` dove ci sono le briciole (prop `crumbs` di `Base.astro`: l'articolo della guida, le pagine delle versioni).
- Il feed delle novità è `/en/news/rss.xml` (`src/pages/en/news/rss.xml.ts`), costruito dalle note in `src/content/versioni/`.
- **Codici QR**: nascono alla costruzione (`src/pages/qr/`), uno per tipo di pagina, con il token di campagna `<lingua>-<pagina>-qr`; `npm run controlla` li rilegge uno per uno.
- **Foto delle pagine**: a ogni pull request `scripts/foto.mjs` fotografa per intero ogni pagina a 1440, 768 e 390 px; si scaricano dalla pagina del lavoro «Controlli» (Artifacts, «foto»).
- **Anteprime di condivisione**: ogni pagina dichiara in `og:image` la foto del proprio primo schermo, 1200×630, in `/anteprime/`. Le fa `scripts/anteprime.mjs` nella pipeline, alla pubblicazione, così restano sempre uguali alla pagina; nel repository non ci sono.
- **Velocità**: i font sono del sito (`public/fonts/`, `css/font.css`), non di Google Fonts; alla costruzione i fogli della testa diventano un file comune a tutte le pagine più uno della pagina (`scripts/fogli.mjs`, minificati); le catture sono WebP.
- **Lighthouse** (`lighthouserc.json`) gira nella pipeline sulle pagine principali, su telefono: accessibilità, buone pratiche e SEO devono stare sopra 0,9, le prestazioni avvisano.
