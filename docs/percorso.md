# Percorso del sito di Whatool

Questo file dice **come** si lavora al sito: l'approccio deciso con Luca e i principi che valgono per ogni passo. **Cosa** c'è da fare, e a che punto siamo, sta nelle issue: la traccia è la #22, fissata in cima alle issue, con i passi come sotto-issue in ordine.

Si rilegge prima di cominciare ogni passo. Quando una decisione cambia l'approccio, si aggiorna qui, con la data e l'issue in cui è stata presa.

## Lo scopo

Il sito esiste per **portare download dell'app** e, in secondo luogo, per ospitare le risorse che l'app richiede (privacy, supporto, guida, FAQ, novità). Ogni scelta di design si misura su quanto aiuta chi arriva a capire l'app e a scaricarla.

**È un sito promozionale** (Luca, 11-12-2026, #21): l'obiettivo è vendere più copie possibile dell'app e portare il massimo dei ricavi. Ogni testo e ogni pagina, in ogni ambito, si giudicano su questo. Un'informazione vera ma che frena il download non va sulle pagine che promuovono.

## La sequenza (decisa il 06-12-2026)

Un passo comincia solo quando Luca ha approvato il precedente.

1. **Struttura** (#19): sitemap, modelli di pagina, percorsi di conversione.
2. **Testi** (#20): in inglese, home e un articolo della guida, prima della grafica.
3. **Tre impianti grafici** (#5): home + articolo, sulla tavola; Luca sceglie.
4. **Estensione** (#21): l'impianto scelto su tutti i modelli di pagina.
5. **Implementazione** (#4 e seguenti): Astro porta un design già approvato, non lo inventa.

Le parti tecniche (DNS, Analytics, SEO) si fanno nella fase di implementazione.

## Principi di conversione

- **L'ingresso principale è la guida, non la home.** Chi cerca su Google come esportare o ritrovare una chat WhatsApp atterra su un articolo: ogni articolo è una pagina di conversione, con l'invito all'app nel testo e la barra fissa su iPhone.
- **Un percorso per dispositivo.**
  - iPhone e iPad: un tocco all'App Store (Smart App Banner, barra fissa).
  - Computer: badge + QR code.
- **La privacy è l'argomento più forte** e sta in alto: le chat restano sul dispositivo, niente server, funziona offline.
- **Si misurano i download, non i visitatori** (Luca, 18-12-2026, #7). Ogni link all'App Store porta un token di campagna `ct` per posizione (#9), e i download si leggono in App Store Connect. Per il momento il sito non raccoglie statistiche: niente Google Analytics, niente cookie, niente banner.
- **Solo iPhone e iPad.** L'app è per iOS e il sito parla di quel contesto: nessun riferimento ad Android (decisione del 06-12-2026).
- **Niente di inventato.** Nessuna recensione, cifra o testimonianza falsa. La valutazione App Store si usa solo se reale, letta con lo strumento in `whatool/pm/tools`.

## Regole dei testi (decisa il 06-12-2026)

Senza revisione i testi escono di qualità bassa. Perciò **ogni testo destinato al sito passa da una revisione di marketing prima di essere proposto a Luca**: home, guida, FAQ, novità, titoli e descrizioni per i motori di ricerca, pulsanti.

- **Il revisore è indipendente**: un agente distinto da chi ha scritto il testo, che riceve il testo, questo file (scopo, principi di conversione, regole) e la scheda dei fatti, e non la conversazione in cui il testo è nato.
- **Il suo mandato è vendere** (ampliato l'11-12-2026, #21): è il massimo esperto di marketing e mette il suo giudizio da tutti i punti di vista, non solo sull'esattezza. Si accerta che il sito sia al top per essere pubblicato e per portare più download e ricavi possibile: chiarezza della proposta nei primi secondi, rilevanza per chi arriva da una ricerca, forza dell'invito all'app, credibilità, voce, e ciò che frena. Non lascia passare nulla che scoraggi il download. Segnala anche ciò che manca, e giudica le pagine nel loro insieme, non frase per frase.
- **La scheda dei fatti è un limite, non un elenco di cose da dire**: nessun testo afferma più di quanto i fatti dicano, ma un fatto non entra in una pagina solo perché è vero.
- **Pubblicità, acquisti in-app, limiti della versione gratuita e prezzi** (Luca, 11-12-2026, #21) non compaiono sulle pagine che promuovono: home, novità, note legali, articoli della guida. Stanno solo dove qualcuno li cerca: la pagina privacy (pubblicità e statistiche vanno dichiarate), il ripristino degli acquisti nel supporto e nella guida, e la FAQ se l'esperto di marketing lo ritiene utile. La scheda dell'app dice «Free on the App Store».
- **Ogni correzione si verifica prima di accoglierla**: se il revisore afferma un fatto sull'app, su WhatsApp o sul mercato, si controlla alla fonte. Un revisore può avere torto, e lo si è misurato nelle traduzioni dell'app.
- **A Luca arriva il testo rivisto**, con l'elenco delle osservazioni del revisore: accolte, respinte e perché.
- Si aggiunge il controllo automatico `copy-lint` della skill taste, che non sostituisce la revisione.

## Lingue e traduzioni (deciso il 18-12-2026, #3)

- **Nove lingue, in quest'ordine**: inglese (l'originale); poi spagnolo, italiano e portoghese brasiliano; poi tedesco, francese e indonesiano; infine arabo e turco. Sono le lingue dell'app tranne il vietnamita, per ora fuori. Una lingua che l'app non parla non entra nel sito.
- **`/` è la home inglese**, la stessa pagina di `/en/`: nessun reindirizzamento, né fisso né in base al browser (`scripts/radice.mjs`). La lingua si cambia con un selettore, e ogni pagina dichiara le sue traduzioni (`hreflang`).
- **Si traduce solo un testo inglese già approvato da Luca.** Prima si finisce la guida in inglese (#11).
- **Ogni traduzione passa da un revisore indipendente**, uno per lingua, che non ha tradotto. Verifica che sia corretta e coerente con il contesto dell'app. Riceve l'originale inglese, la posizione di ogni testo nella pagina, i testi dell'app in quella lingua e il glossario; restituisce per ogni testo un esito, la retrotraduzione e la correzione. Le decisioni si scrivono in `design/testi/`.
- **Il glossario viene da fonti**: i termini di iOS da iOS, le etichette di WhatsApp dalla sua guida ufficiale in quella lingua, i nomi delle funzioni dall'app e dalla scheda dello store. Un'etichetta senza fonte non si cita: si descrive l'azione. È il metodo di `whatool-swift/docs/repo.md`.

## Regole del design

- **Skill taste** (`taste-skill:design-taste-frontend`), tipo di pagina *software*, con il suo gate superato a ogni larghezza.
- **Revisione di design indipendente** (decisa l'11-12-2026, #21): il gate della skill verifica regole (altezze, margini, contrasto), non dice se il lavoro è il migliore possibile. Perciò ogni insieme di pagine, prima di andare a Luca, passa da un esperto di design: un agente distinto, che riceve le catture delle pagine vere a desktop e su iPhone, questo file e l'obiettivo, e non la conversazione. Giudica UI, UX, impatto grafico, gerarchia, accessibilità e quanto la pagina spinge al download, e segnala ciò che manca. Come per i testi, a Luca arriva l'elenco delle osservazioni: accolte, respinte e perché.
- **Palette dell'app**, non estratta a sorte: verde brand `#46c832` (chiaro) / `#26701c` (scuro), evidenziazione `#ff8000` / `#ff9f0a`, bolle e superfici dal prototipo `whatool-swift/design/prototipo/prototipo-whatool.html`.
- **Direzione C, scura** (#5, scelta da Luca il 06-12-2026): fondo quasi nero, il verde del marchio come azione, l'app in modalità scura.
- **Arancione come secondo colore** (Luca, 12-12-2026): il verde dell'app resta per marchio e azioni; l'arancione dei risultati della ricerca è il secondo colore, quello che dimostra la ricerca.
- **Catture ritagliate e ingrandite** (Luca, 12-12-2026): le catture vere di oggi si possono ritagliare o ingrandire sul dettaglio che conta (per esempio i risultati arancioni), dove il testo dell'app a dimensione intera sarebbe troppo piccolo. Si ritaglia e si ingrandisce, non si disegna sopra.
- **Un ritaglio non ha mai barra di stato né isola** (Luca, 16-12-2026, #38): un ritaglio largo che tiene ora, Dynamic Island e batteria sembra un telefono schiacciato. Decide la forma del riquadro: in un riquadro verticale o quadrato, o dove la schermata è la protagonista, il dispositivo è intero nella sua cornice, anche tagliato dal bordo inferiore del riquadro; in un riquadro largo accanto al testo, un dettaglio che parte sotto la barra di stato, tiene la barra del titolo che dice quale schermata è, ed è tagliato al confine di una riga o di un messaggio.
- **La regia della home vale per tutte le pagine** (Luca ha approvato la seconda versione della nuova home il 12-12-2026): solo fondi scuri che si alternano fra le sezioni (scuro, superficie, una banda verde dove serve), niente salvia né nebbia, chiusura scura con l'alone verde. Dove la frase parla di un dettaglio la cattura è ritagliata e ingrandita; dove parla di una schermata intera, il dispositivo resta intero. Sta in `design/impianti/genera/regia.py`.
- **Eccezione per gli articoli della guida** (Luca, 12-12-2026): l'articolo si legge in una colonna di circa 680 px, con la scheda dell'app, il pulsante e il QR fermi a lato, e il video dell'importazione subito dopo i passi. È il modello abituale delle guide pratiche e fa scorrere molto meno. Viola di proposito cinque regole del kit (una sezione per schermo, altezza di sezione, un titolo per sezione, bordi del contenitore, coppia di colonne): sugli articoli il gate non si richiede per queste regole, ma valgono tutti gli altri controlli (contrasto, testi, larghezze da 320 a 1440 px) e la revisione di design. Le altre pagine restano nelle regole del kit.
- **L'eccezione vale anche per le pagine delle versioni** (Luca, 15-12-2026): una nota di versione si legge come un articolo. Titolo, data e frase, subito le novità, la scheda dell'app ferma a lato. Oltre alle cinque regole degli articoli, non si richiede l'immagine accanto al titolo (no-visual, hero-screen, hero-fold): le catture sono della versione attuale e non possono illustrare le versioni precedenti.
- **Un'unica misura per i pulsanti** (Luca, 14-12-2026): anche il pulsante della chiusura ha la misura di tutti gli altri (44 px di altezza). L'enfasi della chiusura la danno il titolo, l'icona con l'alone e il QR.
- **Interfaccia vera dell'app, in catture vere** (decisa il 06-12-2026, al posto delle schermate rifatte in HTML, che rendevano poco). Le catture e i brevi video dell'app in scuro li produce lo sviluppo con un piano di cattura nel repository dell'app (whatool-swift#537), e li deposita nel suo perimetro, dove già stanno le catture dell'app. Il sito li va a prendere lì: niente cartelle intermedie, niente repository mescolati. Le animazioni che mostrano l'app sono quei video, non disegni. Mai un'interfaccia generica.
- **Niente logo né colori di WhatsApp**: si nomina, non si imita.
- **Le scelte visive si mostrano affiancate sulla tavola**, desktop e mobile, e sceglie Luca. Non si chiedono a parole.
- I mockup sono **in inglese**; le lingue del sito stanno in «Lingue e traduzioni».

## Il sito segue l'app (deciso il 06-12-2026)

L'app ha una roadmap con un rinnovo pesante dell'interfaccia: la 3.0, prima della submission di aprile 2027 (`whatool-swift/design/smontaggio.md`). Il sito deve seguirla senza essere ridisegnato.

- **Ogni cattura è un file sostituibile, identificato dal suo nome** (`cerca-chat`, `merge`…), non dal suo contenuto. Una cattura nuova con lo stesso nome entra nella pagina senza toccare il layout. Il sito non disegna niente sopra le catture: nessuna etichetta, freccia o evidenziazione posizionata sui pixel dell'app.
- **Le catture si rifanno a ogni versione dell'app che cambia uno schermo fotografato**, come quelle dello store. Una cattura che sparisce o cambia nome si nota nel manifesto, non nella pagina. Le catture di oggi vengono dalla 3.0 in sviluppo: si rifanno appena la 3.0 è pubblicata sullo store (decisione di Luca del 12-12-2026, #21).
- **Le cornici e i formati vengono dal dispositivo** (iPhone, iPad), non dall'interfaccia: una cattura alta o larga diversamente si adatta alla sua cornice.
- **I testi non descrivono l'interfaccia più del necessario.** Le etichette dell'app citate nella guida (per esempio «Import to Whatool») si ricontrollano a ogni versione che le cambia, insieme alle catture.

## Dove stanno le cose

| Cosa | Dove |
|---|---|
| Struttura approvata | `design/struttura.md` |
| Testi approvati | `design/testi/` |
| Impianti grafici | `design/impianti/` |
| Tavola di confronto | artifact privato di Luca (indirizzo nella #5) |
| Il sito | Astro, in `src/` (#4); comandi nel README; pubblicato su `https://whatool.lucarubin.com` (#18) |
