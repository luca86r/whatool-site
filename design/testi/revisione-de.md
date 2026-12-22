# Revisione della traduzione tedesca (#3)

La traduzione è buona: fedele, con un «du» uniforme, i composti scritti bene e le etichette dell’app, di iOS e di WhatsApp esatte; le istruzioni portano dove dicono.
Due errori di ortografia nei titoli, 26 punti da migliorare, quasi tutti calchi dall’inglese, e 16 di gusto.

## Osservazioni

File: `de.ts` è `src/i18n/de.ts`, gli articoli sono in `src/content/guida/de/`. «Testo attuale» e «Correzione proposta» sono pezzi da sostituire così come sono.

| N. | File e chiave | Testo attuale | Retrotraduzione | Problema | Gravità | Correzione proposta |
|---|---|---|---|---|---|---|
| 1 | `export.mdx`, title | dem iPhone: so geht’s | Esportare una chat WhatsApp su iPhone: ecco come | Dopo i due punti comincia una frase completa («So geht’s»): in tedesco vuole la maiuscola, come nel resto del sito e come nel testo dell’app «So geht’s (1 Min.)» | errore | dem iPhone: So geht’s |
| 2 | `line.mdx`, title | dem iPhone: so geht’s | Esportare una chat LINE su iPhone: ecco come | Come sopra | errore | dem iPhone: So geht’s |
| 3 | `de.ts`, guide.seo.title | Whatool \| Anleitung: exportierte WhatsApp-Chats auf dem iPhone | Guida: chat WhatsApp esportate su iPhone | Due nomi accostati, e manca «exportieren», il verbo con cui si cerca. La nuova versione è di 63 caratteri | da migliorare | Whatool \| Anleitung: WhatsApp-Chats exportieren und durchsuchen |
| 4 | `de.ts`, guide.seo.desc | Schritt für Schritt, wie in WhatsApp. | Passo per passo, come in WhatsApp | «Wie in WhatsApp» non dice nulla: si è perso «with the labels WhatsApp shows» | da migliorare | Mit den genauen Menüpunkten von WhatsApp. |
| 5 | `export.mdx`, description | Alle Schritte, mit oder ohne Medien, was in der .zip steckt | Tutti i passi, con o senza media, che cosa c’è nello .zip | Nell’articolo sull’export non compare mai «Chatverlauf», la parola della guida di WhatsApp («So exportierst du deinen Chatverlauf») e di chi cerca | da migliorare | Chatverlauf mit oder ohne Medien, was in der .zip steckt |
| 6 | `de.ts`, support.seo.desc | Anleitungen für den Anfang, wie du ein Problem meldest | Guide per cominciare, come segnalare un problema | Si legge «guide per principianti»; l’inglese dice quali guide provare per prime | da migliorare | wo du zuerst nachsehen kannst, wie du ein Problem meldest |
| 7 | `de.ts`, footer.links, merge | ['merge', 'Chats mit MERGE'] | Chat con MERGE | Manca l’azione, che le altre tre voci hanno: non si capisce dove porta. Nuova voce più larga (circa 180 px): da guardare nella colonna a 1024 px | da migliorare | ['merge', 'Chats zusammenführen'] |
| 8 | `de.ts`, home.privacy.p | Du brauchst kein Konto, und deine Chats öffnen sich auch ohne Verbindung, im Flugzeug oder im Ausland. | Non ti serve un account, e le tue chat si aprono anche senza connessione | Calco di «your chats open»: «öffnen sich» si legge «si aprono da sole» | da migliorare | Du brauchst kein Konto und kannst deine Chats auch ohne Verbindung öffnen, im Flugzeug oder im Ausland. |
| 9 | `de.ts`, home.search.p | Spring direkt zu einem Tag, statt durch Jahre zurückzuscrollen. | Salta a un giorno, invece di scorrere indietro attraverso anni | Calco di «scrolling back through years»: si scorrono i messaggi, non gli anni | da migliorare | Spring direkt zu einem Tag, statt durch Nachrichten aus vielen Jahren zu scrollen. |
| 10 | `de.ts`, guide.cards.old | Spring in einem exportierten Chat direkt zu einem Tag, statt durch Jahre zurückzuscrollen. | Come sopra | Come sopra | da migliorare | Spring in einem exportierten Chat direkt zu einem Tag, statt durch Nachrichten aus vielen Jahren zu scrollen. |
| 11 | `old.mdx`, lead | Du musst nicht durch Jahre zurückscrollen. | Non devi scorrere indietro attraverso anni | Come sopra | da migliorare | Du musst nicht durch Nachrichten aus vielen Jahren scrollen. |
| 12 | `de.ts`, faq.lead | Hier findest du kurze Antworten, mit einem Link zur Anleitung, wo es mehr zu sagen gibt. | Qui trovi risposte brevi, con un link alla guida dove c’è altro da dire | Calco: «wo» si lega a «Anleitung», come se la guida fosse il posto dove c’è altro da dire | da migliorare | Hier findest du kurze Antworten und, wo es mehr zu sagen gibt, einen Link zur Anleitung. |
| 13 | `de.ts`, faq.privacy, pubblicità | Wenn in deiner Region eine Einwilligung für Werbung nötig ist | Se nella tua regione serve un consenso per la pubblicità | Reggenza: «Einwilligung» vuole «in» o «zu», non «für». Spostando «für Werbung», la frase torna giusta (necessario per la pubblicità) | da migliorare | Wenn in deiner Region für Werbung eine Einwilligung nötig ist |
| 14 | `de.ts`, privacy.app, «Deine Wahl bei der Werbung» | (stessa frase della riga sopra) | Come sopra | Come sopra: la sostituzione va fatta in tutte e due le occorrenze | da migliorare | (stessa correzione) |
| 15 | `de.ts`, faq.import, portare una chat | dann auf „Chat exportieren“ und, falls gefragt, auf „Ohne Medien“. | poi su «Chat exportieren» e, se richiesto, su «Ohne Medien» | Calco di «if asked»: non si capisce chi chiede che cosa | da migliorare | dann auf „Chat exportieren“ und, wenn WhatsApp nach Medien fragt, auf „Ohne Medien“. |
| 16 | `de.ts`, faq.import, «Chat exportieren» manca | in einem Chat zu zweit könnt ihr es beide. | in una chat a due potete entrambi | Si può leggere «dovete farlo insieme»; l’inglese dice «either of you». Inoltre WhatsApp, e chi la usa, dice «Einzelchat» | da migliorare | in einem Einzelchat kann es jeder von euch. |
| 17 | `export.mdx`, Wenn „Chat exportieren“ fehlt | in einem Chat zu zweit könnt ihr es beide. | Come sopra | Come sopra | da migliorare | in einem Einzelchat kann es jeder von euch. |
| 18 | `help.mdx`, „Chat exportieren“ fehlt in WhatsApp | in einem Chat zu zweit könnt ihr es beide. | Come sopra | Come sopra | da migliorare | in einem Einzelchat kann es jeder von euch. |
| 19 | `de.ts`, article.who.label | in einer Gruppe ein Admin, in einem Chat zu zweit beide | in un gruppo un admin, in una chat a due entrambi | Come sopra | da migliorare | in einer Gruppe ein Admin, in einem Einzelchat jede der beiden Personen |
| 20 | `de.ts`, article.who.two[0] | In einem Chat zu zweit | In una chat a due | Come sopra: stessa parola di WhatsApp, e più corta nel riquadro | da migliorare | In einem Einzelchat |
| 21 | `de.ts`, support.report.lead | In der E-Mail, die sich öffnet, stehen deine iOS- und deine App-Version schon drin. | Nell’email che si apre ci stanno già dentro le tue versioni di iOS e dell’app | «In der E-Mail … drin»: il luogo è detto due volte, è solo parlato | da migliorare | Die E-Mail, die sich öffnet, enthält schon deine iOS- und deine App-Version. |
| 22 | `help.mdx`, Immer noch nicht gelöst? | In der E-Mail stehen deine iOS- und deine App-Version schon drin. | Nell’email ci stanno già dentro le versioni | Come sopra | da migliorare | Die E-Mail enthält schon deine iOS- und deine App-Version. |
| 23 | `de.ts`, support.report.list[2] | was du gemacht hast und was stattdessen passiert ist | che cosa hai fatto e che cosa è successo al suo posto | Calco di «instead»: «stattdessen» si riferirebbe a ciò che hai fatto, e la frase non ha senso | da migliorare | was du gemacht hast und was dann passiert ist |
| 24 | `de.ts`, article.file.lines[0] | Mama: Wer kommt am Sonntag mit an den Strand? Ich mach belegte Brötchen | Mamma: Chi viene domenica al mare? Faccio i panini | La chat vetrina tedesca dell’app dice «Wer kommt Sonntag mit an den Strand? Ich mache Brote»: le catture mostreranno quella | da migliorare | Mama: Wer kommt Sonntag mit an den Strand? Ich mache Brote |
| 25 | `export.mdx`, Was der Export enthält | falls du sie mit exportiert hast | se li hai esportati insieme | Ortografia: nel senso di «includere» il verbo è uno solo, «mitexportieren» | da migliorare | falls du sie mitexportiert hast |
| 26 | `help.mdx`, lead | Prüfe zuerst zwei Dinge: Die Datei ist die .zip-Datei, die WhatsApp erstellt hat, und „In Whatool importieren“ ist im Teilen-Menü aktiviert. | Controlla due cose: il file è lo .zip di WhatsApp, e l’azione è attiva | Calco: dopo «prüfe» il tedesco vuole «ob»; così sembra un’affermazione, non un controllo | da migliorare | Prüfe zuerst zwei Dinge: ob es die .zip-Datei ist, die WhatsApp erstellt hat, und ob „In Whatool importieren“ im Teilen-Menü aktiviert ist. |
| 27 | `help.mdx`, „Limit erreicht“ | ist noch kein Platz für einen weiteren. | non c’è ancora posto per un’altra | Calco di «yet»: il posto c’era ed è finito, «noch kein» dice il contrario | da migliorare | ist gerade kein Platz für einen weiteren. |
| 28 | `line.mdx`, Scheda | Wenn Whatool fragt „Aus welcher App?“, tippe auf | Se Whatool chiede «Aus welcher App?», tocca | Ordine e punteggiatura: la citazione va prima del verbo, come già nel titolo di open.mdx (altrimenti servono i due punti) | da migliorare | Wenn Whatool „Aus welcher App?“ fragt, tippe auf |
| 29 | `de.ts`, guide.h1 | h1: 'Anleitung: exportierte WhatsApp-Chats auf dem iPhone' | Guida: chat WhatsApp esportate su iPhone | Due nomi accostati: con «für» è una frase. Stesse righe su iPhone | gusto | h1: 'Anleitung für exportierte WhatsApp-Chats auf dem iPhone' |
| 30 | `de.ts`, guide.seo.ogTitle | ogTitle: 'Anleitung: exportierte WhatsApp-Chats auf dem iPhone' | Come sopra | Come sopra | gusto | ogTitle: 'Anleitung für exportierte WhatsApp-Chats auf dem iPhone' |
| 31 | `de.ts`, common.scan | Mit der Kamera von iPhone oder iPad scannen | Inquadra con la fotocamera di iPhone o iPad | Corretto, un po’ impersonale | gusto | Mit der Kamera deines iPhone oder iPad scannen |
| 32 | `de.ts`, footer.links, export | Export am iPhone | Export su iPhone | Altrove è sempre «auf dem iPhone»; le voci vicine hanno il verbo | gusto | Chat exportieren |
| 33 | `de.ts`, faq.seo.desc | wie die Suche geht | come va la ricerca | Colloquiale. La nuova descrizione è di 153 caratteri | gusto | wie die Suche funktioniert |
| 34 | `de.ts`, faq.import, foto e vocali, domanda | Kann ich Fotos und Sprachnachrichten sehen? | Posso vedere foto e messaggi vocali? | I vocali non si «vedono» | gusto | Zeigt Whatool auch Fotos und Sprachnachrichten? |
| 35 | `de.ts`, faq.import, foto e vocali, risposta | Nein. Whatool liest den Text deiner Nachrichten. | No. Whatool legge il testo dei tuoi messaggi | «Nur» spiega il No | gusto | Nein. Whatool liest nur den Text deiner Nachrichten. |
| 36 | `de.ts`, faq.purchases, è gratis? | Du lädst Whatool kostenlos und kannst bis zu 3 Chats kostenlos behalten. | Scarichi Whatool gratis e puoi tenere gratis fino a 3 chat | Più scorrevole con un verbo solo | gusto | Du kannst Whatool kostenlos laden und bis zu 3 Chats kostenlos behalten. |
| 37 | `de.ts`, support.try.h2 | Schau zuerst in Anleitung und FAQ | Guarda prima in guida e FAQ | Senza articoli è telegrafico | gusto | Schau zuerst in die Anleitung und die FAQ |
| 38 | `de.ts`, privacy.site.p | Über dich enthält der Link nichts. | Su di te il link non contiene nulla | Ricalcato su «nothing about you» | gusto | Der Link enthält keine Angaben über dich. |
| 39 | `de.ts`, legal.license.p | [Der Quellcode ist auf GitHub.] | Il codice sorgente è su GitHub | «Liegt» è il verbo abituale | gusto | [Der Quellcode liegt auf GitHub.] |
| 40 | `export.mdx`, Scheda | Dann teile sie genauso aus der App Dateien. | Allora condividilo allo stesso modo dall’app File | «Genauso aus» inciampa | gusto | Dann teile sie auf dieselbe Weise aus der App Dateien. |
| 41 | `export.mdx`, Was der Export enthält | jede mit Absender und Uhrzeit | ognuno con mittente e ora | Nel file c’è anche la data, e l’esempio subito sotto la mostra | gusto | jede mit Absender, Datum und Uhrzeit |
| 42 | `help.mdx`, ultimo titolo | ## Immer noch nicht gelöst? | Ancora non risolto? | Manca il soggetto | gusto | ## Problem noch nicht gelöst? |
| 43 | `merge.mdx`, dopo i passi | Wenn du zu deiner Liste zurückgehst, sind die beiden Chats wieder getrennt, und du kannst sie jederzeit wieder zusammenführen. | Se torni alla lista, le due chat sono di nuovo separate, e puoi riunirle quando vuoi | «Wieder» due volte; altrove l’elenco si chiama «Chatliste» | gusto | Wenn du zu deiner Chatliste zurückgehst, sind die beiden Chats wieder getrennt, und du kannst sie jederzeit erneut zusammenführen. |
| 44 | `purchases.mdx`, Käufe wiederherstellen | ein iPad dazunimmst | ti prendi anche un iPad | «Dazunehmen» per un dispositivo è insolito | gusto | ein iPad dazukaufst |

## Le domande del mandato

- **«Teilen-Menü».** Si capisce: dice che cosa fa, è nella scheda dell’App Store di Whatool e lo usano guide tedesche per iPhone (per esempio [deinhandy.de](https://www.deinhandy.de/info/how-to/teilen-menue-anpassen-so-funktionierts-bei-android-und-ios)). «Share-Sheet» in iOS 26.5 compare nelle note lunghe sulla privacy e in Comandi Rapidi, mai sul foglio stesso: a mio giudizio pochi lettori lo conoscono. Da tenere.
- **«Fertig».** È uno stato solo al passo 6 di `open.mdx`, e lì la frase lo dice («Wenn beim Chat „Fertig“ steht»). Negli altri punti è il pulsante, sempre preceduto da «tippe auf». Non confonde.
- **Virgolette, spazi, accenti.** Controllati con uno script in tutti i file: „“ sempre in coppia, lo spazio non separabile c’è in tutte le etichette con «…», nessun «Sie» di cortesia.
- **Link alle sezioni.** Tutte le ancore esistono, compresa `#käufe-wiederherstellen`.
- **Lunghezza.** `title` al massimo 62 caratteri (63 con la correzione 3), descrizioni al massimo 160. Misurati con il carattere vero: a 390 px ogni h1 sta in 4 righe al massimo; a 320 px «wiederherstellen» e «zusammenführen» non entrano interi nella riga e dovrebbero andare a capo con il trattino. I pulsanti ci stanno.

## Dubbi

1. **«App Dateien» o «App „Dateien“»?** iOS mette il nome fra virgolette, nel parlato si dice «Dateien-App». Così com’è si capisce, ma «Dateien» è anche la parola comune e qualche frase pesa («bewahre die Dateien in der App Dateien auf»). Sono 16 occorrenze: se si cambia, si cambia ovunque, glossario compreso.
2. **Spazio non verificato a occhio.** In questo ambiente il browser non parte: le righe dei titoli sono calcolate, non viste. Da guardare nelle foto a 320 px i titoli di `purchases.mdx` e `merge.mdx`, e la sillabazione automatica, che in tedesco è accesa.
3. **Impressum.** In Germania e Austria molti siti commerciali devono averne uno. Non è una questione di traduzione e non so se valga per un autore italiano: da decidere con Luca.

## Esiti degli altri testi

Le voci con un’osservazione sono nella tabella sopra; qui c’è tutto il resto.

### Comuni, menu e piè di pagina (de.ts: common, nav, footer)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| common.download | Scarica su App Store: la dicitura tedesca ufficiale del badge | ok |
| common.get, getApp | Scarica gratis; Scarica Whatool | ok |
| common.proof, qrAlt | Gratis su App Store, iPhone e iPad, le chat restano sul tuo dispositivo; codice QR per Whatool | ok |
| common.skip, quick, breadcrumb | Vai al contenuto; azioni rapide; percorso di navigazione | ok |
| common.store.* | Nome dello store «Whatool: Chat-Suche», di Luca Rubin, gratis, 10 lingue | ok |
| nav.label, menu, guide, faq, support | Navigazione principale, Menu, Guida, FAQ, Supporto | ok |
| nav.cards (3) | Esportare una chat su iPhone: tocca il nome, poi «Chat exportieren»; aprire una chat esportata: dal menu di condivisione o dall’app File; cercare: per parola, mittente o data | ok |
| footer.langs, speaks, choose | Le dieci lingue di Whatool; l’app parla; lingua del sito | ok |
| footer.lede | Leggi e cerca le chat esportate da WhatsApp e LINE su iPhone e iPad | ok |
| footer.guide, links open e search | Guida; aprire l’export; cercare in una chat | ok |
| footer.help, faq, support, news, legalTitle, privacy, legal | Aiuto, FAQ, Supporto, Novità, Note legali (titolo di colonna), Privacy, Avvertenze legali | ok |
| footer.trademarks | Marchi dei rispettivi titolari; Whatool non è collegata a loro | ok |

### Home (de.ts: home)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| seo.title, desc, ogDesc | Leggere le chat WhatsApp esportate su iPhone e iPad (62 caratteri); apri, cerca per parola, mittente o data, gratis, senza account, offline, sul dispositivo (158); apri e cerca le chat esportate | ok |
| close | Cerca nelle tue vecchie chat su iPhone; gratis; prova prima la chat d’esempio, poi porta le tue; di Luca Rubin, sviluppatore indipendente, dal 2014 | ok |
| os | iOS 16.0 o più recente | ok |
| h1, lead, how | Cerca nelle chat WhatsApp esportate su iPhone; apri il file e cerca nei messaggi di molti anni; senza account, senza caricamenti, anche offline; ecco come esportare una chat | ok |
| art | Tre iPhone in modalità scura: la ricerca di «Strand» in tutte le chat, l’elenco, la chat Familie | ok |
| steps.h2, label | Da WhatsApp a Whatool in tre passi; ognuno con la sua parte di schermo | ok |
| steps.list[0] | Esporta la chat: tocca il nome, poi «Chat exportieren»; «Ohne Medien» dà un file piccolo con i soli messaggi. Alt: menu di condivisione con In Whatool importieren | ok |
| steps.list[1] | Mandala a Whatool: con Whatool installata tocca «In Whatool importieren»; importa da sola. Alt: Familie sotto Eingehend | ok |
| steps.list[2] | Cerca nella chat: una parola, un mittente o un periodo; ogni risultato è evidenziato. Alt: quattro messaggi trovati | ok |
| privacy.h2, p (prima frase), link, art | Le chat restano sul tuo iPhone; nessun messaggio va a un server; altro sulla privacy; chat Familie aperta | ok |
| search.h2, p (prima frase), more, art | Cerca per parola, mittente e data; combina i filtri per ogni messaggio di mamma del 2024 con «Strand»; in una chat o in tutte; Filtri con Personen e Zeitraum | ok |
| keep.* | Una copia che sopravvive al telefono; esporta prima di cambiarlo, conserva nell’app File o in iCloud Drive; Whatool apre i file anche anni dopo; quattro file ZIP | ok |
| merge.* | MERGE mette più chat su una linea del tempo; il viaggio nel gruppo, in una seconda chat e con tua sorella; mittente e ora del file; registrazione | ok |
| faq.h2, all | Domande su Whatool; vedi tutte le domande | ok |
| faq.list (4) | Resta privata: sì, nulla a un server; provarla: chat d’esempio; chat di anni fa: .zip di oggi e vecchi .txt; è un’app di WhatsApp? No, indipendente, dal 2014 | ok |

### FAQ (de.ts: faq)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| seo.title, close, h1 | FAQ sulle chat WhatsApp esportate (61 caratteri); chiusura comune; domande sulle chat esportate su iPhone | ok |
| lead (prima frase), art | Whatool apre le chat che esporti e le rende cercabili; chat Familie aperta | ok |
| app.h2, che cosa fa | L’app; apre le chat esportate da WhatsApp o LINE, le leggi e ci cerchi; link: aprire una chat esportata | ok |
| app: tutte insieme | Sì, una o tutte, per parola, mittente o periodo, filtri combinabili, salto a un giorno | ok |
| app: MERGE | Più chat su una linea del tempo, in ordine, con mittente e ora del file | ok |
| app: di WhatsApp? | No, app indipendente; apre gli export di WhatsApp e LINE e non è collegata a nessuno dei due | ok |
| app: dispositivi, lingue | iPhone e iPad con iOS 16 o più recente; le dieci lingue, tutte | ok |
| privacy.h2, alt; le chat escono dal telefono? | Privacy; no, importate, lette e conservate sul dispositivo, nessuna a un server | ok |
| privacy: account | Non servono né account né accesso; le chat si aprono anche senza connessione | ok |
| privacy: pubblicità (resto) | Sì, con Google AdMob; non ha mai accesso alle chat; un acquisto la toglie; «Datenschutzoptionen» nelle impostazioni | ok |
| import.h2; portare una chat (resto) | Installa prima Whatool; «In Whatool importieren»; se manca, «Aktionen bearbeiten …»; importa da sola | ok |
| import: già salvata | Sì, un file nell’app File o in iCloud Drive si apre allo stesso modo | ok |
| import: tenerla dopo averla eliminata | Sì, l’export è una copia a sé; resta com’è; conservalo, e si apre su ogni iPhone o iPad | ok |
| import: perché manca (resto) | Probabilmente è attiva «Eingeschränkter Chat» o la precedente «Erweiterter Chat-Datenschutz»; finché è attiva nessuno può esportare; nel gruppo la toglie un admin dal dispositivo principale | ok |
| import: foto e vocali (resto) | Perciò «Ohne Medien» è la scelta giusta | ok |
| import: backup iCloud | No, apre le chat che esporti, una dopo l’altra; il backup resta com’è | ok |
| purchases.h2, alt; è gratis? (resto) | Versione gratuita e acquisti; gli acquisti facoltativi tolgono la pubblicità, fanno posto ad altre chat e tolgono il limite di MERGE; il link va alla sezione sul ripristino, come in spagnolo e italiano | ok |
| purchases: provarla; nuovo iPhone | «Mit dem Beispielchat ausprobieren», si può eliminare; impostazioni, «Zusatzfunktionen», «Wiederherstellen», con l’Apple Account usato per comprare | ok |

### Supporto (de.ts: support)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| seo.title, ogTitle, close, h1 | Supporto: aiuto sulle chat WhatsApp esportate (55 caratteri); supporto Whatool per le chat esportate | ok |
| lead, toReport, toRestore, art | Quasi tutte le risposte sono nella guida o nelle FAQ, altrimenti scrivici; segnala un problema; ripristina gli acquisti; pagina Aiuto di Whatool | ok |
| try.export, try.help, try.faq | Esportare: tocca il nome, poi «Chat exportieren»; quando una chat non si apre, per esempio se la voce manca o il file non è leggibile; privacy, import, versione gratuita e acquisti | ok |
| report.h2, lead (prima frase), write | Segnala un problema; dall’app: Einstellungen, poi «Problem melden»; oppure scrivi a whatool@lucarubin.com e dicci | ok |
| report.list[0], [1], art | Versione dell’app; modello e versione di iOS; fine delle impostazioni, con le etichette esatte dell’app | ok |
| restore.* | Su un nuovo dispositivo o dopo aver reinstallato: «Zusatzfunktionen», poi «Wiederherstellen»; se manca qualcosa, controlla l’Apple Account | ok |

### Privacy (de.ts: privacy)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| seo, close | Le chat restano sul dispositivo (59); che cosa raccoglie l’app e che cosa decidi tu (149); leggi e cerca nelle chat esportate; mai inviate a un server | ok |
| h1, lead, policy, art | Le chat restano sul tuo dispositivo; non serve un account; all’informativa; chat con la ricerca | ok |
| app.list[0] | Importa, legge e cerca sul dispositivo, anche senza connessione; i messaggi non vanno a nessuno, neanche allo sviluppatore | ok |
| app.list[1] | Pubblicità con Google AdMob; l’app analizza con Google Firebase come viene usata; identificatori, posizione approssimativa e dati pubblicitari, come dice l’App Store; le chat no | ok |
| app.list[2] (resto), link, alt | La tua scelta sulla pubblicità: un acquisto la toglie; leggi l’informativa completa; quattro chat nell’app File | ok |
| site.h2, lead, p (resto), art | Nessun cookie e nessun servizio di analisi, quindi nessun banner; sta su GitHub, che registra gli indirizzi IP per sicurezza; i link all’App Store dicono pagina e posizione, per contare i download | ok |

### Note legali (de.ts: legal)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| seo, close, h1, lead, art, h2 | Avvertenze legali; marchi, licenza e crediti del sito; elenco delle chat in modalità scura | ok |
| trademarks.h3, p, apple, own | Marchi di WhatsApp, LINE e Apple; app indipendente, né collegata, né sostenuta, né sponsorizzata; marchi di Apple Inc. negli USA e in altri paesi; se hai un marchio e vedi un problema, scrivi | ok |
| license (resto) | Codice con licenza MIT; testi, immagini e marchio no: tutti i diritti riservati | ok |
| maker, fonts | Whatool e il sito sono di Luca Rubin; caratteri Manrope e JetBrains Mono, con la SIL Open Font License | ok |

### Indice della guida e parti fisse (de.ts: guide, article)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| close, lead, start, art | Chiusura comune; come portare fuori una chat, aprirla e trovare il messaggio; comincia dall’export; pagina Aiuto e menu di condivisione | ok |
| out, read, help | Esportare chat da WhatsApp e LINE; leggere e cercare; aiuto e soluzione dei problemi | ok |
| cards.export, line, open, search | Tocca il nome e scegli dove va il file; salva una chat LINE; dal menu di condivisione o da un file nell’app File; per parola, mittente o data | ok |
| cards.merge, purchases, help | Più chat su una linea del tempo; riprenditi gli acquisti; che cosa controllare se la voce manca o il file non si legge | ok |
| video, importAlt | Registrazione di una ricerca; In Whatool importieren con il file da 17 KB e il pulsante con la freccia | ok |
| article.onPage, related, proof | In questa pagina; altre guide; gratis, la chat resta sul dispositivo | ok |
| article.who.group, two[1] | In un gruppo: chiedi a un admin di disattivare «Eingeschränkter Chat», poi esporta di nuovo; a due: tocca il nome, poi la voce, e disattivala | ok |
| article.file.label, name, kind | Export aperto come testo, una riga per messaggio; WhatsApp Chat - Familie.zip; archivio ZIP | ok |
| article.file.lines[1-4] | Papà ci sta e porta le sedie; mamma: prendi l’ombrellone grande; Jonas porta il pallone; Anna: si parte alle 10, la macchina è piena | ok |

### Esportare una chat WhatsApp (export.mdx)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| h1, lead, install, jump, label | Esportare una chat su iPhone; apri, tocca il nome, scorri, «Chat exportieren», con o senza media, scegli dove va; installa prima Whatool; ai cinque passi | ok |
| related, close | Aprire, cercare, trovare vecchi messaggi; leggi e cerca la chat esportata, gratis, sul dispositivo | ok |
| passi 1-3 | Apri WhatsApp e la chat, con una persona o un gruppo; tocca il nome in alto; scorri e tocca «Chat exportieren» | ok |
| passo 4 | Le tre voci di WhatsApp, esatte; «Ohne Medien» dà un file piccolo, le altre molto più grande; per Whatool basta il testo | ok |
| passo 5, figura | Scegli la destinazione: Nachrichten, In Dateien sichern, Notizen, Mail o un’app come Whatool | ok |
| Scheda (resto) | Nell’app File è solo un lungo testo; Whatool ne rifà una chat; tocca «In Whatool importieren» al passo 5; se manca, «Aktionen bearbeiten …» | ok |
| Che cosa contiene (resto) | File .zip con il nome della chat; dentro, il testo e i media se inclusi; niente messaggi a visualizzazione unica; è una copia e resta com’è | ok |
| Export o backup | Il backup ripristina le chat in WhatsApp; l’export è un testo di una sola chat, che WhatsApp non reimporta | ok |
| Quando manca (resto) | Probabilmente è attiva «Eingeschränkter Chat», prima «Erweiterter Chat-Datenschutz»; nel gruppo decide un admin | ok |

### Esportare una chat LINE (line.mdx)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| description, h1, lead, install, jump, label | Salvare una chat LINE come testo: menu, impostazioni, esporta la cronologia; le voci di LINE sono descritte, senza virgolette; installa prima Whatool; ai quattro passi | ok |
| related, close | Aprire, cercare, esportare da WhatsApp; leggi e cerca la chat LINE, gratis | ok |
| passi 1-4 | Apri la chat; icona del menu, poi le impostazioni; la voce che esporta la cronologia, il cui nome può dipendere dalla lingua di LINE (frase aggiunta come in italiano: giusta); Dateien, Mail o Whatool. Stessi passi su iPad | ok |
| Scheda (resto) | «In Whatool importieren», la freccia; se manca, «Aktionen bearbeiten …»; «Auswählen», poi LINE; il testo torna una chat | ok |
| Che cosa contiene; export o backup | Solo i messaggi visibili nella chat; LINE non ripristina da questo file; per il nuovo telefono usa il backup di LINE | ok |

### Aprire una chat esportata (open.mdx)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| title, description, h1, lead | Aprire una chat WhatsApp esportata su iPhone (58); file .zip o .txt, dal menu di condivisione o dall’app File (142); bolle, mittenti e data, niente da decomprimere | ok |
| jump, label, related, close | Ai sei passi; elenco con Familie appena importata; cercare, esportare, quando non si apre; apri la chat esportata | ok |
| passi 1-3 | Installa Whatool; nell’app File cerca l’export, il nome comincia con «WhatsApp Chat»; tieni premuto, poi «Teilen» | ok |
| passi 4-5, figura | «In Whatool importieren»; se manca, «Aktionen bearbeiten …»; pulsante con la freccia, Whatool si apre e importa | ok |
| passo 6 | Quando accanto alla chat c’è «Fertig», tocca la chat: «beim Chat steht» chiarisce che è uno stato e non il pulsante; la prima volta scegli il tuo nome | ok |
| Scheda | Nello .zip c’è un lungo testo; Whatool gli ridà bolle, nomi e data | ok |
| Direttamente da WhatsApp | Si può fare anche senza l’app File; tutti i passi nella guida sull’export | ok |
| Quali file si aprono | .zip di oggi con o senza media, solo il testo; .txt di una volta; testi di LINE; il backup iCloud è un’altra cosa | ok |
| «Aus welcher App?» | Riconosce l’export dall’inizio del nome; se è diverso, «Auswählen» e l’app d’origine | ok |

### Cercare in una chat (search.mdx)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| title, description, h1, lead | Cercare in una chat WhatsApp: parola, mittente, data (58); anche combinati (160); esporta, apri, scrivi una parola e restringi | ok |
| install, jump, label, related, close | Installa prima Whatool; ecco come si cerca; filtri con persone e anni; cerca nei messaggi WhatsApp di molti anni | ok |
| passi 1-3 | Esporta e apri; campo sotto il nome, poi Suchen (la scritta della tastiera di iOS); risultati in arancione, frecce, «Nur die Ergebnisse» | ok |
| Per mittente | Pulsante dei filtri; «Personen», uno o più nomi, «Fertig»; «Alle Personen»; campo vuoto per leggere tutto | ok |
| Per data, figura | «Zeitraum», un anno, oppure «Von» e «Bis»; un punto segna i giorni con messaggi; un giorno solo: stessa data | ok |
| Combinare i filtri | «Strand», mamma, 2024: i suoi messaggi di quell’anno; ogni filtro si toglie da solo | ok |
| Scheda | Cerca anche senza connessione; «Mit dem Beispielchat ausprobieren» | ok |
| Che cosa sa fare WhatsApp | Cerca una parola e porta a una data; nessuna promessa in più | ok |
| Tutte le chat, figura | Campo sopra l’elenco delle chat; risultati raggruppati per chat; 6 messaggi | ok |
| Consigli | Più parole, tutte, in qualsiasi ordine; frase esatta fra virgolette; «Geburt» trova «Geburtstag»; «cafe» trova «Café» | ok |

### Vecchi messaggi (old.mdx)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| title, description, h1 | Trovare vecchi messaggi WhatsApp su iPhone (57); vai all’anno o al giorno e conserva la chat (159) | ok |
| lead (resto), install, jump, label, related, close | Esporta, apri, tocca l’anno: vedi solo quei messaggi; ecco come li trovi; trova il messaggio che ricordi | ok |
| Dritto al periodo, passi 1-3 | Pulsante dei filtri, il cerchio con tre linee; «Zeitraum», l’anno, «Fertig»; parte dall’ultimo messaggio, scorri in su; oppure «Von» e «Bis» | ok |
| I primi messaggi | Il calendario comincia dal giorno del primo messaggio: scegli quel giorno in «Von» e «Bis», poi «Fertig» | ok |
| Solo una parola; Scheda | Un luogo, un soprannome, un ristorante, bastano poche lettere; cerca in tutte le chat; trova giorno, persona o parola | ok |
| Salvare una chat prima che sparisca | L’export resta com’è anche se svuoti la chat; tieni i file in iCloud Drive | ok |
| Messaggi eliminati | Se hai esportato prima, forse c’è ancora; altrimenti Whatool non può recuperarlo | ok |

### Unire le chat (merge.mdx)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| title, description, h1, lead | Unire chat WhatsApp su iPhone (54); due chat su una linea del tempo (160); «Mit anderen Chats zusammenführen»; in WhatsApp restano come sono | ok |
| install, jump, label, related, close | Installa prima Whatool; ai cinque passi; due chat unite; leggi le chat su una linea del tempo | ok |
| passi 1-5 | Esporta e importa; apri ogni chat e di’ chi sei; «…», poi «Mit anderen Chats zusammenführen»; l’altra chat, «Fertig»; avviso di qualche minuto, «OK» | ok |
| «MERGE-MODUS» | L’etichetta in alto è quella dell’app | ok |
| Quando conviene | Numero nuovo: vecchia e nuova chat come una; un viaggio; una festa di famiglia | ok |
| Scheda; cercare nelle chat unite | Le mette su una linea del tempo e ci cerca insieme; mittente e ora del file; come in ogni altra chat | ok |

### Pubblicità e acquisti (purchases.mdx)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| title, description, h1, lead | Rimuovere la pubblicità e ripristinare gli acquisti (54; 150); Einstellungen, «Werbung entfernen»; gli acquisti tornano con lo stesso Apple Account | ok |
| jump, label, related, close | Ripristinare gli acquisti; impostazioni con «Werbung entfernt»; chiusura comune | ok |
| Rimuovere la pubblicità | Controlla il prezzo nella tua valuta e conferma; via il banner e gli annunci a tutto schermo; si paga una volta | ok |
| Che cosa puoi comprare | Gratis; ogni acquisto una volta, senza abbonamento; pubblicità, quante chat vuoi (gratis 3), più di due chat unite (5 o quante vuoi), tutto insieme | ok |
| «Limit erreicht» | Hai raggiunto le 3 chat, quella d’esempio conta; togli il limite o elimina una chat, e quella in attesa si importa da sola; MERGE gratis ne unisce due | ok |
| Ripristinare (resto), passi 1-3 | Di solito tornano da soli; controlla l’Apple Account, «Zusatzfunktionen», «Wiederherstellen»; non paghi di nuovo | ok |
| Quando Whatool non trova acquisti | Il messaggio citato è quello intero dell’app, lettera per lettera; compare anche se gli acquisti sono già attivi; prova con l’altro Apple Account | ok |
| Manca ancora qualcosa? | Scrivi e di’ quale acquisto manca | ok |

### Quando una chat non si apre (help.mdx)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| title, description, h1 | L’export WhatsApp non si apre? Che cosa aiuta (60; 151); quando una chat esportata non si apre | ok |
| lead (seconda frase), jump, index, label, related, close | Se non è questo, cerca sotto ciò che vedi; che cosa vedi?; apri la chat esportata | ok |
| Si apre come testo; Scheda | WhatsApp esporta così: un testo in uno .zip; installa Whatool, tieni premuto, «Teilen», «In Whatool importieren» | ok |
| «In Whatool importieren» manca | Controlla che sia installata, condividi un file alla volta, «Aktionen bearbeiten …» | ok |
| «Chat exportieren» manca (resto) | Come nell’articolo sull’export; link alla sezione giusta | ok |
| «Aus welcher App?», «Nicht importiert» | Il nome non dice l’app: «Auswählen»; file non leggibile come chat: usa quello originale o esporta di nuovo con «Ohne Medien» | ok |
| «Teilweise importiert» | Tiene i messaggi letti; se manca qualcosa riesporta; arriva come chat nuova, e la prima si può eliminare | ok |
| «Limit erreicht» (link) | Ecco come fare posto ad altre chat | ok |
| Foto e video; import lento | Mostra solo il testo, il resto sta nel file; importa una chat dopo l’altra, meglio «Ohne Medien» | ok |
| Non ancora risolto? (resto) | «Problem melden»; oppure scrivi; di’ che cosa vedi e non mandare la chat | ok |

## Decisioni (19-12-2026)

Applicate tutte le 44 osservazioni. Dubbio 1: l'app File si scrive App „Dateien“ in tutto il sito, con le virgolette come fa iOS. Dubbio 2: si guarda nelle foto della pipeline.

Nel file d'esempio «Anna» è diventata «Lena», chi usa il telefono nella chat vetrina (segnalato dal revisore dell'indonesiano).

## Testi accorciati dopo la revisione

Accorciati per ragioni di spazio dopo la revisione di design, e ricontrollati da un revisore indipendente: vanno bene tutti e tre.

- Gruppo della guida: «WhatsApp- und LINE-Chats exportieren».
- Accanto al codice QR: «Mit iPhone- oder iPad-Kamera scannen».
- Link nella pagina Privacy: «Datenschutzerklärung der App lesen».

## Catture in tedesco (22-12-2026, whatool-swift#553)

Un revisore indipendente ha confrontato i testi con le catture tedesche della 3.0. Applicato: nei nove testi alternativi della ricerca la parola cercata è «strand», minuscola come nel campo; nel testo dell'articolo resta «Strand». Respinti: «Käufe wiederherstellen» al posto di «Wiederherstellen» (i testi seguono la 2.5 sullo Store, si cambia con la 3.0: #56); «Whatool im App Store bewerten» nella descrizione della segnalazione e «Ganzer Chat» nella ricerca, che il testo inglese approvato non ha.
