# Struttura del sito

Passo 1 del percorso (#22), issue #19. Dice **quali pagine esistono, a che URL, che cosa contiene ciascun modello e dove sta ogni invito all'app**. Non dice come appaiono (#5) né le parole esatte (#20). Principi e regole stanno in [`docs/percorso.md`](../docs/percorso.md).

## 1. Chi arriva, e cosa cerca

Il sito vive soprattutto di ricerche, quindi la struttura parte da quelle. I suggerimenti di Google (inglese, letti il 06-12-2026) mostrano cinque intenzioni, tutte coperte da ciò che l'app fa davvero:

| Intenzione | Ricerche suggerite da Google | Cosa offre Whatool | Pagina d'arrivo |
|---|---|---|---|
| **Leggere un export** (la più vicina al download) | *whatsapp chat viewer* (… txt, zip, offline, free), *read exported whatsapp chat* (… zip file, on iphone), *app to read exported whatsapp chat*, *whatsapp export zip viewer* | È esattamente questo: apre il `.zip` e il `.txt` di WhatsApp | Home, articolo «Open an exported chat» |
| **Esportare** (la più cercata) | *how to export whatsapp chat* (… on iphone, on android, with media, from android to iphone, history) | Il passo prima dell'app: il punto naturale per proporla | Articoli «Export on iPhone», «Export on Android» |
| **Cercare in una chat** | *search whatsapp chat* (… by date, by person, for word), *search whatsapp chat history by date* | Ricerca per parola, mittente, data; salto al giorno | Articoli di ricerca, sezione della home |
| **Ritrovare vecchi messaggi** | *find old whatsapp messages* (… iphone), *search old whatsapp messages*, *find old whatsapp chats* | Un export resta leggibile e cercabile per sempre, anche senza il telefono di allora | Articolo «Find old messages» |
| **Cambiare telefono** | *export whatsapp chat from android to iphone*, *get old whatsapp messages on new phone* | Un export da Android si apre su iPhone | Articolo «Export on Android» |

Le stesse forme compaiono in italiano (*esportare chat whatsapp iphone*, *cercare messaggi whatsapp per data*): la struttura vale per ogni lingua.

**Cosa non promettiamo**, anche se è cercato: esportare in PDF (l'app non lo fa), recuperare messaggi cancellati (Whatool legge solo ciò che è stato esportato), Viber (non ha più un export: spec `promesse-di-supporto` dell'app). Dove un articolo tocca questi temi, lo dice con onestà.

**Conseguenza per la struttura:** la home è la pagina del marchio, ma **le porte d'ingresso sono gli articoli della guida**. Ogni articolo è progettato come pagina di conversione.

## 2. Sitemap

Tutte le pagine stanno sotto il prefisso della lingua. Gli URL sono quelli inglesi; le altre lingue (#3) traducono anche lo slug (vedi «Domande per Luca»).

```
/                                  → rimanda a /en/ o alla lingua del browser (x-default: /en/)
/en/                               Home
/en/guide/                         Indice della guida
  Uscire da WhatsApp
  /en/guide/export-whatsapp-chat-iphone/
  /en/guide/export-whatsapp-chat-android/
  /en/guide/export-line-chat/
  Leggere e cercare
  /en/guide/open-exported-whatsapp-chat/
  /en/guide/search-whatsapp-chat/            per parola, persona, data
  /en/guide/find-old-whatsapp-messages/
  /en/guide/merge-whatsapp-chats/
  Account e aiuto
  /en/guide/remove-ads-and-restore-purchases/
  /en/guide/troubleshooting/
/en/faq/                           FAQ
/en/news/                          Novità (indice)
  /en/news/whatool-2-5/            una pagina per versione, dalla 2.0
/en/support/                       Supporto e contatti
/en/privacy/                       Privacy: app + sito, preferenze cookie
/en/legal/                         Note legali: marchi, licenza, crediti
/en/press/                         Press kit (dopo il lancio, #17)
/404                               Pagina non trovata, per lingua
```

File tecnici, generati: `sitemap-index.xml` con le alternative di lingua, `robots.txt`, `rss.xml` delle novità per lingua, un'immagine di anteprima per pagina, `CNAME`.

**Al lancio:** home, guida (i nove articoli sopra, il primo da scrivere è «Export on iPhone», campione in #20), FAQ, novità dalla 2.0, supporto, privacy, note legali, 404. **Dopo:** press kit, video, altri articoli scelti dai dati di Search Console.

## 3. Navigazione

- **Header:** logo Whatool → home · Guide · FAQ · Support · pulsante «Get the app» (sul desktop porta al badge con il QR, su iPhone all'App Store). News sta nel footer: serve a chi già conosce l'app, non a chi arriva.
- **Footer:** colonne Guide (gli articoli principali), Help (FAQ, Support, Restore purchases), About (News, Press, lucarubin.com), riga legale (Privacy, Legal, preferenze cookie, ©), selettore della lingua.
- **Collegamenti trasversali:** ogni articolo rimanda a 2–3 articoli vicini nel percorso (export → open → search); le FAQ rimandano agli articoli; la home ai tre articoli di «Come funziona».

## 4. Modelli di pagina

Le sezioni di ogni modello, nell'ordine. ★ indica un invito all'app (la mappa completa è al §6).

### Home
Una sezione per schermata, come chiede la skill taste.

1. **Hero** ★ — cosa fa l'app e per chi, un fatto concreto (gratis · tutto sul dispositivo · iPhone e iPad), badge App Store (+ QR sul desktop). L'interfaccia vera: una chat in cui la ricerca evidenzia i risultati.
2. **How it works** — tre passi: esporti da WhatsApp → scegli Whatool dal foglio di condivisione → cerchi. Ogni passo porta al suo articolo.
3. **Search** — per parola, per persona, per data, salto al giorno. È il momento animato della pagina.
4. **Merge** — più chat in una sola linea del tempo.
5. **Private by design** — le chat restano sul dispositivo, niente server, funziona offline. Rimando alla privacy.
6. **Keep what matters** — un telefono che non hai più, una chat svuotata, una persona che non c'è più.
7. **Price** — gratis, acquisti opzionali per togliere la pubblicità e alzare i limiti; valutazione App Store se reale e favorevole (#20).
8. **Questions** — 4 FAQ, link alla pagina completa.
9. **Close** ★ — invito finale con badge (+ QR).

### Indice della guida
Titolo e una riga · i tre gruppi di articoli (come in sitemap), ognuno con il suo titolo-domanda · card dell'app ★.

### Articolo della guida (modello di conversione)
1. Breadcrumb (Guide › gruppo)
2. **Titolo come la domanda che si cerca** («How to export a WhatsApp chat on iPhone»)
3. **Risposta breve** in 2–3 righe sopra la piega: chi cerca ha la risposta subito, ed è il formato che Google estrae
4. Passi numerati, con le **etichette esatte** che WhatsApp mostra nella lingua della pagina (fonte: FAQ di WhatsApp, regola dell'app)
5. **Card dell'app ★ nel punto in cui il lettore ha il file in mano** («Now open it in Whatool»): è il momento di massima pertinenza, non la fine della pagina
6. Cosa può andare storto (breve)
7. Articoli collegati
8. Invito finale ★
9. Su iPhone: barra fissa ★ (vedi §5)

### FAQ
Domande raggruppate (L'app · Privacy · Import · Acquisti), risposte brevi con link all'articolo che approfondisce, dati strutturati `FAQPage`, invito finale ★.

### Novità
- **Indice:** versioni in ordine, data e una riga ciascuna.
- **Versione:** numero e data, note di rilascio (dal repo dell'app), screenshot se la versione cambia l'aspetto, invito ★ («Get the update»).

### Supporto
Prima di scrivere (guida e FAQ più consultate) · email `whatool@lucarubin.com` con cosa includere (versione dell'app e di iOS, dispositivo, cosa è successo) · ripristino acquisti · segnalare un problema sui marchi.

### Privacy
Due blocchi chiari: **l'app** (cosa tratta, link all'informativa iubenda) e **il sito** (#8), pulsante per le preferenze cookie. In testa la frase che conta: le chat non lasciano il dispositivo.

### Note legali
Marchi (WhatsApp e LINE dei rispettivi titolari, nessuna affiliazione) · licenza del repository · crediti · autore e contatto.

### 404
Messaggio breve · link a home, guida, FAQ · invito ★.

## 5. Percorsi per dispositivo

| Chi | Cosa vede | Perché |
|---|---|---|
| **iPhone / iPad, Safari** | Smart App Banner di sistema in cima; badge nella pagina; barra fissa in basso quando il badge della hero è uscito dallo schermo | Un tocco all'App Store, sempre a portata di pollice |
| **iPhone / iPad, browser interni** (app Google, Instagram, Gmail) | Come sopra, senza Smart App Banner (lo mostra solo Safari) | La barra fissa copre chi il banner non lo vede |
| **Computer** | Badge + **QR code** nella hero e nella chiusura; il pulsante dell'header porta al QR | Da computer non si installa: si inquadra col telefono |
| **Android** | Una riga accanto al badge: Whatool è per iPhone e iPad, e l'articolo «Export on Android» spiega come portarci le chat | Onestà verso chi non può installare, senza nascondere l'app a chi ha anche un iPad |

## 6. Mappa degli inviti all'app

Ogni link all'App Store è `https://apps.apple.com/app/id818579485?pt=<provider>&ct=<token>&mt=8`. Il **token di campagna** (`ct`, massimo 40 caratteri) dice ad App Store Connect da dove è arrivato il download; l'**evento GA4** `app_store_click` lo dice ad Analytics, con i parametri `lang`, `page_type`, `position`.

| Dove | `position` | `ct` (esempio in inglese) |
|---|---|---|
| Home, hero | `hero` | `en-home-hero` |
| Home, chiusura | `close` | `en-home-close` |
| Articolo, card nel testo | `inline` | `en-guide-inline` |
| Articolo, chiusura | `close` | `en-guide-close` |
| Barra fissa su iPhone (ogni pagina) | `sticky` | `en-<page_type>-sticky` |
| Header «Get the app» | `header` | `en-<page_type>-header` |
| QR code | `qr` | `en-<page_type>-qr` |
| Indice guida, FAQ, novità, 404 | `card` / `close` | `en-<page_type>-close` |

`page_type` ∈ `home`, `guide`, `faq`, `news`, `support`, `404`. Il dettaglio per singolo articolo lo dà GA4 (URL della pagina); il token resta per tipo, per non superare i 40 caratteri. Lo Smart App Banner non accetta un token: i suoi download si distinguono al più come provenienza web, non per posizione.

## 7. Regole di contenuto che la struttura impone

- **Si nominano solo WhatsApp e LINE**, che oggi hanno un export (spec `promesse-di-supporto` dell'app).
- **Le etichette di WhatsApp si citano come appaiono**, nella lingua della pagina, da fonte ufficiale, non a memoria.
- **Niente logo né interfaccia di WhatsApp ridisegnata**; negli articoli si mostra Whatool, e i passi dentro WhatsApp si descrivono a parole (vedi «Domande per Luca»).
- **Ogni pagina ha un solo titolo `h1`** che corrisponde a una ricerca reale, e una descrizione per i motori di ricerca scritta a mano.

## 8. Dal sito attuale

Il sito personale ha la pagina dell'app (`/en/app/whatool/`, `/it/app/whatool/`), la documentazione (`/…/documentazioni/documentazione-whatool/`) e **una quindicina di post** sulle versioni (es. `/en/whatool-1-14/`, `/en/whatool-1-3-aggiunge-il-supporto-a-line/`). Destinazioni proposte per i redirect (#15):

| Da lucarubin.com | A |
|---|---|
| pagina dell'app | home nella stessa lingua |
| documentazione | indice della guida |
| post di versione | indice delle novità (le versioni prima della 2.0 non si ripubblicano) |

## Domande per Luca

1. **Slug tradotti** nelle altre lingue (`/it/guida/esportare-chat-whatsapp-iphone/`) o inglesi ovunque (`/it/guide/export-whatsapp-chat-iphone/`)? Consiglio **tradotti**: aiutano la ricerca nella lingua e costano solo una riga per articolo.
2. **Smart App Banner + barra fissa** su iPhone Safari: entrambi (consiglio: il banner è di sistema e discreto, la barra copre i browser interni) o solo uno?
3. **Screenshot di WhatsApp negli articoli**: consiglio di **non** usarli (interfaccia e marchio di terzi, e invecchiano a ogni aggiornamento di WhatsApp) e di descrivere i passi a parole, con le etichette esatte. Ti va bene?
4. **Gli articoli al lancio**: i nove proposti ti convincono, o ne togli/aggiungi qualcuno?
5. **News al lancio**: dalla 2.0 in poi, o la sezione nasce con la prossima versione?
