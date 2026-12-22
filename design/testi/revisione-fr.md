# Revisione della traduzione francese (#3)

La traduzione è buona: fedele, senza promesse in più, con «vous» e i generi sempre giusti, e tutte le etichette citate corrispondono ai testi dell’app, di iOS e di WhatsApp. Nessun errore; 20 punti da migliorare e 12 di gusto.
I punti che contano di più: «conversation», che manca da titoli e descrizioni, il pulsante «Obtenir gratuitement» e l’ordine delle parole nell’h1 della home.

## Osservazioni

File: `fr.ts` è `src/i18n/fr.ts`, gli articoli sono in `src/content/guida/fr/`. Nelle correzioni gli spazi dentro « » e prima di : ; ? ! sono già quelli non separabili (U+00A0).

| N. | File e chiave | Testo attuale | Retrotraduzione | Problema | Gravità | Correzione proposta |
|---|---|---|---|---|---|---|
| 1 | `fr.ts`, common.get | Obtenir gratuitement | Ottenere gratuitamente | Ricalca «Get … free». «Obtenir» da solo è il pulsante dell’App Store, ma «obtenir gratuitement» sul web francese sa di offerta o buono. Il verbo abituale è «télécharger», già nell’altro pulsante. Misurato con il carattere del sito: 192 px contro 158 a 16 px, e ci sta: nella barra il pulsante c’è solo da 1024 px, su iPhone occupa tutta la larghezza | da migliorare | Télécharger gratuitement |
| 2 | `fr.ts`, home.seo.title | Whatool \| Lire une discussion WhatsApp exportée sur iPhone et iPad | Leggere una discussione WhatsApp esportata su iPhone e iPad | 66 caratteri, e in tutto il sito nessun titolo contiene «conversation», che si cerca accanto a «discussion». L’h1 tiene «discussions», l’iPad resta nella descrizione | da migliorare | Whatool \| Lire une conversation WhatsApp exportée sur iPhone |
| 3 | `fr.ts`, home.seo.desc | Ouvrez vos exports WhatsApp sur iPhone et iPad, cherchez par mot, expéditeur ou date. Gratuit, sans compte, hors ligne : vos discussions restent sur l’appareil. | Apri i tuoi export WhatsApp, cerca per parola, mittente o data; le discussioni restano sul dispositivo | «Vos exports WhatsApp» è gergo, e nessuno lo cerca; manca «conversation» | da migliorare | Ouvrez vos conversations WhatsApp exportées et cherchez par mot, expéditeur ou date. Gratuit, sans compte, hors ligne : tout reste sur votre iPhone ou iPad. |
| 4 | `fr.ts`, home.h1 | Cherchez sur iPhone dans vos discussions WhatsApp exportées | Cercate su iPhone nelle vostre discussioni WhatsApp esportate | Ordine innaturale: «sur iPhone» separa il verbo da «dans». È il titolo più visibile del sito. La forma con la virgola è già usata altrove («…, sur iPhone et iPad») | da migliorare | Cherchez dans vos discussions WhatsApp exportées, sur iPhone |
| 5 | `fr.ts`, faq.seo.desc | comment importer un export WhatsApp, chercher un message et restaurer vos achats. | come importare un export WhatsApp, cercare un messaggio e ripristinare gli acquisti | «Importer un export» è un bisticcio; manca «conversation» | da migliorare | comment importer une conversation WhatsApp, y chercher et restaurer vos achats. |
| 6 | `fr.ts`, faq.purchases.list[0].link | ['Comment restaurer vos achats', 'guide:purchases'] | Come ripristinare gli acquisti | Il link promette il ripristino ma apre l’articolo in cima, dove si parla di togliere la pubblicità. In italiano, spagnolo e tedesco porta già alla sezione; l’ancora francese esiste | da migliorare | ['Comment restaurer vos achats', 'guide:purchases#restaurer-vos-achats'] |
| 7 | `fr.ts`, privacy.app.list[0].p | Whatool importe et lit vos exports et y cherche des messages sur votre appareil, même sans connexion. | Whatool importa e legge i vostri export e vi cerca messaggi sul dispositivo | Due «et» di fila, e «importe … vos exports» è lo stesso bisticcio | da migliorare | Whatool importe vos discussions, les lit et y cherche des messages sur votre appareil, même sans connexion. |
| 8 | `fr.ts`, privacy.app.list[1].p | indiquent ce qu’ils collectent : identifiants | indicano ciò che essi raccolgono | «Ils» non ha un antecedente chiaro: il soggetto vicino è «les informations», femminile. In una pagina sulla privacy deve essere chiaro chi raccoglie | da migliorare | indiquent ce que ces services collectent : identifiants |
| 9 | `fr.ts`, guide.seo.desc | Exportez une discussion WhatsApp ou LINE sur iPhone, ouvrez-la | Esportate una discussione WhatsApp o LINE su iPhone, apritela | Ricerca: «conversation» nella descrizione | da migliorare | Exportez une conversation WhatsApp ou LINE sur iPhone, ouvrez-la |
| 10 | `export.mdx`, description | Touchez le nom de la discussion, puis « Exporter la discussion ». Les étapes sur iPhone, avec ou sans médias, le contenu du .zip et que faire si l’option manque. | Toccate il nome, poi «Exporter la discussion». I passi, con o senza media, il contenuto del .zip e che fare se l’opzione manca | «Le contenu du .zip et que faire» coordina un nome e una domanda: in francese non regge. Inoltre mancano «WhatsApp» e «conversation», e i caratteri sono 161 | da migliorare | Pour exporter une conversation WhatsApp, touchez son nom, puis « Exporter la discussion ». Les étapes sur iPhone, les médias, le .zip, et si l’option manque. |
| 11 | `open.mdx`, description | Ouvrez le fichier .zip ou .txt exporté par WhatsApp et relisez-le comme une discussion, sur iPhone ou iPad, depuis la feuille de partage ou l’app Fichiers. | Aprite il file esportato e rileggetelo come una discussione | «Relisez-le comme une discussion» ricalca «read it as a chat»; manca «conversation» | da migliorare | Ouvrez le fichier .zip ou .txt exporté par WhatsApp et relisez votre conversation sur iPhone ou iPad, depuis la feuille de partage ou l’app Fichiers. |
| 12 | `open.mdx`, titolo «L’ouvrir directement depuis WhatsApp» | ## L’ouvrir directement depuis WhatsApp | Aprirlo/aprirla direttamente da WhatsApp | Ricalca «Open it straight…»: un titolo che comincia con un pronome non dice che cosa si apre. L’ancora cambia, ma nessun link la usa | da migliorare | ## Ouvrir la discussion directement depuis WhatsApp |
| 13 | `search.mdx`, title | Whatool \| Rechercher dans une discussion WhatsApp sur iPhone | Cercare in una discussione WhatsApp su iPhone | Ricerca: «conversation» nel titolo, l’h1 tiene «discussion» | da migliorare | Whatool \| Rechercher dans une conversation WhatsApp sur iPhone |
| 14 | `search.mdx`, description | Recherchez dans une discussion WhatsApp sur iPhone par mot, expéditeur ou date, ou combinez les trois : les messages d’une personne en un an ou entre deux jours. | … i messaggi di una persona in un anno (di tempo) o fra due giorni | «En un an» vuol dire «nell’arco di un anno», una durata, non «in un certo anno». Manca «conversation», e i caratteri sono 161 | da migliorare | Cherchez dans une conversation WhatsApp par mot, expéditeur ou date, ou les trois à la fois : les messages d’une personne pour une année ou entre deux dates. |
| 15 | `merge.mdx`, title | Whatool \| Comment fusionner des discussions WhatsApp sur iPhone | Come unire discussioni WhatsApp su iPhone | Ricerca: qui è anche la parola dell’app («Fusionner avec d’autres conversations»). L’h1 tiene «discussions» | da migliorare | Whatool \| Comment fusionner des conversations WhatsApp sur iPhone |
| 16 | `merge.mdx`, description | Réunissez deux discussions WhatsApp en une seule chronologie | Riunite due discussioni WhatsApp in una sola cronologia | Come sopra | da migliorare | Réunissez deux conversations WhatsApp en une seule chronologie |
| 17 | `old.mdx`, Aller droit à la bonne période, passo 3 | Whatool n’affiche que cette année-là et s’ouvre sur son dernier message. | Whatool mostra solo quell’anno e si apre sul suo ultimo messaggio | Ricalca «opens at its last message»: Whatool è già aperto, e «son» sembra il messaggio di Whatool | da migliorare | Whatool n’affiche que cette année-là et vous place au dernier message. |
| 18 | `line.mdx`, Export ou sauvegarde | C’est une copie à garder, à lire et dans laquelle chercher des messages. | È una copia da tenere, da leggere e nella quale cercare messaggi | Coordinazione zoppa («à garder, à lire et dans laquelle chercher») | da migliorare | Cette copie sert à garder la discussion, à la lire et à y chercher des messages. |
| 19 | `help.mdx`, Le fichier s’ouvre en texte brut, scheda | Whatool refait du fichier créé par WhatsApp une discussion à lire et dans laquelle chercher, sur votre iPhone ou iPad. | Whatool rifà del file creato da WhatsApp una discussione da leggere e nella quale cercare | Stessa coordinazione zoppa, e «refait du fichier … une discussion» si legge a fatica | da migliorare | Whatool retransforme le fichier créé par WhatsApp en une discussion que vous pouvez lire et où vous pouvez chercher des messages, sur votre iPhone ou iPad. |
| 20 | `help.mdx`, « Limite atteinte » | il n’y a pas encore de place pour une de plus. | non c’è ancora posto per una in più | Ricalca «no room for another one yet»: «pas encore de place» fa pensare che il posto arriverà da solo | da migliorare | il n’y a plus de place pour une autre. |
| 21 | `fr.ts`, faq.purchases.list[2].a | Vous retrouvez vos achats avec le compte Apple qui a servi à les faire ; | Ritrovate gli acquisti con l’account Apple che è servito a farli | Corretto ma macchinoso | gusto | Vous retrouvez vos achats avec le compte Apple utilisé pour les faire ; |
| 22 | `fr.ts`, support.restore.p | Vous retrouvez vos achats avec le compte Apple qui a servi à les faire. | Come sopra | Come sopra | gusto | Vous retrouvez vos achats avec le compte Apple utilisé pour les faire. |
| 23 | `fr.ts`, privacy.policy | policy: 'Politique de confidentialité complète' | Informativa sulla privacy completa | 37 caratteri contro 19: 276 px contro 130, il pulsante più largo del sito. Su iPhone è nascosto, al computer va a capo sotto l’altro. Il link in fondo alla pagina dice già «complète» | gusto | policy: 'Politique de confidentialité' |
| 24 | `fr.ts`, privacy.close.title | Lisez vos discussions exportées et cherchez dans vos messages, sur iPhone et iPad | Leggete le discussioni esportate e cercate nei messaggi | 81 caratteri contro 54 in un titolo molto grande: cinque righe o più | gusto | Lisez et explorez vos discussions exportées, sur iPhone et iPad |
| 25 | `export.mdx`, close.title | Lisez votre discussion exportée et cherchez dans vos messages, sur iPhone et iPad | Come sopra | Come sopra | gusto | Lisez et explorez votre discussion exportée, sur iPhone et iPad |
| 26 | `line.mdx`, close.title | Lisez votre discussion LINE et cherchez dans vos messages, sur iPhone et iPad | Come sopra | Come sopra | gusto | Lisez et explorez votre discussion LINE, sur iPhone et iPad |
| 27 | `export.mdx`, Export ou sauvegarde | Une sauvegarde WhatsApp restaure vos discussions dans WhatsApp quand | Un backup WhatsApp ripristina le discussioni in WhatsApp | In francese una «sauvegarde» permette di ripristinare, non ripristina da sé | gusto | Une sauvegarde WhatsApp permet de restaurer vos discussions dans WhatsApp quand |
| 28 | `open.mdx`, Ouvrir directement depuis WhatsApp | Vous pouvez vous passer de Fichiers. | Potete fare a meno di File | «Fichiers» da solo a fine frase si legge come «fichiers», i file | gusto | Vous pouvez vous passer de l’app Fichiers. |
| 29 | `old.mdx`, Aller droit à la bonne période | réglez plutôt « Du » et « Au ». | regolate piuttosto «Du» e «Au» | «Régler Du et Au» è un po’ secco | gusto | indiquez plutôt les dates « Du » et « Au ». |
| 30 | `search.mdx`, titolo della scheda | Cherchez dans votre propre discussion | Cercate nella vostra propria discussione | Ricalca «in your own chat»: al singolare suona strano | gusto | Cherchez dans vos propres discussions |
| 31 | `help.mdx`, « Importée en partie » | Il arrive comme une nouvelle discussion : vous pouvez ensuite supprimer la première. | Arriva come una nuova discussione | Ricalca «It arrives as a new chat»; l’app dice «Crée une nouvelle discussion» | gusto | Il crée une nouvelle discussion : vous pouvez ensuite supprimer la première. |
| 32 | `purchases.mdx`, lead | Vos achats reviennent quand vous ouvrez Whatool | I vostri acquisti ritornano quando aprite Whatool | Ricalca «come back»; altrove il sito dice «vous retrouvez vos achats» | gusto | Vous retrouvez vos achats quand vous ouvrez Whatool |

## Controlli fatti su tutto il testo

| Controllo | Esito |
|---|---|
| Spazio non separabile (U+00A0) dentro « » e prima di : ; ? ! | Sempre presente. Fanno eccezione, e va bene, il nome dello store «Whatool: recherche de messages» e le righe del file di esempio («Maman: …»), che riproducono la forma originale |
| Apostrofi tipografici, puntini «…», accenti | Nessun apostrofo dritto nei testi, nessun carattere scomposto |
| Etichette fra virgolette | Tutte trovate nei testi dell’app o nella guida di WhatsApp. «Toutes les personnes» e «Aucun achat à restaurer» sono la prima parte dell’etichetta, come in inglese |
| «Vous» | Ovunque |
| Accordi con «discussion» (Prête, Non importée, Importée en partie, exportée, supprimée) | Giusti |
| «Export» e «importation» | «Export» è il file e l’operazione, «importation» l’altro verso. Coppia asimmetrica ma naturale: «export» è nella scheda dello store, «Importation» nell’app. «Exportation» non serve |
| Parole di un solo Paese | Nessuna che ostacoli. «Code QR» va bene anche in Canada; «e-mail» lì è «courriel», ma si capisce ovunque |
| Indirizzi | Giusti e naturali; le quattro ancore fra articoli esistono nelle pagine costruite |
| Nomi di esempio | Famille, Maman, Papa, Hugo, Chloé, plage, Lisbonne 2026, Foot du jeudi: come nel glossario e nelle chat dell’app |
| Regole | Nessun prezzo; LINE descritto senza voci fra virgolette; nessuna ricerca con calendario attribuita a WhatsApp |

## Dubbi

1. **Quanto si cerca «conversation WhatsApp»?** Non ho volumi: i suggerimenti di Google non rispondono da qui. Nei risultati di una ricerca, per l’esportazione i titoli francesi dicono più spesso «discussion(s)», ma «conversation(s)» c’è. Perciò propongo «conversation» nei titoli di home, ricerca e MERGE e nelle descrizioni, e lascio «discussion» nei titoli di esportazione e apertura, dove è anche l’etichetta di WhatsApp.
2. **Anche nel testo visibile?** Le descrizioni servono a chi legge i risultati, non al posizionamento. Tre punti accetterebbero «conversation» senza confondere: `open.mdx`, lead («L’export redevient une conversation, avec ses bulles…»); `export.mdx`, «Export ou sauvegarde» («le fichier texte d’une seule conversation»); `old.mdx`, lead («des années de conversation»). Rompe però la regola di un nome solo: decide Luca.
3. **L’app usa due parole.** Nell’app si legge sia «discussion» sia «conversation» («Fusionner avec d’autres conversations», la scheda «Conversations»). Il sito cita bene; l’incoerenza è da sistemare nell’app.
4. **Spazio non verificato a occhio.** Qui il browser non parte: ho misurato alcuni pulsanti con il carattere del sito e giudicato il resto dalla lunghezza. Da guardare nelle foto: la chiusura di privacy, `export` e `line`, l’h1 di `search` (75 caratteri) e i due pulsanti in cima alla pagina privacy.

## Esiti degli altri testi

Le voci con un’osservazione sono nella tabella sopra; qui c’è tutto il resto.

### Comuni, menu e piè di pagina (fr.ts: close, common, nav, footer)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| close (comune) | Cercate nelle vostre vecchie discussioni su iPhone; gratis, 10 lingue, creato da Luca Rubin, sviluppatore indipendente, dal 2014 | ok |
| common.download | Scaricare nell’App Store: la dicitura francese del badge | ok |
| common.getApp | Scaricare Whatool | ok |
| common.proof | Gratis sull’App Store, iPhone e iPad, le discussioni restano sul dispositivo | ok |
| common.scan, qrAlt | Scansionate con la fotocamera di iPhone o iPad; codice QR di Whatool | ok |
| common.skip, quick, breadcrumb | Vai al contenuto; azioni rapide; percorso di navigazione | ok |
| common.store.* | Nome dello store, di Luca Rubin, gratis, iPhone e iPad, 10 lingue | ok |
| nav.label, menu, guide, faq, support | Principale, Menu, Guida, FAQ, Assistenza | ok |
| nav.cards (3) | Esportare: toccate il nome, poi «Exporter la discussion»; aprire: dal foglio di condivisione o da File; cercare: per parola, mittente o data | ok |
| footer.langs, speaks, choose | Le dieci lingue di Whatool; le lingue dell’app; lingua del sito | ok |
| footer.lede | Leggete le discussioni WhatsApp e LINE esportate e cercate nei messaggi | ok |
| footer.links (4) | Esportare su iPhone; aprire un export; cercare un messaggio; unire con MERGE | ok |
| footer.help, faq, support, news, legalTitle, privacy, legal | Aiuto, FAQ, Assistenza, Novità, Legale, Riservatezza, Informazioni legali | ok |
| footer.trademarks | Marchi dei rispettivi proprietari; non affiliato né all’uno né all’altro | ok |

### Home (fr.ts: home)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo.ogDesc | Aprite le discussioni esportate da WhatsApp e cercate per parola, mittente o data | ok |
| close | Cercate nelle vecchie discussioni; provate prima quella di esempio, poi importate le vostre; Luca Rubin, dal 2014 | ok |
| os | iOS 16.0 o versione successiva | ok |
| lead | Aprite il file che WhatsApp crea e cercate in anni di messaggi; senza account, senza mettere nulla online, anche senza connessione | ok |
| how | Come esportare una discussione | ok |
| art | Tre iPhone in modalità scura: ricerca di «plage» in arancione, elenco, discussione Famille | ok |
| steps.h2, label | Da WhatsApp a Whatool in tre tappe; ognuna con la sua parte di schermo | ok |
| steps.list[0] | Esportate: nome, «Exporter la discussion», «Sans médias» per un file piccolo con i soli messaggi | ok |
| steps.list[1] | Inviatela a Whatool: installato, toccate «Importer dans Whatool»; importa da solo. Famille sotto Arrivées | ok |
| steps.list[2] | Lanciate una ricerca: parola, mittente o periodo; tutti i risultati evidenziati | ok |
| privacy.* | Le discussioni restano su iPhone; nessun messaggio a un server; niente account; si aprono in aereo o all’estero; saperne di più | ok |
| search.* | Cercate per parola, mittente e data; i messaggi di Maman nel 2024 con «plage»; dritti al giorno; in una o in tutte; pannello Filtres | ok |
| keep.* | Una copia che sopravvive al telefono; esportate prima di cambiarlo, tenete in File o iCloud Drive; anche anni dopo; quattro file zip | ok |
| merge.* | MERGE riunisce più discussioni in una sola cronologia; mittente e ora del file; registrazione | ok |
| faq.h2, all | Domande su Whatool; vedere tutte le domande | ok |
| faq.list (4) | Resta privata: sì; provare prima: discussione di esempio; esportata anni fa: .zip e .txt; non è di WhatsApp, app indipendente dal 2014 | ok |

### FAQ (fr.ts: faq)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo.title | FAQ: discussioni WhatsApp esportate su iPhone e iPad (65 caratteri) | ok |
| h1, lead, art | Domande sulle discussioni esportate; risposte brevi con link alla guida; Famille aperta | ok |
| app: che cosa fa | Apre le discussioni esportate da WhatsApp o LINE, per leggerle e cercarvi | ok |
| app: tutte insieme | Sì, in una o in tutte, filtri combinabili, dritti al giorno senza scorrere | ok |
| app: MERGE | Riunisce più discussioni in ordine; mittente e ora del file | ok |
| app: di WhatsApp? | No, indipendente, di Luca Rubin, non affiliata né all’uno né all’altro | ok |
| app: dispositivi, lingue | iPhone e iPad con iOS 16 o successivo; le dieci lingue, tutte | ok |
| privacy: escono dal telefono? | No: importate, lette e conservate sul dispositivo, nessuna a un server | ok |
| privacy: account | No: né account da creare né credenziali da inserire; anche senza connessione | ok |
| privacy: pubblicità | Sì, tramite Google AdMob, che non ha mai accesso alle discussioni; un acquisto la toglie; scelta in «Options de confidentialité» dove è chiesto il consenso | ok |
| import: portare una discussione | Installate prima Whatool; nome, «Exporter la discussion», «Sans médias» se chiesto; «Importer dans Whatool» o «Modifier les actions…» | ok |
| import: già salvato | Un file in File o iCloud Drive si apre allo stesso modo | ok |
| import: discussione eliminata | Il file è una copia a parte e resta com’è | ok |
| import: «Exporter la discussion» assente | Probabilmente «Discussion restreinte», o quella che ha sostituito; un admin dal telefono principale, o ciascuno dei due | ok |
| import: foto e vocali | No, solo testo: meglio «Sans médias» | ok |
| import: backup iCloud | No, una discussione esportata alla volta; il backup resta com’è | ok |
| purchases.h2, alt | Versione gratuita e acquisti; Famille appena importata | ok |
| purchases: è gratis? | Sì, fino a 3 discussioni; acquisti facoltativi: pubblicità, limite di MERGE, più spazio | ok |
| purchases: provarlo | «Essayer avec la discussion d’exemple»; si elimina quando si vuole | ok |
| purchases: nuovo iPhone, resto | Réglages, «Fonctions supplémentaires», «Restaurer»; controllate quale account Apple usate | ok |

### Assistenza (fr.ts: support)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo | Assistenza per le discussioni esportate; guide, segnalare, ripristinare | ok |
| h1, lead | Assistenza Whatool; se la vostra domanda non c’è, scriveteci | ok |
| toReport, toRestore, art | Segnalare un problema; ripristinare gli acquisti; pagina Aide | ok |
| try.* | Cominciate da guida e FAQ; esportare; se non si apre, per esempio quando «Exporter la discussion» è introvabile; FAQ | ok |
| report.* | Più rapido dall’app: Réglages, «Signaler un problème»; l’e-mail indica già le versioni; indirizzo; versione, modello, che cosa è successo | ok |
| restore.h2, resto di p, art | Su un nuovo dispositivo o dopo la reinstallazione: Réglages, «Fonctions supplémentaires», «Restaurer» | ok |

### Privacy e note legali (fr.ts: privacy, legal)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| privacy.seo | Le discussioni restano sul dispositivo (66 caratteri); che cosa raccoglie l’app e le vostre scelte | ok |
| privacy.close.line | Le discussioni non sono mai inviate a un server | ok |
| privacy.h1, lead, art | Restano sul dispositivo; nessun messaggio a un server; nessun account necessario | ok |
| privacy.app.h2, titoli | L’app; le discussioni esportate; pubblicità e statistiche; le scelte sulla pubblicità | ok |
| privacy.app.list[0], seconda frase | I messaggi non sono trasmessi a nessuno, nemmeno allo sviluppatore | ok |
| privacy.app.list[1], resto | Pubblicità con AdMob, uso misurato con Firebase; identificatori, posizione approssimativa, dati pubblicitari; le discussioni non ne fanno parte | ok |
| privacy.app.list[2] | Un acquisto toglie la pubblicità; scelta modificabile in «Options de confidentialité» | ok |
| privacy.app.link, alt | Leggere l’informativa completa dell’app; quattro file | ok |
| privacy.site.* | Niente cookie né misura dell’audience, quindi niente banner; GitHub registra gli IP; i pulsanti portano pagina e posizione; nulla su di voi | ok |
| legal.seo, h1, lead, art, h2 | Informazioni legali; marchi, licenza e crediti | ok |
| legal.trademarks.* | Marchi dei proprietari; non affiliata, approvata né sponsorizzata; marchi Apple negli Stati Uniti e altrove; segnalateci un problema | ok |
| legal.license, maker, fonts | Codice MIT, testi, immagini e marchio riservati; Luca Rubin; Manrope e JetBrains Mono | ok |

### Indice della guida e parti fisse (fr.ts: guide, article)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo.title, ogTitle, h1 | Guida alle discussioni WhatsApp esportate su iPhone | ok |
| lead, start, art | Esportare, aprire, trovare il messaggio; cominciare dall’export; pagina Aide e foglio di condivisione | ok |
| out, read, help | Esportare le discussioni; leggerle e cercare un messaggio; aiuto e risoluzione di problemi (uguali a group negli articoli) | ok |
| cards (8) | Esportare WhatsApp, esportare LINE, aprire, cercare, ritrovare vecchi messaggi, unire, ripristinare, se non si apre; ognuna con la sua riga | ok |
| video, importAlt | Ricerca in Famille con i risultati evidenziati; file da 17 Ko e freccia | ok |
| article.onPage, related, proof | In questa pagina; guide associate; gratis, resta sul dispositivo | ok |
| article.who | Gruppo: un admin disattiva «Discussion restreinte», poi esportate di nuovo; a due: toccate il nome e disattivatela | ok |
| article.file | File aperto come testo semplice; cinque messaggi sulla spiaggia, naturali in francese | ok |

### Articoli

| Articolo e parte | Retrotraduzione | Esito |
|---|---|---|
| export: title, h1, lead, install, jump, label, related | Come esportare; nome in alto, scorrete, «Exporter la discussion», media sì o no, dove inviare; installate prima Whatool | ok |
| export: cinque passi, figura | Discussione, nome, scorrere, media (tre voci esatte), foglio di condivisione con le destinazioni | ok |
| export: scheda | In File è solo un lungo testo; Whatool ne rifà una discussione; passo 5, «Modifier les actions…» | ok |
| export: contenuto | Un .zip con il nome della discussione; testo con mittente e ora, media se inclusi; i messaggi a lettura unica non sono esportati; è una copia | ok |
| export: export o backup, resto | L’export è il testo di una sola discussione; WhatsApp non lo reimporta | ok |
| export: «Exporter la discussion» introvabile | «Discussion restreinte», prima «Confidentialité avancée de la discussion»; chi può cambiarla | ok |
| line: title, descrizione, h1, lead, install, label, related | Esportare LINE: menu, impostazioni, opzione della cronologia, descritte senza virgolette | ok |
| line: quattro passi | Come sopra; «il nome può cambiare secondo la lingua di LINE» è un’aggiunta voluta, come nelle altre lingue | ok |
| line: scheda | «Importer dans Whatool», freccia, «Quelle app ?», «Choisir», LINE | ok |
| line: contenuto, backup | Solo i messaggi che appaiono; LINE non ripristina da questo file; per cambiare telefono, il backup di LINE | ok |
| open: title, h1, lead, label, related, close | Installate, condividete il .zip, toccate «Importer dans Whatool»; torna una discussione; nulla da decomprimere | ok |
| open: sei passi, figura | Installare, trovare l’export, tenere il dito e «Partager», importare, freccia, «Prête» e chi siete | ok |
| open: scheda | Il .zip contiene un lungo testo; Whatool ridà bolle, nomi e date | ok |
| open: direttamente da WhatsApp, resto | Esportate e toccate subito «Importer dans Whatool» | ok |
| open: quali file | .zip di oggi, .txt di prima, testi di LINE; un backup iCloud è un’altra cosa | ok |
| open: «Quelle app ?» | Riconosce l’inizio del nome; altrimenti «Choisir» | ok |
| search: h1, lead, install, jump, label, related, close | Cercare per parola, mittente o data; affinare, anche tutto insieme | ok |
| search: tre passi | Campo sotto il nome, parola, Rechercher; dal più recente; frecce; «Résultats seulement» | ok |
| search: per mittente, per data | «Personnes», «Toutes les personnes», «Période», «Du», «Au», «OK»; un punto segna i giorni con messaggi | ok |
| search: combinare, scheda | «plage», Maman, 2024; filtri tolti uno a uno; anche senza connessione; discussione di esempio | ok |
| search: che cosa può fare WhatsApp | Cerca una parola e porta a una data; per persona, anno o periodo, Whatool | ok |
| search: in tutte; consigli | Campo sopra l’elenco, risultati per discussione; più parole, frase esatta, «anniv», «cafe» | ok |
| old: title, descrizione, h1, lead, install, label, related, close | Ritrovare vecchi messaggi: toccate l’anno che ricordate, senza scorrere | ok |
| old: passi 1 e 2, figura | Esportate, aprite, pulsante Filtres con tre linee | ok |
| old: primi messaggi; solo una parola | Il calendario comincia dal primo giorno; basta qualche lettera; cercate in tutte | ok |
| old: scheda, conservare, messaggi eliminati | L’export resta com’è; iCloud Drive; se eliminato prima dell’export, non si recupera | ok |
| merge: h1, lead, install, jump, label, related, close | Esportatele, apritele, «Fusionner avec d’autres conversations»; in WhatsApp restano come sono | ok |
| merge: cinque passi | Importare, dire chi siete, «…», scegliere e «OK», avviso e «OK»; «MODE MERGE»; separate al ritorno | ok |
| merge: quando serve, scheda, cercare | Cambio di numero, viaggio, festa di famiglia; cerca in tutte insieme; mittente e ora del file | ok |
| purchases: title, descrizione, h1, jump, label, related, close | Togliere la pubblicità e ripristinare gli acquisti | ok |
| purchases: togliere, che cosa acquistare | Prezzo nella vostra valuta, si paga una volta; tre discussioni gratis; MERGE fino a 5 o senza limite; tutto insieme | ok |
| purchases: «Limite atteinte» | Raggiunte le 3 discussioni, l’esempio conta; quella in attesa si importa da sola; MERGE gratis due alla volta | ok |
| purchases: ripristinare; «Aucun achat à restaurer»; manca qualcosa | Account Apple giusto, «Restaurer», non si paga di nuovo; stesso messaggio se già attivi; scriveteci | ok |
| help: title, descrizione, h1, lead, jump, label, related, close | Non si apre? Controllate il .zip e che «Importer dans Whatool» sia attivo | ok |
| help: testo semplice; azione assente | WhatsApp esporta così; installato, un file alla volta, «Modifier les actions…» | ok |
| help: «Exporter la discussion»; «Quelle app ?»; «Non importée» | «Discussion restreinte»; scegliete l’app; usate il file così com’è, esportate di nuovo | ok |
| help: «Importée en partie», resto | Tiene i messaggi letti; se manca qualcosa, esportate e importate di nuovo | ok |
| help: foto, tempo, ancora problemi | Solo testo; una discussione alla volta; «Signaler un problème» o e-mail, senza allegare la discussione | ok |

## Decisioni (19-12-2026)

Applicate tutte le 32 osservazioni, con una modifica alla 3: «tout reste sur votre iPhone ou iPad» promette troppo, perché l'app usa AdMob e Firebase; la descrizione dice «vos messages restent sur votre appareil». Dubbio 2: nel testo visibile resta sempre «discussion», la parola di WhatsApp; «conversation» sta solo nei titoli e nelle descrizioni per Google.

Nel file d'esempio «Chloé» è diventata «Camille», chi usa il telefono nella chat vetrina (segnalato dal revisore dell'indonesiano).

## Testi accorciati dopo la revisione

- Link nella pagina Privacy: accorciato per ragioni di spazio in «Lire la politique de confidentialité». Un revisore indipendente ha fatto notare che così non si capisce più che è la politica dell'app: ora è «Politique de confidentialité de l’app».

## Catture in francese (22-12-2026, whatool-swift#553)

Le persone del foglio Filtri vanno su due righe e «Au» esce dallo schermo: il ritaglio si ferma a «Du», e i due testi alternativi lo dicono (controllati dal revisore). Un revisore indipendente ha confrontato i testi con le catture francesi della 3.0. Applicato: la riga del file d'esempio dice «Je prépare les sandwichs», come il messaggio nelle catture; «17 ko» come in iOS. Respinti: «Restaurer les achats», «Fusionner avec d’autres discussions» e «MODE FUSION», che sono della 3.0, mentre i testi seguono la 2.5 sullo Store (si cambia con la 3.0: #56); la lente della tastiera, la pagina «Pas à pas» e la descrizione della segnalazione, che seguono il testo inglese approvato.
