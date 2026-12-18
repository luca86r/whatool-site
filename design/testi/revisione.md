# Revisione di marketing dei testi, 06-12-2026

Revisore indipendente (agente distinto, istruito con `docs/percorso.md`, `design/struttura.md`, `design/testi/fatti.md` e le regole dei testi della skill taste; nessun accesso alla conversazione in cui i testi sono nati). Mandato: la conversione.

**Giudizio del revisore:** testi semplici, per lo più accurati, ben legati alle ricerche. Tre problemi di accuratezza («asks for no account», «outlives the phone», «any WhatsApp chat»), un titolo che viola le regole (con i due punti), la privacy troppo in basso. Nell'articolo mancava l'invito a installare Whatool **prima** di esportare, il momento che produce il download.

Ogni affermazione del revisore su fatti esterni è stata verificata prima di accogliere la correzione.

## Home

| # | Osservazione | Esito | Perché |
|---|---|---|---|
| H1 | La riga dei fatti deve dire che le chat restano sul dispositivo; togliere «iOS 16 or later», che cambierà | **Accolta** | La privacy è l'argomento più forte; la versione di iOS sta già sullo store. «Even with no connection» passa nel sottotitolo |
| H2 | Title tag nell'ordine delle ricerche: «Exported WhatsApp chat viewer for iPhone and iPad \| Whatool» | **Accolta** | Corrisponde alla ricerca *whatsapp chat viewer* senza far cominciare il titolo col marchio di terzi. L'h1 resta |
| H3 | Un'unica etichetta per header e barra fissa, con la gratuità: «Get Whatool free» | **Accolta** | Aggiornata anche `design/struttura.md` §3, che diceva «Get the app» |
| H4 | Passo 2: «Import to Whatool» c'è solo con l'app installata; passo 3: «light up» è una metafora | **Accolta** | Vero su entrambi i punti |
| H5 | «MERGE: several chats…» è un titolo con i due punti, vietato | **Accolta** | «MERGE puts several chats on one timeline» |
| H6 | «Asks for no account» non era nella scheda; privacy dal 5° al 3° posto; prevenire l'obiezione sulla pubblicità | **Accolta** | Verificato nel sorgente: nessun framework di accesso. L'etichetta privacy dichiara dati pubblicitari (verbale del 03-09-2026), quindi la frase «your messages are never part of them» risponde a un'obiezione reale. Aggiornati fatti e struttura §4 |
| H7 | «A phone you no longer have» lascia intendere un recupero da un telefono perso | **Accolta** | Ha ragione: Whatool apre ciò che è stato esportato. La nuova versione dà anche un motivo per agire subito (esporta prima di cambiare telefono) |
| H8 | Chiusura generica, «App Store» due volte | **Accolta** | Ora con fatti che un concorrente non può copiare: 10 lingue, sviluppatore indipendente, dal 2014 |
| H9 | Sostituire la FAQ su LINE con «Is Whatool made by WhatsApp?» | **Accolta** | È un'obiezione più grande; LINE resta nominata nella risposta |
| — | Riga «No export yet? Try the sample chat» nella hero | **Respinta** | La hero ha già due azioni e una riga di fatti; la chat di prova sta nella sezione prezzo, dove risponde al «costa?» |
| — | Testo del QR: «Scan with your iPhone or iPad camera» | **Accolta** | |

## Articolo «How to export a WhatsApp chat on iPhone»

| # | Osservazione | Esito | Perché |
|---|---|---|---|
| A1 | La meta description dice «any chat», smentita dalla sezione su Advanced Chat Privacy | **Accolta** | |
| A2 | Etichette esatte per la scelta dei media; dire a chi userà Whatool cosa scegliere | **Accolta in parte** | Il revisore proponeva «Without Media» / «Attach Media» con le maiuscole: non verificato. La guida dell'app cita “Without media”, verificata con il metodo dell'app; l'altra opzione si descrive senza citarla |
| A3 | «Every message» afferma il contrario di un limite non verificato | **Accolta** | Ora «the messages» |
| A4 | «Deleting the chat later leaves the export as it is» non era nella scheda | **Accolta** | Aggiunta alla scheda: è la natura del file, una copia |
| A5 | Due affermazioni su Advanced Chat Privacy non erano nella scheda | **Accolta** | Aggiunte alla scheda con le fonti di stampa; tutta la sezione resta **da confermare sul Help Center** prima della pubblicazione |
| A6 | La card dice «hard to read», un'opinione; manca chi ha già salvato il file | **Accolta** | |
| A7 | Invito a installare Whatool prima del passo 1 | **Accolta** | È il punto di conversione più forte dell'articolo: il lettore sta per andare in WhatsApp |
| A8 | Il badge finale non ha testo intorno | **Accolta** | |
| — | Sezione «Export or backup» | **Accolta** | Risponde a una confusione reale (anche il sottotitolo dello store dice «backup»). L'affermazione sul backup di iCloud resta **da confermare sul Help Center** |
| — | Niente dati strutturati HowTo | **Accolta** | Google non mostra più i risultati HowTo dal 2023; bastano `FAQPage` e `BreadcrumbList`, come già in #6 |

## Verifiche sull'Help Center di WhatsApp (06-12-2026)

Pagine lette con Chrome headless, perché il testo è caricato via JavaScript; fonti nella scheda dei fatti.

- **Advanced chat privacy è in corso di sostituzione con «Restricted chat».** Confermato che, quando è attiva, nessuno può esportare la chat. Non è vero che «anyone in a chat» possa attivarla: nei gruppi la attivano gli amministratori. L'articolo ora nomina Restricted chat, cita il vecchio nome e toglie la posizione dell'impostazione, che l'Help Center non indica per la nuova funzione.
- **Su iPhone le scelte per i media sono tre**: “With all media”, “With selected media…”, “Without media”. Il passo 4 le cita esatte.
- **Destinazioni**: l'Help Center fa gli esempi Message, Save to Files, Notes. Il passo 5 li usa.
- **I messaggi «visualizza una volta» non vengono esportati**: aggiunto.
- **Backup ed export**: il backup ripristina la cronologia dentro WhatsApp; un export «can't be re-imported because it's a text file and not a backup file». La sezione «Export or backup» ora dice esattamente questo.

---

## Revisione dei testi degli altri modelli di pagina (#21, 06-12-2026)

Testi in `design/testi/pagine.md`. Il revisore è un agente indipendente: ha ricevuto i testi, `docs/percorso.md` e la scheda dei fatti, non la conversazione. Venti osservazioni; quelle che affermano un fatto sono state controllate alla fonte.

### Accolte
1. **FAQ: aggiunte la ricerca e il MERGE**, le due ragioni per scaricare, che mancavano.
2. **FAQ, import:** «Install Whatool first», “Without media” e “Edit Actions…” se “Import to Whatool” non c'è, come nell'articolo approvato.
3. **Privacy, titolo:** «Your chats stay on your device» al posto di «never leave your device». La scheda dice che non vanno a un server, non che non lascino mai il dispositivo: chi tiene l'export in iCloud Drive lo smentirebbe.
4. **Pagina di versione:** l'invito parla anche a chi l'app non ce l'ha. Un solo pulsante, perché il link all'App Store serve a entrambi.
5. **Indice delle novità:** aggiunta la card dell'app, già prevista dalla mappa degli inviti.
6. **FAQ:** la prima riga dice cos'è Whatool.
7. **FAQ:** aggiunta la domanda sulla copia che resta dopo aver cancellato la chat in WhatsApp: è la ragione più urgente per esportare, e la FAQ non la diceva.
8. **Privacy: aggiunto un invito ★.** Ci arriva dalla home chi sta valutando l'app. Aggiornata la struttura: §4 e §6, e `privacy` fra i `page_type`.
9. **Indice della guida:** la card dice anche che Whatool cerca, non solo che apre.
10. **404:** «Try one of these», con in testa l'articolo sull'export, la pagina più cercata.
11. **FAQ, «Export chat» manca:** citata Advanced chat privacy, sostituita da Restricted chat ma ancora attiva dove era accesa (la formula del revisore, «called … in earlier versions», era imprecisa); il telefono principale; link all'articolo sull'export, che lo spiega.
12. **Indice della guida:** «in a chat you've exported», perché «find old messages» non faccia pensare a un recupero di messaggi cancellati.
13. **FAQ, chat di prova:** l'etichetta vera, “Try the sample chat”.
14. **Privacy:** «not even the developer» al posto di «us», che la voce ammette solo nel supporto.
16. **Pubblicità:** tolto «The ads pay for the free version», che non è nella scheda. *Verificato nel codice:* “Privacy options” riapre il modulo di consenso di Google e **compare solo dove la legge chiede il consenso**: il testo lo dice («where your region asks for consent to ads»).
17. **Indice della guida:** «Purchases and help» al posto di «Account and help», perché l'app non ha account. Aggiornata la struttura.
18. **Novità, description:** tolto il MERGE, che non è una novità di nessuna versione dalla 2.0.
19. **Novità:** «On the App Store since 2014 and rebuilt in 2026».
20. **Ripristino:** dove sta Settings (l'ingranaggio in «Your Chats») e cosa fare se l'app dice che non c'è niente da ripristinare (il messaggio esiste nell'app).

### Respinte
15. **Supporto, «Settings → “Version”»:** il revisore la riteneva citata a memoria. *Verificato:* la riga “Version” esiste nelle impostazioni (`SETTINGS…ROW_TEXT_LABEL.VERSION`); serve a chi scrive dall'email e non da “Bug report”. Resta, ed è nella scheda dei fatti.

### Nota sul controllo automatico
`copy-lint` conta sul file intero 5 frasi di contrasto («instead of», «isn't»…) contro un limite di 2. Il limite vale per pagina, e nessuna pagina ne ha più di 2: si ricontrolla pagina per pagina quando sono costruite.

---

## Revisione dei testi cambiati costruendo le pagine in C (#21, 07-12-2026)

Il controllo automatico del design ha chiesto alcuni cambi:
- **Ogni h1 nomina la categoria**: chat, WhatsApp o viewer, in 2–8 parole e al massimo 48 caratteri.
- **Ogni h2/h3 nomina una cosa**.

Costruendo le pagine sono nati anche testi nuovi: pulsanti, titoli di sezione, schede. Il revisore indipendente ha ricevuto l'elenco «prima → ora», `docs/percorso.md`, la scheda dei fatti e `pagine.md`, ma non la conversazione. Ha fatto 25 osservazioni.

### Accolte
1. **Indice della guida:** «Read and search your chats», «How to remove ads and restore purchases in Whatool», «When an exported chat won’t open». Vanno bene come sono.
2. **FAQ, h1:** «Whatool FAQ: exported WhatsApp chats on iPhone». I link che portano alla FAQ, nel supporto e nella 404, diventano «Whatool FAQ».
3. **FAQ:** «Importing a WhatsApp chat», più vicino a quello che si cerca.
4. **Niente «chat viewer» come riempitivo.** «Viewer» non è la voce dell'app, che sull'App Store si chiama «Saved Chat Search», e la riduce a un visore. I nuovi h1:
   - novità: «What’s new in Whatool, the chat search app»;
   - versione: «Whatool 2.5: what’s new for your chats»;
   - note legali: «Legal notes for the Whatool chat app»;
   - 404: «Page not found: try the Whatool chat guide».
5. **Novità:** il secondo pulsante dell'hero portava all'elenco subito sotto. Ora porta all'ultima versione: «What’s new in 2.5».
6. **Versione:** «Read the notes» diventa «All versions».
7. **Versione: un solo pulsante verde verso l'App Store, come approvato.** «Get the update» diventa un link nel testo: «Update it from the App Store», con un proprio `ct` (`en-news-update`).
8. **Supporto:** «Start with the guide and FAQ», perché la lista contiene anche la FAQ, che non è una guida.
9. **Supporto: la frase sui marchi passa nelle note legali.** Lì sta nel blocco dei marchi, con l'indirizzo scritto per intero. Sotto «Restore your purchases» la gerarchia era sbagliata.
10. **Supporto: tolta l'email rifatta in HTML** accanto a «Report a problem». Al suo posto c'è la cattura vera dei file esportati: `percorso.md` vuole catture vere, non schermate rifatte.
11. **Privacy, chiusura: «Your chats are never sent to a server.»** «Nothing is sent to a server» era falso: la versione gratuita usa AdMob e Firebase, e la scheda dei fatti dice che la promessa riguarda le chat. Era l'osservazione più importante.
12. **Privacy:** «Your exported chats» e «Your choices about ads».
13. **Note legali:** «license» e «website» ovunque, come nel resto del sito, che usa l'inglese americano. Titoli: «Whatool website license», «Fonts on the Whatool website», «Who makes Whatool».
14. **404: un solo invito.** Il titolo della chiusura è l'invito approvato, «Looking for a way to read an exported chat?», e non c'è più la seconda chiusura presa dalla home. Il pulsante dell'hero ha un suo `ct` (`en-404-hero`): prima aveva lo stesso della chiusura.
15. **Supporto: tolta la riga «Free on the App Store · …»** sotto pulsanti che non portano all'App Store.

### Accolte in parte
16. **Note legali, gerarchia:** il revisore proponeva tre h2. Ma il sistema vuole un solo h2 per sezione, il primo nel suo `.wrap`. Ora la sezione ha un h2, «Trademarks, license and credits», e quattro h3 allo stesso livello. Il primo è «WhatsApp, LINE and Apple trademarks».

### Respinte
17. **Il testo dell'email di segnalazione non sarebbe nella scheda dei fatti.** *Verificato:* oggetto e testo sono quelli dell'app (`Base.lproj/Localizable.strings`, `…BUG_REPORT.E-MAIL_SUBJECT` e `…E-MAIL_BODY`). L'immagine è stata comunque tolta, per il punto 10.

### Senza modifiche
La scheda dell'app nelle novità, «Versions since 2.0», «In this version», «All versions», l'h1 del supporto con i due pulsanti, «Ads and statistics in Whatool», «The Whatool website» e il lead della privacy vanno bene così.

## Revisione del testo alternativo della nuova immagine in alto della home (#21, 11-12-2026)

Luca ha scelto la proposta C: tre iPhone a ventaglio (lista delle chat, chat Family aperta, ricerca in tutte le chat). Il testo alternativo dell'immagine è nuovo ed è passato dal revisore di marketing.

Proposto: «Whatool in dark mode on three iPhones: Your Chats with the Family chat just imported, the Family chat open, and a search for beach across all chats»

Rivisto: «Whatool in dark mode on three iPhones: the chat list with Family just imported, the Family chat open, and a search for “beach” across all chats»

- **Accolta**: «Your Chats» diventa «the chat list». Verificato in `docs/percorso.md`, «Il sito segue l'app»: i testi non descrivono l'interfaccia più del necessario, e la 3.0 la rinnova.
- **Accolta**: «beach» tra virgolette, perché si capisca che è la parola cercata. Verificato nella cattura `cerca-tutte`: l'app scrive `6 messages with "beach"`.
- **Accolta in parte**: le virgolette anche negli altri due testi della pagina che citano beach (alt di `senza-rete`, video della ricerca). Sono testi già approvati: li lascio a Luca.
- **Accolta**: «Family chat» una volta sola, la frase si accorcia.
- **Rimandata a #4**: per Google conta l'`alt` delle immagini, non l'`aria-label` del contenitore. Le tre catture hanno `alt=""`; all'implementazione la cattura centrale avrà un alt vero, senza che lo screen reader legga due volte lo stesso testo. È una scelta tecnica, non di testo.
- **Poi accolta per intero** (Luca, 11-12-2026): le virgolette anche nell'alt di `senza-rete` («…the Family chat searched for “beach”») e nel video della ricerca («Recording of Whatool on iPhone: “beach” typed in the search…»).
- **Estesa alle altre pagine** (Luca, 11-12-2026): virgolette attorno a «beach» anche nell'immagine della pagina 404 («Whatool on iPhone, a chat searched for “beach”») e nei testi alternativi di `cerca-chat` e `cerca-tutte` in `build_c.py`, che oggi nessuna pagina mostra.

## Revisione completa di marketing e di design (#21, 11-12-2026)

Dopo la correzione di Luca (il sito è promozionale; pubblicità e acquisti solo dove qualcuno li cerca), due esperti indipendenti hanno rivisto tutto il sito, senza vedere la conversazione: il marketing sui testi completi delle 15 pagine, il design sulle 10 pagine fotografate sezione per sezione a 1440 e 390 px. Mandati in `docs/percorso.md`.

### Accolte e applicate

- **Pubblicità e acquisti via dalle pagine che promuovono** (entrambi): tolta la sezione prezzo della home; tolta dalla privacy della home la frase sulla pubblicità; la scheda dell'app dice «Free on the App Store» (home, novità, note legali); nell'indice della guida il gruppo diventa «Help and troubleshooting», la voce «How to restore your Whatool purchases»; la cattura con «Limit reached» non compare più (indice della guida, FAQ, supporto).
- **FAQ, gruppo acquisti** (marketing): una sola risposta sul prezzo, in positivo («free to download… optional in-app purchases»); tolto «It counts as one of your 3 free chats» dalla chat di prova.
- **FAQ della home: quattro «No» di fila** (entrambi): ora «Is my chat private?», «Can I try it before exporting anything?», «Can I open a chat I exported years ago?», «Is Whatool made by WhatsApp?». Verificate in fatti.md (Privacy, Chat di prova, Cosa apre, Autore).
- **Home, testi** (marketing): sottotitolo «…No account, no upload, and it works offline.»; meta description; passo 1 «Pick “Without media” for a small file with just the messages.»; chiusura con la chat di prova; privacy «It needs no account, and your chats open even with no connection, on a plane or abroad.» (la versione proposta ripeteva la negazione dell'hero, segnalata da copy-lint).
- **Home, h1** (marketing): «Viewer for exported…» era freddo. La proposta «Find any message in your exported WhatsApp chats on iPhone» va su quattro righe nel controllo dell'hero; in pagina va «Search your exported WhatsApp chats on iPhone», verbo davanti, la stessa promessa. «Viewer» resta nel title.
- **Home, ordine** (marketing): Keep prima di MERGE.
- **Home su iPhone, immagine in alto** (entrambi): si vede la ricerca in tutte le chat con l'arancione, non una chat qualunque. Sul desktop resta il ventaglio scelto da Luca.
- **QR nella chiusura sul desktop** (entrambi; lo chiede `design/struttura.md` §4-5).
- **Testi alternativi non veri** (marketing, confermato dal design): la cattura «senza rete» mostra il Wi-Fi; gli alt non dicono più «no connection».
- **Articolo, il punto di conversione mostrava l'app File** (entrambi): il video dell'importazione ha come copertina l'ultimo fotogramma, la chat dentro Whatool.
- **Supporto** (marketing): accanto a «Report a problem» la pagina Help dell'app al posto dei file .zip.
- **Titoli** (marketing): FAQ «Questions about exported WhatsApp chats on iPhone» (la proposta più lunga andava su troppe righe); 404 «This page isn’t here, but the Whatool chat guide is»; versioni «What’s new in Whatool 2.x for iPhone and iPad»; meta della FAQ senza l'elenco dei limiti.
- **Novità, righe scritte dal sito che dicevano «prima era rotto»** (marketing): 2.1 «Share a chat from WhatsApp and Whatool opens it right away.»; 2.5 «Getting started is easier, and every file you receive sits in one list.» Le note dello store restano parola per parola.

### Respinte o corrette

- «copy-lint vieta i due punti nell'h1» e «l'h1 delle versioni è identico su sei pagine» (marketing): non vero, copy-lint li passava e l'h1 portava già il numero. I titoli sono cambiati lo stesso, per la ricerca.
- Keep, «the messages on a phone you no longer have» (marketing): è la frase tolta nella prima revisione (H7), perché lascia intendere un recupero da un telefono perso. Il resto della proposta è accolto.
- Badge ufficiale Apple al posto del pulsante verde (entrambi): già previsto, entra con l'implementazione (#4), con la riga dei marchi Apple.
- Lingue nella chiusura come riga compatta (entrambi): sono il «momento» della pagina che il kit richiede; restano finché non si decide la regia delle sezioni.

### Da decidere con Luca

Le osservazioni che toccano scelte già fatte o lavoro nuovo sono in #21, nella sezione «Domande per Luca».

## Nuova home e nuovo articolo, proposte sulla tavola (#21, 12-12-2026)

Preparati su decisione di Luca, accanto alle pagine di oggi (`c/nuova.html` da `genera/build_nuova.py`, `c/articolo-nuovo.html` da `genera/build_articolo.py`, entrambe `noindex`). Testi invariati: nessun passaggio dal revisore di marketing.

Esperto di design indipendente sulla prima versione della nuova home (oggi 5,5; nuova 6,5 su desktop, 5 su iPhone).

- **Accolte:** telefoni interi invece che tagliati (il taglio a 72 px dal bordo, imposto dal kit, sembrava un errore); su iPhone la cattura che serve alla frase (i tre passi, i file su iPhone nella sezione della copia); meno doppioni di «beach» (da 8 a 4: la privacy mostra la chat Family aperta, il passo 3 i risultati evidenziati, la ricerca i filtri davanti); contorno chiaro sulle cornici; chiusura con l'alone verde dell'hero.
- **Respinte:** testo centrato in verticale nelle colonne affiancate (il kit vuole le colonne allineate in alto); su iPhone in MERGE la scelta delle chat invece della cronologia unita (il testo parla del risultato, «reads as one conversation»); fila di catture scorrevole su iPhone (il kit vieta i caroselli: ogni passo ha la sua cattura accanto).
- **Limite del kit:** testo sempre a sinistra nelle colonne affiancate e niente testo largo centrato, quindi l'alternanza si fa con le catture e con i tre passi a scala su due schermi.

## Nuova home, seconda versione (12-12-2026, #21)

Luca ha chiesto a Claude di scegliere da designer fra la home di oggi e la nuova: si va avanti con la nuova, corretta sui difetti che Luca aveva segnalato (piatta, fondo uguale, troppo da scorrere, catture illeggibili). Esperto di design indipendente sulla seconda versione: 6 su desktop, 6 su iPhone; la home di oggi 5.

### Revisione di design: accolte
1. **Hero:** davanti al ventaglio va la ricerca «beach» in tutte le chat, con i risultati arancioni; su iPhone è l'unico telefono.
2. **Ricerca:** un solo ritaglio grande dei risultati in tutte le chat, invece di due piccoli (il ritaglio dei filtri aveva anche frammenti sui bordi). Banda di un verde che si legge come banda; grigio secondario schiarito su quella banda.
3. **Testo della ricerca** allineato alla cattura (Mom, 2024, beach): passato dalla revisione di marketing, sotto.
4. **Privacy:** telefono a filo destro, come le altre immagini.
5. **Scheda dell'app nelle domande:** aggiunto il pulsante per l'App Store (`ct=en-home-faq`).
6. **MERGE:** al posto del telefono piccolo e sfalsato, il ritaglio della scelta delle chat con le spunte, allineato in alto con la registrazione.
7. **Schermi mezzi vuoti:** telefoni più alti (formula sull'altezza da 300 a 240 px), file fino alla quarta esportazione, domande allineate in alto, icona grande dell'app nella chiusura.
8. **Passo 1 su iPhone:** il ritaglio mostra l'etichetta «Import to Whatool».
9. **Lingue con il movimento ridotto:** griglia ordinata (5 colonne a desktop, 2 su iPhone), l'arabo da destra a sinistra.

### Revisione di design: respinte
- **«keys» bianco su arancione, contrasto 2,1:1:** non è così; il testo è scuro (`#1a1000` su `#ff9f0a`, verificato nello stile calcolato e nella cattura).
- **Togliere un telefono dall'hero:** il ventaglio di tre è la scelta di Luca; si cambia solo quale cattura sta davanti.
- **Pulsante dell'hero più alto (56 px):** le misure dei pulsanti sono del sistema, uguali in tutte le pagine.
- **Lista «No account / No upload / Works offline» nella privacy:** ripete parola per parola il testo dell'hero.
- **Barra fissa su iPhone nella home:** la pagina ha già lo Smart App Banner di Safari, che resta in cima; la barra fissa è prevista per gli articoli della guida (`docs/percorso.md`).
- **Ridurre i file e affiancare la lista di Whatool nella sezione della copia:** la lista è già nel passo 2, e due ritagli affiancati dimezzerebbero la leggibilità. La sezione parla dei file che restano.
- **Rimescolare i ritagli dei passi a desktop:** il passo 1 mostra ciò che l'esportazione produce, il file nel foglio di condivisione; il passo 2 mostra il risultato dell'importazione.
- **Invito secondario nella banda della ricerca:** a desktop il pulsante della barra in alto resta sempre visibile.
- **LINE nel piede della pagina:** l'app apre anche le chat di LINE; resta, ma va valutato con i testi del piede.

### Revisione di marketing: testo della ricerca
- Prima: «Filters combine, so one search can ask for every message one person sent in June 2019 that mentions “keys”.»
- Dopo: «Combine filters to find every message Mom sent in 2024 that mentions beach.» (beach evidenziato in arancione, senza virgolette).
- Perché: l'esempio del testo corrisponde a ciò che si vede accanto (beach, Mom, un risultato del 2024); «Mom» è più concreto di «one person»; il 2019 era fuori dagli anni della chat di prova; l'imperativo fa coppia con «Jump straight to a day»; regge anche senza l'arancione.

## Tutte le pagine con la nuova regia (12-12-2026)

Esperto di design indipendente, su tutte le pagine a 1440 e 390 dopo l'estensione della regia. Voti: home 7/6, guida 6/5, indice della guida 4/6, FAQ 5/5, novità 5/4, novità 2.5 4/4, supporto 5/5, privacy 6/6, note legali 5/5, 404 7/7.

### Accolte

1. **Indice della guida, chiusura sovrapposta al piede.** Verificato: il titolo di chiusura andava su quattro righe. Ora usa quello di due righe delle altre pagine.
2. **«Free · In-App Purchases» nella scheda dell'app** di novità e note legali: viola la regola sulle pagine che promuovono. Ora dice «Free on the App Store».
3. **Supporto, «Restore your purchases».** Mostrava la lista intera. Ora mostra la barra in alto di «Your Chats», ingrandita sull'ingranaggio delle impostazioni di cui parla la frase.
4. **FAQ, le strisce di catture.** Erano barre di intestazione tagliate e attaccate fra loro. Ora sono tre ritagli leggibili, a 24 px di distanza: risultati in tutte le chat, MERGE e ricerca in una chat; poi foglio di condivisione, importazione (nuovo ritaglio `ritaglio-importa`) e file.
5. **Indice della guida.**
   - La scheda LINE mostrava una chat di Whatool: ora mostra i file salvati.
   - Le tre righe di «Read and search» avevano miniature illeggibili: ora sono un elenco di solo testo con le linee di separazione.
   - «Help» mostrava la lista delle chat: ora mostra la schermata di importazione, che riguarda «When an exported chat won't open».
6. **Novità 2.5, pannello dell'hero.** Verificato il rettangolo interno con il bordo netto e l'alone tagliato. Ora c'è un solo alone, senza riquadro, e senza l'icona, che è già nella scheda dell'app sotto.
7. **Articolo, «Export or backup».** Tolto il telefono con i file, quasi tutto nero, che ripeteva l'immagine d'attesa del video. Il riquadro laterale ora è alto quanto il suo contenuto.
8. **Link dentro una frase.** Ora restano nella riga: sottolineati come testo, senza freccia. La freccia resta ai link da soli.
9. **Privacy, «The Whatool website».** La cattura mostrava un sito vecchio. Rifatta dalla home di oggi su iPhone.
10. **Ripetizioni della lista.** L'hero della FAQ ora mostra la chat aperta e quello di novità MERGE. La lista resta nelle note legali e nella versione gratuita.

### Respinte o rinviate

- **Note legali, «Fonts» nella colonna di testo.** Provato: la colonna di testo superava l'altezza della sezione. I font restano sotto la scheda dell'app, che è comunque il posto dei crediti.
- **Supporto, «Report a problem» con un riquadro email al posto del telefono.** Rinviata. La soluzione giusta è la cattura delle impostazioni con «Bug report», che non esiste ancora: va chiesta nell'issue dell'app (domanda a Luca).
- **Novità 2.5, il telefono con la lista nell'hero.** Respinta: le catture sono della 3.0 e mostrerebbero in una pagina della 2.5 un'interfaccia che quella versione non aveva.
- **Novità, il riquadro dell'app compatto su iPhone.** Provato: il kit gli dà l'altezza minima che tiene la sezione in uno schermo, e ridurlo rompe l'altezza della sezione. Resta.
- **FAQ, la cattura iPad per «Which devices».** Rinviata: il ritaglio della ricerca in una chat dice di più nella striscia. L'iPad potrà entrare quando ci sarà una sezione sui dispositivi.
- **Articolo, sostituire il secondo telefono dell'hero e il telefono del riquadro «Open the export».** Respinte: il video dell'importazione è il momento che mostra il passaggio, e un ritaglio lo ripeterebbe.
- **Pulsante della chiusura più grande degli altri** (circa 530×82 contro 271×44). Luca ha deciso il 14-12-2026: ora ha la misura di tutti gli altri, con il QR allineato alla quinta colonna.
- **Freccia contro chevron nei pulsanti.** Rinviata: viene dagli stili di pulsante del kit, e si sceglie quando i pulsanti passano ad Astro (passo #4).

---

## Sette articoli della guida (#11), 18-12-2026

Testi in `design/testi/guida.md`. Due revisori indipendenti, nessuno dei due con la conversazione in cui i testi sono nati: uno di marketing (25 osservazioni), uno di esattezza, che ha confrontato circa 68 affermazioni su Whatool con il codice della 2.5 e della 3.0 (14 da correggere, 9 omissioni). Le correzioni più pesanti sono state ricontrollate nel codice prima di accoglierle.

### Accolte, marketing
1. **«Install Whatool first» negli articoli 2, 3 e 4**, come nell'articolo approvato: “Import to Whatool” compare solo con l'app installata.
2. **Articolo 7, prima sezione nuova «The file opens as plain text»**, con la card: chi ha toccato lo `.zip` e trovato solo testo è il lettore più vicino al download.
3. **Chiusure** in tutti gli articoli, tranne il 6: chi lo legge ha già l'app.
4. **Articolo 6 rovesciato**: prima «Remove the ads», con la strada diretta in Settings, poi gli acquisti detti come vantaggi, poi “Limit reached”, infine il ripristino.
5. **Articoli 2 e 3 separati per intenzione**: il 2 spiega come si cerca, il 3 parte dal ricordo lontano e aggiunge «Read the first messages of a chat».
6. **LINE**: tolta «Do this on the phone where you use LINE as your main device», sbagliata. Riletta la fonte: gli stessi passi valgono su iPad.
7. **MERGE**: la risposta breve dice che in WhatsApp non cambia nulla; aggiunto chi ha cambiato numero; i passi parlano di due chat, quante ne unisce la versione gratuita, senza nominare il limite.
8. **Risposte brevi 1 e 7, titolo del 2, messaggi cancellati, copia in iCloud Drive, frasi poco naturali**: come proposto o quasi.

### Accolte, esattezza
1. **«There are no purchases to restore» compare anche quando gli acquisti sono già attivi** (`IAPHelper.m`): l'articolo diceva che l'account era sbagliato.
2. **Gli acquisti tornano da soli** con lo stesso Apple Account: il ripristino serve solo se manca qualcosa.
3. **La chat importata non si apre da sola**: compare come “Ready”, e la prima volta l'app chiede chi sei. Aggiunto il passo.
4. **L'unione non si salva**: tornando alla lista le chat sono di nuovo separate. Prima di unire, ogni chat va aperta una volta per dire chi si è.
5. **Filtri**: il pulsante è un'icona, quindi si descrive; più persone allargano la ricerca, quindi via «each filter narrows»; “All the people” apre l'elenco completo.
6. **Articolo 7**: un file alla volta; “Partly imported” anche per un import fermato, e la chat nuova si aggiunge alla prima; l'indirizzo email per chi non usa Mail.

### Accolte in parte
- **Risposta breve del 2 che parte dalla ricerca di WhatsApp**: non c'è una fonte ufficiale leggibile. La risposta breve parla solo di Whatool; la sezione su WhatsApp dice solo ciò che Luca ha confermato (18-12-2026): cerca una parola e porta a una data scelta, senza etichette.
- **«Primi messaggi» con l'anno più vecchio**: l'elenco si apre sull'ultimo messaggio del periodo, quindi l'anno non basta. Si usa il primo giorno del calendario.
- **“Limit reached” nell'articolo 7**: una riga con il link al 6, senza numeri né acquisti.

### Respinte
- **Dire che uno `.zip` senza testo non lascia traccia, e che uno `.zip` rinominato prende il nome del file interno**: veri ma rari, allungano la pagina senza aiutare.
- **Spiegare che con un filtro attivo le frecce non ci sono**: chi filtra vede già solo i risultati.
- **“Restore purchases” accanto a “Restore”**: la 3.0 non è pubblicata; l'etichetta si ricontrolla con le catture, come da percorso.

### Decisioni di Luca (18-12-2026)
- Il gruppo «Get your chats out of WhatsApp» diventa **«Export your WhatsApp and LINE chats»**.
- WhatsApp non cerca con un calendario: porta soltanto la chat alla data scelta.
- I testi riveduti dal revisore sono approvati; con un dubbio si rifà la revisione.

### Secondo giro, sul testo riscritto (18-12-2026)
Un terzo revisore indipendente, di marketing ed esattezza insieme. **Esito: pronti, nessuna osservazione bloccante**, undici consigliate.
- **Accolte dieci**: “Limit reached” compare anche unendo più di due chat; il calendario comincia dal primo messaggio dell'export, non della chat; il filtro per anno si apre sull'ultimo messaggio, e si scorre in su; “Done” dove mancava; «In Whatool» prima di “Try the sample chat”; via gli acquisti dai collegati dell'articolo 7; quattro frasi più naturali.
- **Respinta una**: togliere «use LINE’s own backup». La fonte c'è, è la stessa pagina di LINE, ed è stata aggiunta alla scheda dei fatti.

### Revisione di design degli articoli (18-12-2026, PR #49)
Un revisore indipendente, sulle foto delle pagine vere a 1440, 768 e 390 px. **Esito: pronte con correzioni**, diciassette osservazioni, due bloccanti.

**Accolte:**
1. *(bloccante)* **LINE**: la card mostrava l'elenco con la testata «WhatsApp Messenger». Ora c'è una chat aperta, che non nomina nessuna app.
2. *(bloccante)* **Cerca per data**: la figura era tagliata prima degli anni e di “From” e “To”. Ora è il ritaglio `filtri`, nuovo, che li mostra tutti.
3. **Passi su iPhone** a 17 px: erano a 15, più piccoli del testo intorno, per due regole del vecchio modello.
4. **Vecchi messaggi**: il ritaglio dei filtri subito dopo i passi; via il doppione di «beach»; nell'hero i risultati arancioni davanti ai filtri.
5. **Risoluzione dei problemi**: in testa l'indice «Find what you see», raggiunto dal secondo pulsante anche su iPhone; sezioni più vicine.
6. **Foglio di condivisione** ritagliato negli articoli «open» ed export: a telefono intero «Import to Whatool» non si leggeva.
7. **Export, hero**: via «at step 5», che non tornava con la numerazione della cattura accanto.
8. **Acquisti**: niente barra fissa né scheda del download per chi ha già l'app; a lato l'indice della pagina.
9. **Indice della guida**, sotto i 1024 px: nel riquadro verticale il telefono intero, non il ritaglio (#38). Una freccia sulle righe senza immagine, descrizioni tutte uguali.
10. **Articoli collegati**: su iPhone righe compatte; una cattura già vista nella pagina lascia il posto a un'altra, dove c'è.
11. **Scheda a lato** senza il vuoto sopra l'icona; **briciole** più facili da toccare, con il gruppo che porta alla sua sezione; elenchi annunciati come tali da VoiceOver.

**Rinviate:**
- **Pulsante pausa sui video**: riguarda tutto il sito ed è una scelta visiva (#50).
- **Etichetta sulla riga delle lingue**: con il selettore di lingua (#3).
- **Acquisti, la cattura dell'hero con «Ads removed»**: serve una cattura delle impostazioni senza acquisti, dal progetto dell'app. Lo stesso per una chat di LINE importata.
