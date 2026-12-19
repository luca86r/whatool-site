# Revisione della traduzione italiana (#3)

La traduzione è buona: fedele, senza promesse in più, con le etichette dell’app e di WhatsApp esatte. Nessun errore; 20 punti da migliorare, quasi tutti calchi dall’inglese, e 14 di gusto.
Resta da decidere un termine del glossario, «foglio di condivisione»: vedi «Dubbi».

## Osservazioni

«Che cosa dice» sta al posto della retrotraduzione, dato che il testo è già in italiano. File: `it.ts` è `src/i18n/it.ts`, gli articoli sono in `src/content/guida/it/`.

| N. | File e chiave | Testo attuale | Che cosa dice | Problema | Gravità | Correzione proposta |
|---|---|---|---|---|---|---|
| 1 | `it.ts`, home.steps.list[1].h3 | Mandala a Whatool | Mandala (la chat) a Whatool | A inizio titolo si legge «mandala», il disegno: il lettore inciampa | da migliorare | Inviala a Whatool |
| 2 | `it.ts`, faq.privacy, pubblicità | Sì, tramite Google AdMob. Gli annunci non vedono mai le tue chat, che restano sul dispositivo. Un acquisto in-app li rimuove e, dove | Gli annunci non «vedono» le chat; un acquisto li rimuove | Calco di «They never see your chats»: in italiano un annuncio non vede | da migliorare | Sì, tramite Google AdMob, che non ha mai accesso alle tue chat: restano sul dispositivo. Un acquisto in-app rimuove la pubblicità e, dove |
| 3 | `it.ts`, faq.privacy, account | No. Whatool non chiede né account né accesso, e apre le tue chat anche senza connessione. | Non chiede account né accesso | «Chiedere accesso» si capisce come un permesso (alle foto, ai contatti), non come il login | da migliorare | No. Non devi creare un account né effettuare l’accesso, e Whatool apre le tue chat anche senza connessione. |
| 4 | `it.ts`, faq.import, chat eliminata | se elimini la chat in WhatsApp, resta com’è. | Se elimini la chat, resta com’è | Il soggetto di «resta» sembra la chat appena eliminata | da migliorare | se elimini la chat in WhatsApp, il file resta com’è. |
| 5 | `it.ts`, faq.import, «Esporta chat» non c’è | oppure «Privacy avanzata della chat», che c’era prima. | Oppure l’altra impostazione, che c’era prima | «Che c’era prima» è vago: non si capisce che l’una ha sostituito l’altra | da migliorare | oppure la precedente «Privacy avanzata della chat». |
| 6 | `it.ts`, faq.import, «Esporta chat» non c’è | in una chat a due, uno qualsiasi di voi. | In una chat a due, uno qualunque | Calco di «either of you»: «uno qualsiasi» non si dice di due persone | da migliorare | in una chat a due, può farlo ciascuno di voi. |
| 7 | `export.mdx`, Quando manca «Esporta chat» | in una chat a due, uno qualsiasi di voi. | Come sopra | Come sopra | da migliorare | in una chat a due, può farlo ciascuno di voi. |
| 8 | `help.mdx`, In WhatsApp manca «Esporta chat» | in una chat a due, uno qualsiasi di voi. | Come sopra | Come sopra | da migliorare | in una chat a due, può farlo ciascuno di voi. |
| 9 | `it.ts`, article.who.label | in una chat a due, uno qualsiasi dei due | Come sopra | Come sopra, e il «due» è ripetuto | da migliorare | in una chat a due, ciascuno dei partecipanti |
| 10 | `it.ts`, faq.purchases (nuovo iPhone) e support.restore.p (2 volte) | Gli acquisti tornano sull’Apple Account con cui li hai fatti | Gli acquisti tornano sull’account | Calco di «come back on the Apple Account»: gli acquisti non tornano «su» un account | da migliorare | Ritrovi gli acquisti con l’Apple Account che hai usato per farli |
| 11 | `it.ts`, guide.help | Aiuto e soluzione dei problemi | Aiuto e soluzione dei problemi | La dicitura corrente è «risoluzione dei problemi», ed è anche quella dello slug (risoluzione-problemi) | da migliorare | Aiuto e risoluzione dei problemi |
| 12 | `help.mdx`, group | Aiuto e soluzione dei problemi | Come sopra | Come sopra: deve coincidere con guide.help | da migliorare | Aiuto e risoluzione dei problemi |
| 13 | `purchases.mdx`, group | Aiuto e soluzione dei problemi | Come sopra | Come sopra | da migliorare | Aiuto e risoluzione dei problemi |
| 14 | `it.ts`, support.try.help.p | Da «Esporta chat» che non c’è a un file che Whatool non riesce a leggere. | Dalla voce assente al file illeggibile | Calco di «From the missing… to a file…»: la frase non sta in piedi | da migliorare | Per esempio quando manca «Esporta chat» o Whatool non riesce a leggere il file. |
| 15 | `it.ts`, guide.cards.help | Che cosa controllare, da «Esporta chat» che non c’è a un file che Whatool non riesce a leggere. | Come sopra | Come sopra | da migliorare | Che cosa controllare, per esempio quando manca «Esporta chat» o Whatool non riesce a leggere il file. |
| 16 | `help.mdx`, In WhatsApp manca «Esporta chat», link | [Altro su come esportare una chat] | Altro su come esportare | Calco di «More about» | da migliorare | [Scopri di più su come esportare una chat] |
| 17 | `line.mdx`, Scheda | Se non lo vedi, tocca «Modifica azioni…» | Se non vedi (il pulsante con la freccia) | «Lo» rimanda al pulsante con la freccia, nominato subito prima, e non a «Importa in Whatool»: l’istruzione porta nel posto sbagliato | da migliorare | Se «Importa in Whatool» non c’è, tocca «Modifica azioni…» |
| 18 | `line.mdx`, passo 3 | Il nome cambia secondo la lingua di LINE. | Il nome cambia con la lingua | Frase aggiunta, assente in inglese (c’è anche in spagnolo e portoghese, dove è «può cambiare»). Serve, ma si attenua; «secondo» qui è rigido | da migliorare | Il nome può cambiare a seconda della lingua di LINE. |
| 19 | `merge.mdx`, Cercare nelle chat unite | come in qualsiasi altra. | Come in qualsiasi altra | Il soggetto è plurale («nelle chat unite»): «altra» resta senza nome | da migliorare | come in qualsiasi altra chat. |
| 20 | `it.ts`, article.file.label | l’ora, il mittente e le parole | L’ora, il mittente e le parole | Calco di «the words»: di un messaggio si dice il testo | da migliorare | l’ora, il mittente e il testo |
| 21 | `it.ts`, article.related | Guide collegate | Guide collegate | Corretto; la dicitura abituale, anche nella guida di WhatsApp («Risorse correlate»), è «correlate» | gusto | Guide correlate |
| 22 | `it.ts`, privacy.app.link | Leggi l’informativa privacy completa dell’app | Leggi l’informativa completa | «Informativa privacy» è gergo d’ufficio; il pulsante (privacy.policy) può restare com’è perché è stretto | gusto | Leggi l’informativa completa sulla privacy dell’app |
| 23 | `it.ts`, privacy.site.p | Il link non contiene nulla su di te. | Il link non dice nulla di te | Un po’ ricalcato su «nothing about you» | gusto | Il link non contiene alcuna informazione su di te. |
| 24 | `it.ts`, legal.fonts.p | con licenza SIL Open Font License | Con licenza SIL OFL | «Licenza» due volte | gusto | con licenza SIL Open Font |
| 25 | `export.mdx`, Scheda | un unico, lungo file di testo | Un solo lungo file | La virgola ricalca «one long text file» | gusto | un unico lungo file di testo |
| 26 | `open.mdx`, Scheda | un unico, lungo file di testo | Come sopra | Come sopra | gusto | un unico lungo file di testo |
| 27 | `open.mdx`, Quali file si aprono | Whatool mostra il testo della chat e lascia fuori foto e video. | Mostra il testo, lascia fuori foto e video | Vicino a «leaves out» | gusto | Whatool mostra solo il testo della chat, senza foto e video. |
| 28 | `open.mdx`, Aprirla direttamente da WhatsApp | Puoi fare a meno di File. | Non ti serve File | «File» a fine frase si legge come «un file» | gusto | Puoi anche saltare l’app File. |
| 29 | `purchases.mdx`, lead | Hai già pagato? | Hai già pagato? | L’inglese dice «Already bought it?»: «pagato» suona da cassa | gusto | Hai già fatto l’acquisto? |
| 30 | `help.mdx`, Non hai ancora risolto? | e non mettere la chat nell’email | Non mettere la chat nell’email | Registro un po’ basso | gusto | e non includere la chat nell’email |
| 31 | `it.ts`, footer.links, merge | Unire chat con MERGE | Unire chat con MERGE | Manca l’articolo | gusto | Unire le chat con MERGE |
| 32 | `search.mdx`, title | Whatool \| Cercare in una chat WhatsApp per parola, mittente o data | Titolo per i motori di ricerca | 66 caratteri, uno oltre la soglia indicativa | gusto | Whatool \| Cercare nelle chat WhatsApp per parola, mittente o data |
| 33 | `it.ts`, home.privacy.art | con i messaggi del file esportato letti sul telefono | Messaggi letti sul telefono | Testo alternativo ricalcato sull’inglese | gusto | con i messaggi del file esportato da leggere sul telefono |
| 34 | `it.ts`, faq.art | la chat Famiglia aperta, letta sul telefono | Chat aperta, letta sul telefono | Come sopra | gusto | la chat Famiglia aperta in lettura sul telefono |

## Dubbi

1. **«Foglio di condivisione» o «pannello di condivisione»?** Il glossario dà il primo con iOS come fonte, ma nelle tabelle italiane di iOS 26.5 (simulatore) «foglio di condivisione» non compare mai e «pannello di condivisione» compare 16 volte (per esempio in Comandi Rapidi). «Foglio» è però nella scheda dell’App Store di Whatool. Il testo si capisce in ogni caso. Se vale la regola delle fonti, si passa a «pannello» in tutto il sito (26 occorrenze), nel glossario e, alla prossima versione, nella scheda dello store.
2. **«Apple Account» o «account Apple»?** Il sito segue iOS (Apple Account), l’app nell’avviso del ripristino scrive «account Apple». L’articolo cita solo la prima parte della frase, quindi è esatto; l’incoerenza è da correggere nell’app.
3. **Spazio non verificato a occhio.** In questo ambiente il browser non parte: ho costruito una copia del sito, e `controlla` passa, ma pulsanti e menu li ho giudicati solo dalla lunghezza. Da guardare nelle foto a 320 e 390 px: «Informativa privacy completa» (28 caratteri contro 19), «Comincia dall’esportazione» (26 contro 21) e, nel piè di pagina, «Aprire una chat esportata» (25 contro 14).

## Esiti degli altri testi

Le voci con un’osservazione sono nella tabella sopra; qui c’è tutto il resto.

### Comuni, menu e piè di pagina (it.ts: common, nav, footer)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| common.download | Scarica su App Store: è la dicitura italiana ufficiale del badge | ok |
| common.get, getApp | Scarica gratis; Scarica Whatool | ok |
| common.proof | Gratis, iPhone e iPad, le chat restano sul dispositivo | ok |
| common.scan, qrAlt | Inquadra il codice con la fotocamera; codice QR per Whatool | ok |
| common.skip, quick, breadcrumb | Vai al contenuto; azioni rapide; percorso di navigazione | ok |
| common.store.* | Nome dello store «Whatool: ricerca nelle chat», di Luca Rubin, gratis, 10 lingue | ok |
| nav.label, menu, guide, faq, support | Principale, Menu, Guida, FAQ, Assistenza | ok |
| nav.cards (3) | Esportare una chat: tocca il nome, poi «Esporta chat»; aprirla: dal foglio di condivisione o da File; cercare: per parola, mittente o data | ok |
| footer.langs, speaks, choose | Le dieci lingue di Whatool; le lingue dell’app; lingua del sito | ok |
| footer.lede | Leggi le chat esportate da WhatsApp e LINE e cerca nei messaggi | ok |
| footer.links (export, open, search) | Esportare su iPhone; aprire una chat esportata; cercare in una chat | ok |
| footer.help … legal | Aiuto, FAQ, Assistenza, Novità, Informazioni legali, Privacy, Note legali | ok |
| footer.trademarks | Marchi dei rispettivi titolari; nessuna affiliazione | ok |

### Home (it.ts: home)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| seo.title, desc, ogDesc | Leggere le chat WhatsApp esportate (61 caratteri); apri e cerca, gratis, senza account, offline, sul dispositivo (159) | ok |
| close | Cerca nelle tue vecchie chat; prova prima la chat d’esempio; di Luca Rubin, dal 2014 | ok |
| os | iOS 16.0 o versioni successive | ok |
| h1, lead, how | Cerca nelle chat esportate; apri il file di WhatsApp e cerca in anni di messaggi; niente account né caricamenti; come esportare | ok |
| art | Tre iPhone in modalità scura, ricerca di «mare», elenco, chat Famiglia | ok |
| steps.h2, label | Da WhatsApp a Whatool in tre passi; ognuno con la sua parte di schermo | ok |
| steps.list[0] | Esporta la chat: nome in alto, «Esporta chat», «Senza media» per un file piccolo («in alto» aggiunto, esatto) | ok |
| steps.list[1].alt, p | Famiglia sotto In arrivo; tocca «Importa in Whatool», la chat si importa da sola | ok |
| steps.list[2] | Cerca nella chat: parola, mittente o date; evidenzia tutti i risultati | ok |
| privacy.h2, p, link | Le chat restano su iPhone; nessun messaggio a un server; si aprono senza connessione; dettagli | ok |
| search.* | Combina i filtri: i messaggi con «mare» di mamma nel 2024; vai dritto a un giorno; in una chat o in tutte; pannello Filtri | ok |
| keep.* | Una copia che dura più del telefono; esporta prima di cambiarlo, conserva in File o iCloud Drive; quattro file zip | ok |
| merge.* | Più chat in una sola linea del tempo, con mittente e ora del file; registrazione di MERGE | ok |
| faq.h2, all | Domande su Whatool; vedi tutte | ok |
| faq.list (4) | Privata: sì, nulla a un server; provarla: chat d’esempio; chat di anni fa: .zip e vecchi .txt; non è di WhatsApp | ok |

### FAQ (it.ts: faq)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| seo, close | Domande frequenti; dove restano le chat, importare, cercare, ripristinare; chiusura comune | ok |
| h1, lead | Domande sulle chat esportate; risposte brevi con link alla guida | ok |
| app.list: che cosa fa | Apre le chat esportate da WhatsApp o LINE: le leggi e ci cerchi dentro | ok |
| app.list: tutte insieme | Sì, in una o in tutte, filtri combinabili, vai dritto a un giorno | ok |
| app.list: MERGE | Più chat in una sola linea del tempo, mittente e ora del file | ok |
| app.list: di WhatsApp? | No, app indipendente, non affiliata né a WhatsApp né a LINE | ok |
| app.list: dispositivi, lingue | iOS 16 o versioni successive; le dieci lingue, tutte | ok |
| privacy.h2, alt | Privacy; chat con la ricerca di «mare» | ok |
| privacy.list: escono dal telefono? | No, importate, lette e conservate sul dispositivo | ok |
| import.h2; portare una chat | Installa prima Whatool, poi i passi; «Modifica azioni…» se manca l’azione | ok |
| import: già salvata | Un file in File o iCloud Drive si apre allo stesso modo | ok |
| import: foto e vocali | No, solo testo: conviene «Senza media» | ok |
| import: backup iCloud | No, apre le chat esportate, una alla volta; il backup resta com’è | ok |
| purchases.h2, alt | Versione gratuita e acquisti; Famiglia appena importata | ok |
| purchases: è gratis? | Sì, fino a 3 chat; acquisti facoltativi: pubblicità, più chat, limite di MERGE | ok |
| purchases: provarlo | «Prova con la chat d’esempio»; si può eliminare | ok |
| purchases: nuovo iPhone, resto | Impostazioni, «Funzioni aggiuntive», «Ripristina»; controlla l’Apple Account | ok |
| etichette dei link | Coincidono con i titoli degli articoli; l’ancora #quando-manca-esporta-chat esiste | ok |

### Assistenza (it.ts: support)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| seo, close | Assistenza: guide, segnalare, ripristinare | ok |
| h1, lead | Quasi tutte le domande hanno risposta in guida o FAQ; altrimenti scrivici | ok |
| toReport, toRestore, art | Segnala un problema; ripristina gli acquisti; pagina Guida dell’app | ok |
| try.h2, export, help.h3, faq | Comincia da guida e FAQ; tocca il nome, poi «Esporta chat»; chat che non si apre; argomenti delle FAQ | ok |
| report.* | Impostazioni, «Segnala un problema»; l’email ha già le versioni; oppure scrivi; tre cose da indicare; righe in fondo alle Impostazioni | ok |
| restore.h2, resto di p, art | Dopo un nuovo dispositivo o una reinstallazione: «Funzioni aggiuntive», «Ripristina» | ok |

### Privacy (it.ts: privacy)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| seo, close | Le chat restano sul dispositivo; che cosa raccoglie l’app; chat mai inviate a un server | ok |
| h1, lead, policy, art | Le chat restano sul dispositivo; nessun account; informativa completa | ok |
| app.list: chat esportate | Importa, legge e cerca sul dispositivo; i messaggi non arrivano a nessuno, nemmeno allo sviluppatore | ok |
| app.list: pubblicità e statistiche | AdMob e Firebase; identificatori, posizione approssimativa, dati pubblicitari; non le chat | ok |
| app.list: scelte | Un acquisto rimuove la pubblicità; consenso modificabile in «Opzioni sulla privacy» dove la legge lo prevede (più esatto dell’inglese, conforme a fatti.md) | ok |
| app.h2, alt | L’app; quattro chat nell’app File | ok |
| site.h2, lead, resto di p, art | Niente cookie né statistiche; GitHub registra gli IP; i pulsanti portano pagina e posizione | ok |

### Note legali (it.ts: legal)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| seo, close, h1, lead, art, h2 | Marchi, licenza e crediti del sito | ok |
| trademarks.* | Marchi dei titolari; non affiliata, approvata né sponsorizzata; riga di Apple; scrivi se sei titolare | ok |
| license | Codice con licenza MIT; testi, immagini e marchio riservati; sorgente su GitHub | ok |
| maker | Luca Rubin, sviluppatore indipendente; contatto | ok |
| fonts.h3 | Caratteri del sito | ok |

### Indice della guida e parti fisse (it.ts: guide, article)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| guide.seo, close, h1, lead, start | Esportare, aprire, cercare, passo passo; comincia dall’esportazione | ok |
| guide.art, out, read | Pagina Guida dell’app e foglio di condivisione; esportare le chat; leggere e cercare | ok |
| guide.cards (altre 7) | Export, LINE, aprire, cercare, vecchi messaggi, unire, ripristinare: senso uguale | ok |
| guide.video, importAlt | Registrazione di una ricerca; Importa in Whatool con il file da 17 KB | ok |
| article.onPage, proof | In questa pagina; gratis, la chat resta sul dispositivo | ok |
| article.who.group, two | Chiedi a un amministratore di disattivare «Chat con restrizioni»; nella chat a due: nome, voce, disattiva | ok |
| article.file.name, kind, lines | WhatsApp Chat - Famiglia.zip, Archivio ZIP; cinque messaggi sul mare, naturali (sdraio, ombrellone, pallone) | ok |

### Articolo export.mdx

| Chiave | Che cosa dice | Esito |
|---|---|---|
| title, description, h1, lead, install, jump, label, related, close | Come esportare; nome, scorri, «Esporta chat», media, destinazione | ok |
| passi 1-5 | Apri, tocca il nome, scorri, scegli i media (tre voci esatte), destinazione | ok |
| Figura, Scheda (resto) | Passo 5; Whatool rende leggibile la chat; «Importa in Whatool» al passo 5 o «Modifica azioni…» | ok |
| Che cosa contiene | Un .zip col nome della chat, testo con mittente e ora, media se inclusi; niente «visualizza una volta» | ok |
| Il file è una copia | Eliminare la chat non tocca il file | ok |
| Esportazione o backup | Il backup ripristina in WhatsApp; il file non si reimporta, ma si conserva, si apre e ci si cerca | ok |
| Quando manca «Esporta chat» (resto) | «Chat con restrizioni», prima «Privacy avanzata della chat»; nei gruppi un amministratore | ok |

### Articolo line.mdx

| Chiave | Che cosa dice | Esito |
|---|---|---|
| title, description, h1, lead, install, jump, label, related, close | Esportare una chat LINE in un file di testo; voci di LINE descritte, senza virgolette, come da glossario | ok |
| passi 1, 2, 4; stessi passi su iPad | Apri la chat; menu, impostazioni; destinazione | ok |
| Scheda (resto) | «Da quale app?», «Scegli», LINE; il testo torna una chat | ok |
| Che cosa contiene | Solo i messaggi che compaiono al momento dell’esportazione | ok |
| Esportazione o backup | LINE non ripristina da questo file; per cambiare telefono serve il suo backup | ok |

### Articolo open.mdx

| Chiave | Che cosa dice | Esito |
|---|---|---|
| title, description, h1, lead, jump, label, related, close | Apri .zip o .txt e rileggi come una chat; niente da decomprimere | ok |
| passi 1-6, Figura | Installa, trova in File, tieni premuto, «Condividi», «Importa in Whatool», freccia, «Pronta», scegli il tuo nome | ok |
| Scheda (resto) | Whatool ridà fumetti, nomi e date, e cerca | ok |
| Direttamente da WhatsApp (resto) | Tocca «Importa in Whatool» appena compare il foglio; link alla guida | ok |
| Quali file (resto) | .zip di oggi, .txt di ieri, testi di LINE; il backup iCloud è un’altra cosa | ok |
| «Da quale app?» | Riconosce dal nome del file; altrimenti «Scegli» | ok |

### Articolo search.mdx

| Chiave | Che cosa dice | Esito |
|---|---|---|
| description, h1, lead, install, jump, label, related, close | Cerca per parola, mittente o data, e combina | ok |
| passi 1-3 | Esporta e apri; scrivi e tocca Cerca; arancione, dal più recente, frecce, «Solo i risultati» | ok |
| Cercare per mittente | Filtri, «Persone», «Fine», «Tutte le persone»; campo vuoto per leggere tutto | ok |
| Cercare per data, Figura | «Periodo», anno oppure «Dal» e «Al»; il punto segna i giorni con messaggi | ok |
| Combinare i filtri | «mare», Mamma, 2024; ogni filtro si toglie da solo | ok |
| Scheda | Cerca in anni di messaggi senza connessione; chat d’esempio | ok |
| Che cosa può fare WhatsApp | Cerca una parola e porta a una data; nessun calendario attribuito a WhatsApp | ok |
| In tutte le chat, Figura | Campo sopra l’elenco; risultati raggruppati per chat | ok |
| Consigli | Più parole, frase esatta, parte di parola (ombrello/ombrellone), accenti (citta/Città): esempi giusti in italiano | ok |

### Articolo old.mdx

| Chiave | Che cosa dice | Esito |
|---|---|---|
| title, description, h1, lead, install, jump, label, related, close | Trovare vecchi messaggi senza scorrere: tocca l’anno | ok |
| passi 1-3, «Dal» e «Al», Figura | Filtri, «Periodo», anno, «Fine»; si apre sull’ultimo messaggio | ok |
| Primi messaggi | Il calendario comincia dal primo giorno; stesso giorno in «Dal» e «Al» | ok |
| Solo una parola, Scheda | Bastano poche lettere; altrimenti cerca in tutte le chat | ok |
| Conservare una chat | Copia di quel giorno; resta anche se svuoti la chat; iCloud Drive | ok |
| Messaggi eliminati | Ci sono solo se hai esportato prima; Whatool non li recupera | ok |

### Articolo merge.mdx

| Chiave | Che cosa dice | Esito |
|---|---|---|
| title, description, h1, lead, install, jump, label, related, close | Unire più chat in una sola linea del tempo; in WhatsApp nulla cambia | ok |
| passi 1-5 | Importa, di’ chi sei, «…», «Unisci con altre chat», «Fine», «OK» | ok |
| «MODALITÀ MERGE» | Tornando all’elenco le chat sono di nuovo separate | ok |
| Quando è utile, Scheda | Numero cambiato, viaggio, festa di famiglia; cerca in tutte insieme | ok |
| Cercare nelle chat unite (resto) | Mittente e ora del file | ok |

### Articolo purchases.mdx

| Chiave | Che cosa dice | Esito |
|---|---|---|
| title, description, h1, resto di lead, jump, label, related, close | Rimuovere la pubblicità e ripristinare; «Rimuovi pubblicità» | ok |
| Rimuovere la pubblicità | Impostazioni, prezzo nella tua valuta, conferma; si paga una volta. Nessun prezzo citato | ok |
| Che cosa puoi acquistare | Pubblicità, tutte le chat che vuoi (gratis 3), MERGE fino a 5 o senza limite, tutto | ok |
| «Limite raggiunto» | 3 chat, quella d’esempio conta; nel MERGE, due alla volta | ok |
| Ripristinare gli acquisti | Di solito tornano da soli; Apple Account, «Funzioni aggiuntive», «Ripristina» | ok |
| «Non ci sono acquisti da ripristinare» | Compare anche se sono già attivi; altrimenti altro Apple Account | ok |
| Manca ancora qualcosa? | Scrivi e di’ quale acquisto manca | ok |

### Articolo help.mdx

| Chiave | Che cosa dice | Esito |
|---|---|---|
| title, description, h1, lead, jump, index, label, related, close | La chat non si apre: file .zip originale e «Importa in Whatool» attivo; trova il tuo caso | ok |
| Semplice testo, Scheda | È così che WhatsApp esporta; installa, tieni premuto, «Condividi», «Importa in Whatool» | ok |
| «Importa in Whatool» non c’è, Figura | App installata, un file alla volta, «Modifica azioni…» | ok |
| «Da quale app?» | Il nome del file non basta: «Scegli» | ok |
| «Non importata» | Usa il file originale; esporta di nuovo «Senza media» | ok |
| «Importata in parte» | Restano i messaggi letti; esporta di nuovo, poi elimina la prima | ok |
| «Limite raggiunto» | Non c’è spazio; link a come farne (ancora esistente) | ok |
| Foto e video; importazione lenta | Solo testo; una chat alla volta, «Senza media» | ok |
| Non hai ancora risolto? (resto) | «Segnala un problema» o email | ok |

### Indirizzi (site.ts: SLUGS.it)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| sezioni | guida, domande-frequenti, assistenza, privacy, note-legali: giusti | ok |
| articoli | esportare-chat-whatsapp-iphone, esportare-chat-line, aprire-chat-whatsapp-esportata, cercare-in-chat-whatsapp, trovare-vecchi-messaggi-whatsapp, unire-chat-whatsapp, rimuovere-pubblicita-e-ripristinare-acquisti, risoluzione-problemi: naturali e con le parole cercate | ok |

## Decisioni (19-12-2026)

Applicate tutte le osservazioni tranne la 24 (il nome della licenza resta intero). Dubbio 1: vale la regola delle fonti, quindi «pannello di condivisione» in tutto il sito; la scheda dell'App Store dice ancora «foglio». Nella chat d'esempio Leo e Anna sono diventati Marco e Giulia, i nomi della chat vetrina italiana.

Testi accorciati dopo la revisione di design e ricontrollati da un revisore linguistico indipendente:

| Dove | Testo |
|---|---|
| Piè di pagina | Leggi le chat WhatsApp e LINE esportate e cerca nei messaggi, su iPhone e iPad. · Aprire una chat · Unire con MERGE |
| Supporto, scheda | Come esportare una chat WhatsApp |
| FAQ, link sugli acquisti | Come ripristinare gli acquisti (porta alla sezione giusta dell'articolo) |
| Privacy, link | Informativa privacy completa dell’app |
| Note legali, titolo | Note legali dell’app Whatool |

Con le catture in italiano (whatool-swift#550), due testi alternativi del foglio Filtri non citano più «Al», che nella cattura non si vede. Controllati dal revisore.
