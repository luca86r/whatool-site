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
