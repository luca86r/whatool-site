# Revisione indipendente dello spagnolo (#3)

La traduzione è fedele, corretta e scorrevole: niente promesse in più, niente prezzi, etichette di WhatsApp e di iOS esatte. Da correggere quattro errori: un'etichetta che l'app non mostra dove diciamo, una frase sgrammaticata, e «Pachanga» (due testi), che in America Latina vuol dire «festa».
Il resto sono ritocchi: soprattutto parole della sola Spagna, perché la maggior parte dei lettori è in America Latina.

**Come ho verificato.** Ho letto ogni testo accanto all'inglese. Ho confrontato le etichette con i testi dell'app (`es.strings`, `.ext`, `.main`), con la guida di WhatsApp `es_ES` ed `es_LA` (identiche nelle voci citate) e con i testi di iOS 26.5 in `es` ed `es_419` (identici per Compartir, Editar acciones…, Guardar en Archivos, Archivos, Mensajes, Notas). **Non ho visto le pagine fotografate**: nel mio ambiente Chrome non parte. Lo spazio è giudicato solo dal numero di caratteri.

## Osservazioni

In `es.ts` la chiave; negli articoli il nome del file e il titolo della sezione.

| N. | Dove | Testo attuale | Retrotraduzione | Problema | Gravità | Correzione |
|---|---|---|---|---|---|---|
| 1 | `purchases.mdx`, Si Whatool dice «Límite alcanzado» | Al combinar, significa que has elegido más de dos chats: la versión gratuita combina dos a la vez. | Quando unisci, significa che hai scelto più di due chat: la versione gratuita ne unisce due alla volta. | In inglese i due avvisi sono uguali («Limit reached»). In spagnolo no: l'avviso di MERGE è «Se ha alcanzado el límite», «Límite alcanzado» compare solo importando. | errore | Al combinar, el aviso es «Se ha alcanzado el límite» y significa que has elegido más de dos chats: la versión gratuita combina dos a la vez. |
| 2 | `es.ts`, `home.keep.alt` | Pachanga del jueves | Partitella del giovedì (Spagna); festa del giovedì (America Latina) | In Messico, Colombia ed Ecuador «pachanga» è una festa. L'app stessa, nelle chat per il Messico, usa «Fut del jueves». | errore | Fútbol del jueves |
| 3 | `es.ts`, `privacy.app.alt` | Pachanga del jueves | come sopra | come sopra | errore | Fútbol del jueves |
| 4 | `line.mdx`, Exportación o copia de seguridad | Es una copia para guardar, leer y buscar en ella. | È una copia da conservare, leggere e cercarci dentro. | Costruzione sbagliata: i primi due verbi restano senza oggetto. | errore | Es una copia para guardarla, leerla y buscar en ella. |
| 5 | `export.mdx` (description e passo 4, due volte), `open.mdx` (Qué archivos se abren), `help.mdx` (due volte nei testi, una nel titolo) | vídeos | video | Grafia della sola Spagna: iOS per l'America Latina scrive sempre «video», e così la scheda dello store messicana. «Videos» è corretto anche in Spagna. | da migliorare | videos |
| 6 | `open.mdx`, passo 6 | Cuando en el chat ponga «Listo», tócalo. | Quando sulla chat c'è scritto «Listo», toccala. | «Poner» per «esserci scritto» si usa solo in Spagna. | da migliorare | Cuando el chat muestre «Listo», tócalo. |
| 7 | `open.mdx`, passo 3 | Mantén pulsado el archivo y toca «Compartir». | Tieni premuto il file e tocca «Compartir». | iOS dice «mantén pulsado» solo in Spagna; in America Latina «mantén presionado», che si capisce anche in Spagna ed è la voce aggiornata del glossario. | da migliorare | Mantén presionado el archivo y toca «Compartir». |
| 8 | `help.mdx`, El archivo se abre como texto sin formato | mantén pulsado el `.zip` en Archivos | tieni premuto il `.zip` in File | come la 7 | da migliorare | mantén presionado el `.zip` en Archivos |
| 9 | `es.ts`, `home.keep.p` | El chat con alguien que ya no está, | La chat con qualcuno che non c'è più, | L'inglese dice «qualcuno che ti manca»; qui diventa una persona morta. | da migliorare | El chat con alguien a quien extrañas, |
| 10 | `es.ts`, `home.seo.desc` | Gratis, sin cuenta y sin conexión: se quedan en tu dispositivo. | Gratis, senza account e senza connessione: restano sul tuo dispositivo. | Non si capisce che cosa resta: il soggetto è nella frase prima. | da migliorare | Gratis, sin cuenta y sin conexión. Tus chats no salen del dispositivo. |
| 11 | `es.ts`, `guide.seo.desc` | Paso a paso, con los textos de WhatsApp. | Passo dopo passo, con i testi di WhatsApp. | «Textos» si legge come «messaggi»; l'inglese parla delle etichette. | da migliorare | Paso a paso, con las opciones que ves en WhatsApp. |
| 12 | `es.ts`, `support.try.help.p` | Desde «Exportar chat», que no aparece, hasta un archivo que Whatool no puede leer. | Da «Exportar chat», che non compare, a un file che Whatool non può leggere. | Con le virgole sembra che «Exportar chat» non compaia mai. | da migliorare | Desde la opción «Exportar chat» que no aparece hasta un archivo que Whatool no puede leer. |
| 13 | `es.ts`, `guide.cards.help` | Qué comprobar: desde «Exportar chat», que no aparece, hasta un archivo que Whatool no puede leer. | Che cosa controllare: da «Exportar chat», che non compare, a un file che Whatool non può leggere. | come la 12 | da migliorare | Qué comprobar: desde la opción «Exportar chat» que no aparece hasta un archivo que Whatool no puede leer. |
| 14 | `line.mdx`, description | abre el menú del chat, entra en los ajustes y exporta el historial. Luego léelo en Whatool. | apri il menu della chat, entra nelle impostazioni ed esporta la cronologia. Poi leggila in Whatool. | Manca la ricerca, che l'inglese nomina. | da migliorare | en el menú del chat, entra en los ajustes y exporta el historial. Luego léelo y busca en Whatool. |
| 15 | `search.mdx`, title | Whatool \| Buscar en chats de WhatsApp por palabra, remitente o fecha | Whatool \| Cercare nelle chat di WhatsApp per parola, mittente o data | 68 caratteri: Google può tagliare «fecha». | da migliorare | Whatool \| Buscar en chats de WhatsApp: palabra, remitente o fecha |
| 16 | `search.mdx`, Qué puede hacer WhatsApp | un año entero o el tiempo entre dos fechas | un anno intero o il tempo fra due date | Calco dall'inglese: non si «vede il tempo». | da migliorare | un año entero o lo que se escribió entre dos fechas |
| 17 | `es.ts`, `article.file.label` | el remitente y las palabras | il mittente e le parole | Calco di «the words». | da migliorare | el remitente y el texto |
| 18 | `merge.mdx`, Para qué sirve combinar chats | los mensajes que intercambiaron aparte | i messaggi che si sono scambiati a parte | Non si capisce chi: in Spagna si legge «loro», in America Latina «voi». | da migliorare | los mensajes que se enviaron aparte |
| 19 | `es.ts`, `faq.purchases.alt` | recién importado arriba del todo, listo para abrir | appena importata in cima a tutto, pronta da aprire | «Arriba del todo» è della Spagna. | da migliorare | recién importado en primer lugar, listo para abrir |
| 20 | `es.ts`, `home.faq.list[0].a` | y no envía nada de él a un servidor. | e non invia niente di essa a un server. | «Nada de él» è goffo, in una risposta importante. | da migliorare | y no lo envía a ningún servidor. |
| 21 | `line.mdx`, lead e passo 2 | toca el icono del menú en la parte superior | tocca l'icona del menu in alto | In America Latina iOS scrive «ícono»; senza la parola il problema sparisce. | gusto | toca el menú en la parte superior |
| 22 | `es.ts`, `faq.import.list[3].a` | el ajuste al que sustituyó | l'impostazione che ha sostituito | Non è immediato chi sostituisce chi; WhatsApp usa «reemplazar». | gusto | el ajuste al que reemplaza |
| 23 | `es.ts`, `home.steps.list[2].p` | marca un intervalo de fechas | segna un intervallo di date | «Marcar» fa pensare a una casella. | gusto | define un intervalo de fechas |
| 24 | `search.mdx`, Buscar por fecha | marca «Desde» y «Hasta» en el calendario | segna «Desde» e «Hasta» nel calendario | come la 23 | gusto | elige las fechas «Desde» y «Hasta» en el calendario |
| 25 | `es.ts`, `home.steps.list[1].p` | Con Whatool en tu iPhone, | Con Whatool sul tuo iPhone, | L'inglese dice «installata»: è la condizione perché la voce compaia. | gusto | Con Whatool ya instalada, |
| 26 | `merge.mdx`, Para qué sirve combinar chats | Una celebración familiar: | Una festa di famiglia: | L'inglese dice «evento», più largo. | gusto | Un evento familiar: |
| 27 | `merge.mdx`, Para qué sirve combinar chats | lo que Mamá escribió a todos | ciò che Mamma ha scritto a tutti | Più naturale con «les». | gusto | lo que Mamá les escribió a todos |
| 28 | `old.mdx`, Ve directamente a la época que recuerdas | Si sabes los días, usa | Se sai i giorni, usa | Un po' secco. | gusto | Si sabes qué días fueron, usa |
| 29 | `es.ts`, `article.file.lines[3]` e `[4]` | Leo: Yo llevo la pelota / Anna: Salimos a las 10, ya no cabe nada más | Leo: Io porto il pallone / Anna: Partiamo alle 10, non ci sta più niente | Il glossario ora dà per lo spagnolo i nomi delle chat vetrina: Pablo e Lucía. «Anna» con due enne non è spagnolo. | da migliorare | Pablo: Yo llevo la pelota / Lucía: Salimos a las 10, ya no cabe nada más |

## Esiti di tutti gli altri testi

Dove c'è un numero, il testo è buono tranne il punto dell'osservazione.

### Testi comuni (`common`), menu (`nav`), piè di pagina (`footer`)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| `close` (chiusura comune) | Cerca nelle tue chat vecchie dall'iPhone. Gratis per iPhone e iPad, in 10 lingue. Creata da Luca Rubin, sviluppatore indipendente, sull'App Store dal 2014. | ok |
| `common.download` | Scarica sull'App Store | ok |
| `common.get` | Ottieni Whatool gratis | ok |
| `common.getApp` | Scarica Whatool | ok |
| `common.proof` | Gratis sull'App Store · iPhone e iPad · Le chat restano sul tuo dispositivo | ok |
| `common.scan` | Inquadra il codice con la fotocamera di iPhone o iPad | ok |
| `common.qrAlt` | Codice QR di Whatool sull'App Store | ok |
| `common.skip`, `quick`, `breadcrumb` | Vai al contenuto; Azioni rapide; Percorso di navigazione | ok |
| `common.store` (4 testi) | Whatool sull'App Store: Whatool: ricerca nelle chat, di Luca Rubin, gratis; nome come nello store; Gratis sull'App Store; iPhone e iPad · 10 lingue | ok |
| `nav.label`, `menu`, `guide`, `faq`, `support` | Principale, Menu, Guida, Domande, Assistenza | ok |
| `nav.cards` export | Esportare una chat su iPhone; Tocca il nome e poi «Exportar chat» | ok |
| `nav.cards` open | Aprire una chat esportata; Dal foglio di condivisione o da File | ok |
| `nav.cards` search | Cercare in una chat; Per parola, mittente o data | ok |
| `footer.langs`, `speaks`, `choose` | Le dieci lingue di Whatool; L'app parla; Lingua del sito | ok |
| `footer.lede` | Leggi le chat esportate di WhatsApp e LINE e cercaci dentro su iPhone e iPad. | ok |
| `footer.guide`, `links` | Guida; Esportare su iPhone; Aprire un export; Cercare in una chat; Unire con MERGE | ok |
| `footer.help` … `legal` | Aiuto, Domande frequenti, Assistenza, Novità, Legale, Privacy, Note legali | ok |
| `footer.trademarks` | WhatsApp e LINE sono marchi dei loro proprietari; Whatool non è affiliata a loro. | ok |

### Home (`home`)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| `seo.title` | Aprire chat esportate di WhatsApp su iPhone e iPad (61 caratteri) | ok |
| `seo.desc` | Apri chat esportate di WhatsApp su iPhone e iPad e cerca per parola, mittente o data… | 10 |
| `seo.ogDesc` | Apri le chat che esporti da WhatsApp e cercaci dentro per parola, mittente o data. | ok |
| `close` | Cerca nelle tue chat vecchie dall'iPhone. Gratis sull'App Store. Prova prima la chat d'esempio e poi porta le tue… | ok |
| `os` | iOS 16.0 o successivo | ok |
| `h1` | Cerca nelle tue chat esportate di WhatsApp dall'iPhone | ok |
| `lead` | Apri il file che WhatsApp crea quando esporti una chat e cerca in anni di messaggi… Senza account, senza caricare niente, e funziona senza connessione. | ok |
| `how` | Vedi come esportare una chat | ok |
| `art` | Whatool in modalità scura su tre iPhone: davanti la ricerca di «playa» in tutte le chat, risultati in arancione; accanto la lista con Familia appena importata e la chat Familia aperta | ok |
| `steps.h2`, `label` | Da WhatsApp a Whatool in tre passi; i tre passi, ognuno con la parte dello schermo in cui avviene | ok |
| `steps.list[0]` | Esporta la chat. Apri la chat, tocca il nome e poi «Exportar chat». Scegli «Sin archivos multimedia» per un file piccolo, solo con i messaggi. Alt: il foglio di condivisione, con Whatool e Importar en Whatool | ok |
| `steps.list[1]` | Inviala a Whatool. Tocca «Importar en Whatool» nel foglio di condivisione. Whatool importa la chat da sola. Alt: la lista con Familia in Entrantes, pronta da aprire | 25 |
| `steps.list[2]` | Cercaci dentro. Scrivi una parola, scegli un mittente o un intervallo di date. Whatool evidenzia tutti i risultati. Alt: quattro messaggi trovati, in arancione | 23 |
| `privacy.h2`, `p` | Le tue chat restano sul tuo iPhone. Whatool legge e conserva i messaggi sul dispositivo e non ne invia nessuno a un server. Non serve un account, e le chat si aprono anche senza connessione, in aereo o in un altro Paese. | ok |
| `privacy.link`, `art` | Leggi i dettagli sulla privacy; la chat Familia aperta, i messaggi letti sul telefono | ok |
| `search.h2`, `p`, `more` | Cerca per parola, mittente e data. Combina i filtri per trovare tutti i messaggi che Mamá ha inviato nel 2024 e che nominano la [playa]. Vai subito a un giorno invece di scorrere anni di messaggi. Cerca in una chat o in tutte insieme. | ok |
| `search.art` | Whatool cerca «playa» nella chat Familia, Filtros aperto: Mamá scelta in Personas, gli anni in Periodo | ok |
| `keep.h2`, `p` | Una copia che dura più del telefono. …il gruppo di un viaggio. Esportale prima di cambiare telefono, conservale in File o iCloud Drive, e Whatool le apre su qualsiasi iPhone o iPad, anni dopo. | 9 |
| `keep.alt` | Quattro chat esportate nell'app File: Familia, Lisboa 2026, Mamá e …, ognuna un file zip con data e dimensione | 2 |
| `merge.h2`, `p` | MERGE unisce più chat in una sola linea del tempo. Un viaggio organizzato nel gruppo, in una chat a parte e con tua sorella si legge come una conversazione sola, in ordine. Ogni messaggio conserva mittente e ora dell'export. | ok |
| `merge.art`, `video` | Familia e Lisboa 2026 selezionate nella lista, accanto alla registrazione delle due lette insieme; registrazione: due chat scelte con MERGE e lette in una sola linea del tempo | ok |
| `faq.h2`, `all` | Domande su Whatool; Vedi tutte le domande | ok |
| `faq.list[0]` | La mia chat è privata? Sì. Whatool la legge e la conserva sul dispositivo… | 20 |
| `faq.list[1]` | Posso provare l'app prima di esportare qualcosa? Sì. Apri la chat d'esempio e cercaci subito. | ok |
| `faq.list[2]` | Posso aprire una chat esportata anni fa? Sì. Gli export .zip di oggi e i file .txt più vecchi, dal foglio di condivisione, File o iCloud Drive. | ok |
| `faq.list[3]` | Whatool è di WhatsApp? No. App indipendente di Luca Rubin, sull'App Store dal 2014, non affiliata a WhatsApp. | ok |

### Domande frequenti (`faq`)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| `seo` | Domande frequenti: chat esportate di WhatsApp. Risposte brevi: dove stanno le chat, come importarne una, come cercare, come ripristinare gli acquisti. (60 e 150 caratteri) | ok |
| `h1`, `lead`, `art` | Domande sulle chat esportate di WhatsApp su iPhone; Whatool le apre e ti permette di cercarci, risposte brevi con un link alla guida; la chat Familia aperta | ok |
| `app.h2`, `list[0]` | L'app. Che cosa fa Whatool? Apre le chat che esporti da WhatsApp o LINE e ti permette di leggerle e cercarci. Link: Come aprire una chat esportata | ok |
| `app.list[1]` | Posso cercare in tutte le chat insieme? Sì, in una o in tutte, per parola, mittente o intervallo di date, combinando i filtri. Vai subito a un giorno. Link: Come cercare in una chat | ok |
| `app.list[2]` | Che cosa fa MERGE? Unisce più chat in una linea del tempo, in ordine; mittente e ora restano. Link: Come unire chat di WhatsApp | ok |
| `app.list[3]` | Whatool è di WhatsApp? No. App indipendente; apre export di WhatsApp e LINE, non affiliata a nessuna delle due. | ok |
| `app.list[4]`, `[5]` | Su quali dispositivi funziona? iPhone e iPad con iOS 16 o successivo. In quali lingue? Le dieci, tutte elencate. | ok |
| `privacy.h2`, `alt` | Privacy; una chat aperta con la ricerca «playa» | ok |
| `privacy.list[0]` | Le mie chat escono dal telefono? No. Le importa, legge e conserva sul dispositivo e non ne invia nessuna a un server. Link: Privacy | ok |
| `privacy.list[1]` | Mi serve un account? No. Non chiede di crearne uno né di accedere, e apre le chat senza connessione. | ok |
| `privacy.list[2]` | La versione gratuita mostra annunci? Sì, con Google AdMob; non vedono mai le chat. Un acquisto li elimina; dove si chiede il consenso, si cambia in Ajustes → «Opciones de privacidad». | ok |
| `import.h2`, `list[0]` | Importare una chat di WhatsApp. Come porto una chat in Whatool? Installa prima Whatool; nome, «Exportar chat», «Sin archivos multimedia» se lo chiede; «Importar en Whatool», o «Editar acciones…» e aggiungila. | ok |
| `import.list[1]` | Posso aprire un export salvato prima? Sì, da File o iCloud Drive si apre allo stesso modo. | ok |
| `import.list[2]` | Posso conservare una chat dopo averla eliminata in WhatsApp? Sì. L'export è una copia a parte e non cambia. Conservala, e Whatool la apre su qualsiasi iPhone o iPad. | ok |
| `import.list[3]` | Perché non compare «Exportar chat»? Probabilmente è attivo «Chat limitado», o «Privacidad avanzada del chat». Finché è attivo nessuno può esportare. In un gruppo lo disattiva un amministratore dal telefono principale; in due, chiunque dei due. | 22 |
| `import.list[4]` | Posso vedere foto e note vocali? No. Whatool legge il testo; per questo si sceglie «Sin archivos multimedia». | ok |
| `import.list[5]` | Whatool può aprire il mio backup di WhatsApp su iCloud? No. Apre le chat che esporti, una alla volta. Il backup resta com'è. | ok |
| `purchases.h2`, `list[0]` | Versione gratuita e acquisti. È gratis? Sì, si scarica gratis e conserva fino a 3 chat. Gli acquisti facoltativi eliminano gli annunci, fanno spazio ad altre chat e tolgono il limite di MERGE. | ok |
| `purchases.list[1]` | Posso provarla prima di esportare? Sì. Tocca «Prueba con el chat de ejemplo»; la elimini quando vuoi. | ok |
| `purchases.list[2]` | Come ripristino gli acquisti su un iPhone nuovo? Ajustes, «Características adicionales», «Restaurar». Tornano con l'account Apple usato; se manca qualcosa, controlla quale account è attivo. | ok |
| `purchases.alt` | La lista di Whatool: la chat Familia appena importata… | 19 |

### Assistenza (`support`)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| `seo` (3 testi) | Assistenza: aiuto con le chat esportate. Le guide da vedere prima, come segnalare un problema, come ripristinare gli acquisti. Assistenza di Whatool | ok |
| `h1`, `lead` | Assistenza di Whatool per chat esportate di WhatsApp. La maggior parte dei dubbi ha già risposta nella guida o nelle domande; se il tuo non c'è, scrivici. | ok |
| `toReport`, `toRestore`, `art` | Segnalare un problema; Ripristinare acquisti; la pagina di aiuto di Whatool | ok |
| `try.h2`, `export`, `faq` | Comincia dalla guida e dalle domande; Come esportare una chat su iPhone, tocca il nome e poi «Exportar chat»; Domande frequenti su Whatool: privacy, importazione, versione gratuita e acquisti | ok |
| `try.help.h3`, `p` | Se una chat esportata non si apre | 12 |
| `report.h2`, `lead` | Segnalare un problema. Il modo più rapido è dall'app: Ajustes e poi «Informe de error». L'email include già le versioni di iOS e dell'app. | ok |
| `report.write`, `list` | Puoi anche scrivere a […]. Raccontaci: la versione dell'app, in Ajustes → «Versión»; modello e versione di iOS; che cosa hai fatto e che cosa è successo invece | ok |
| `report.art` | Fine delle impostazioni: Recomienda Whatool, Sitio web oficial, Informe de error, Versión | ok |
| `restore` (3 testi) | Ripristinare i tuoi acquisti: dispositivo nuovo o app reinstallata, Ajustes, «Características adicionales», «Restaurar»; stesso account Apple. Alt: il pulsante per ripristinare | ok |

### Privacy (`privacy`)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| `seo` | Privacy: le tue chat restano sul tuo dispositivo. Non ne invia nessuna a un server. Quali dati raccoglie l'app e che cosa puoi scegliere. | ok |
| `close` | Leggi le tue chat esportate e cercaci su iPhone e iPad. Le tue chat non vengono mai inviate a un server. | ok |
| `h1`, `lead`, `policy`, `art` | Le tue chat restano sul tuo dispositivo; non ne invia nessuna a un server, non serve un account; Informativa completa; una chat aperta con la ricerca «playa» | ok |
| `app.h2`, `list[0]` | L'app. Le tue chat esportate: Whatool le importa, le legge e ci cerca sul dispositivo, anche senza connessione. I messaggi non arrivano a nessuno, nemmeno allo sviluppatore. | ok |
| `app.list[1]` | Annunci e statistiche: annunci con Google AdMob, misura dell'uso con Google Firebase. L'etichetta dell'App Store dice che cosa raccolgono: identificatori, posizione approssimativa, dati pubblicitari. Le chat non ne fanno parte. | ok |
| `app.list[2]` | Che cosa puoi scegliere sugli annunci: un acquisto li elimina; il consenso si cambia in Ajustes → «Opciones de privacidad». | ok |
| `app.link` | Leggi l'informativa completa dell'app | ok |
| `app.alt` | Quattro chat esportate nell'app File | 3 |
| `site.h2`, `lead` | Il sito di Whatool. Non usa cookie né strumenti di analisi; per questo non c'è l'avviso sui cookie. | ok |
| `site.p`, `art` | GitHub lo ospita e, per sicurezza, registra e conserva gli indirizzi IP. I pulsanti portano il nome della pagina e la posizione, così Apple mostra quanti download porta ognuno. Il link non porta nessun dato su di te. La prima schermata del sito | ok |

### Note legali (`legal`)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| `seo`, `h1`, `lead`, `art`, `h2` | Note legali; marchi, licenza e crediti del sito; Note legali dell'app di chat Whatool; la lista delle chat | ok |
| `trademarks` (4 testi) | Marchi di WhatsApp, LINE e Apple. App indipendente: non affiliata, né con il loro sostegno o patrocinio. Marchi di Apple Inc., registrati negli Stati Uniti e in altri Paesi. Titolare di un marchio e vedi un problema? Scrivi e lo esamineremo. | ok |
| `license` | Il codice è pubblicato con licenza MIT. Testi, immagini e marchio no: tutti i diritti riservati. Il codice sorgente è su GitHub. | ok |
| `maker`, `fonts` | Whatool e il sito sono opera di Luca Rubin, sviluppatore indipendente. Caratteri: Manrope e JetBrains Mono, licenza SIL Open Font License | ok |

### Indice della guida (`guide`) e parti fisse degli articoli (`article`)

| Chiave | Che cosa dice | Esito |
|---|---|---|
| `guide.seo.title`, `ogTitle`, `h1` | Guida alle chat esportate di WhatsApp su iPhone | ok |
| `guide.seo.desc` | Come esportare una chat di WhatsApp o LINE, aprirla in Whatool e cercare… | 11 |
| `guide.lead`, `start`, `art` | Come tirar fuori una chat da WhatsApp, aprirla e trovare il messaggio che ti serve; Cominciare dall'export; la pagina di aiuto e il foglio di condivisione | ok |
| `guide.out`, `read`, `help` | Esporta le tue chat di WhatsApp e LINE; Leggi le tue chat e cercaci dentro; Aiuto e soluzione dei problemi (identici al `group` degli articoli) | ok |
| `cards.export`, `line`, `open` | Come esportare una chat su iPhone, scegli dove va il file; Come esportare una chat di LINE, in un file che Whatool apre; Come aprire una chat esportata, dal foglio di condivisione o da File | ok |
| `cards.search`, `old`, `merge`, `purchases` | Come cercare in una chat, in una o in tutte; Come trovare messaggi vecchi, vai subito a un giorno; Come unire chat, in ordine; Come ripristinare gli acquisti su un dispositivo nuovo | ok |
| `cards.help` | Se una chat esportata non si apre | 13 |
| `video`, `importAlt` | Registrazione: una ricerca nella chat Familia; il file WhatsApp Chat - Familia.zip, 17 KB, e il pulsante con la freccia | ok |
| `article.onPage`, `related`, `proof` | In questa pagina; Guide correlate; Gratis · la chat resta sul tuo dispositivo | ok |
| `article.who` | Chi può attivare o disattivare «Chat limitado»: in un gruppo un amministratore; in due, chiunque dei due. Chiedi a un amministratore di disattivarlo e riesporta. Tocca il nome, «Chat limitado», e disattivalo | ok |
| `article.file.label` | L'export di Familia come testo: una riga per messaggio con data, ora, mittente… | 17 |
| `article.file.name`, `kind` | WhatsApp Chat - Familia.zip; File ZIP | ok |
| `article.file.lines` | Mamá: Chi viene in spiaggia domenica? Io faccio i panini. Papá: Ci sto, porto le sedie. Mamá: Porta l'ombrellone grande. Leo: Io porto il pallone. Anna: Partiamo alle 10, non ci sta più niente | 29 (l'auto non è nominata: «coche», «carro» e «auto» cambiano da Paese a Paese) |

### Articoli della guida

| File e parte | Che cosa dice | Esito |
|---|---|---|
| `export`, testata | Come esportare una chat di WhatsApp su iPhone; apri, tocca il nome, scorri, «Exportar chat», scegli se includere i media e dove va il file; installa prima Whatool; Vedi i cinque passi | 5 (description) |
| `export`, passi | Apri la chat; tocca il nome; scorri; le tre scelte sui media, con le etichette esatte; il foglio di condivisione: Mensajes, Guardar en Archivos, Notas, Mail o Whatool | 5 (passo 4) |
| `export`, scheda | Aperto in File l'export è un lungo testo; Whatool lo ritrasforma in chat leggibile e ci cerca; installala e tocca «Importar en Whatool» al passo 5 | ok |
| `export`, contenuto, backup, opzione mancante | Un `.zip` con il nome della chat, testo, mittente e ora; i messaggi a visualizzazione unica non si esportano; è una copia. Il backup ripristina in WhatsApp, l'export no. «Chat limitado», prima «Privacidad avanzada del chat», e chi lo cambia | ok |
| `open`, testata | Come aprire una chat esportata su iPhone; installa, condividi il .zip, «Importar en Whatool»; bolle, mittenti, date; niente da decomprimere; Vedi i sei passi | ok |
| `open`, passi 1, 2, 4, 5 | Installa; trova il file che comincia con «WhatsApp Chat»; tocca «Importar en Whatool» o aggiungi l'azione; il pulsante con la freccia | ok |
| `open`, passi 3 e 6 | Tieni premuto il file, «Compartir»; quando è pronta toccala, di' chi sei, i tuoi messaggi vanno a destra | 7, 6 |
| `open`, scheda, da WhatsApp, quali file, «¿De qué app?» | Whatool ridà bolle, nomi e date; puoi saltare File; si aprono `.zip`, vecchi `.txt` e testi di LINE, non il backup iCloud; riconosce dal nome del file, altrimenti «Elegir» | 5 (quali file) |
| `search`, testata | Come cercare in una chat per parola, mittente o data; restringi per mittente, anno o fra due date | 15 (title) |
| `search`, passi, mittente | Esporta e apri; tocca il campo, scrivi, Buscar; arancione, dal più recente, frecce, «Solo los resultados»; Filtros, «Personas», «OK», «Todas las personas» | ok |
| `search`, data, combinare, scheda | Un anno o due date, il punto segna i giorni con messaggi; «playa» + Mamá + 2024; anche senza connessione, con la chat d'esempio | 24 (data) |
| `search`, WhatsApp, tutte le chat, consigli | WhatsApp cerca una parola e porta a una data; il campo sopra la lista cerca in tutte, 6 messaggi per chat; più parole, frase esatta, parte di parola («cumple» → «cumpleaños»), accenti e maiuscole | 16 (WhatsApp) |
| `old`, testata e passi | Come trovare messaggi vecchi; niente anni da scorrere, tocca l'anno; Filtros, «Periodo», «OK», si apre sull'ultimo messaggio dell'anno | 28 (ultima frase) |
| `old`, resto | Primi messaggi dal calendario; una parola basta, anche poche lettere; un export è una copia e non cambia se svuoti la chat; i messaggi eliminati ci sono solo se esportati prima | ok |
| `merge`, testata e passi | Come unire chat; «Combinar con otras conversaciones»; apri ogni chat una volta e di' chi sei; «…», l'altra chat, «OK», poi «Aceptar»; «MODO MERGE»; tornando alla lista sono separate | ok |
| `merge`, a che cosa serve | Chi ha cambiato numero; un viaggio; un evento di famiglia | 18, 26, 27 |
| `merge`, scheda e ricerca | Leggi due chat come una; ogni messaggio conserva mittente e ora; cerca come in ogni altra chat | ok |
| `purchases`, testata e annunci | Come eliminare la pubblicità e ripristinare gli acquisti; «Eliminar publicidad»; controlla il prezzo nella tua valuta; si paga una volta sola | ok |
| `purchases`, che cosa puoi comprare | Uso gratis, niente abbonamento; togliere gli annunci; tutte le chat che vuoi, la gratuita ne tiene 3; unire più di due chat, fino a 5 o quante vuoi; tutto insieme | ok |
| `purchases`, limite | Importando: hai raggiunto le 3 chat, quella d'esempio conta; togli il limite o elimina una chat, e quella in attesa si importa da sola | 1 (unione) |
| `purchases`, ripristino, niente da ripristinare, manca ancora | Di solito tornano da soli; account giusto, «Características adicionales», «Restaurar»; stesso messaggio se gli acquisti sono già attivi; scrivici | ok |
| `help`, testata | Se una chat esportata non si apre: controlla che il file sia il .zip e che «Importar en Whatool» sia attivo | ok |
| `help`, testo semplice, voce mancante, «Exportar chat» | Così esporta WhatsApp; controlla che Whatool sia installata e aggiungi l'azione; «Chat limitado» | 8 (testo semplice) |
| `help`, «¿De qué app?», «No importado», «Importado en parte», «Límite alcanzado» | Scegli l'app; usa il file com'era; i messaggi letti restano, il nuovo file arriva come chat nuova; non c'è ancora posto | ok |
| `help`, foto, tempi, ancora bloccato | Le foto restano nel file; una chat alla volta, meglio «Sin archivos multimedia»; «Informe de error» o email, senza la chat | 5 (foto e tempi) |
| `line`, testata e passi | Come esportare una chat di LINE: menu, impostazioni, opzione per esportare la cronologia, descritte senza virgolette; il nome può cambiare con la lingua di LINE (aggiunta voluta) | 14, 21 |
| `line`, scheda, contenuto, backup | «Importar en Whatool», «¿De qué app?», «Elegir» e LINE; solo i messaggi presenti nella chat; LINE non ripristina da questo file, per cambiare telefono c'è il suo backup | 4 |

### Indirizzi (`SLUGS.es`)

`guia`, `preguntas-frecuentes`, `soporte`, `privacidad`, `aviso-legal` e gli otto degli articoli: corretti, naturali, con le parole che si cercano. Ok. I link a un titolo (`#…`) portano tutti a titoli che esistono.

## Dubbi per chi decide

1. **«Fútbol del jueves» (2 e 3)**: il nome viene dalle chat vetrina dell'app. Testo e cattura devono dire lo stesso, quindi va cambiato anche nel glossario e nella chat fotografata; oppure si usano le catture messicane, che dicono «Fut del jueves».
2. **«Videos» o «vídeos» (5)**: l'app in spagnolo scrive «Vídeo». Propongo «videos» perché i lettori sono soprattutto in America Latina.
3. **«Hoja de compartir»**: è il nome di iOS in America Latina; in Spagna iOS dice «panel de compartir». Lo lascio: lo usa anche la scheda dello store, e il glossario lo conferma.

## Decisioni (19-12-2026)

Applicate tutte le osservazioni. Dai dubbi: gli esempi seguono la chat vetrina messicana («Fut del jueves», Valeria, Diego); «videos» senza accento; «hoja de compartir» resta, come iOS in America Latina.

Testi accorciati dopo la revisione di design e ricontrollati da un revisore linguistico indipendente:

| Dove | Testo | Retrotraduzione |
|---|---|---|
| Pulsante in alto | Descargar gratis | Scarica gratis |
| Supporto, scheda | Cómo exportar un chat de WhatsApp | Come esportare una chat WhatsApp |
| FAQ, link sugli acquisti | Cómo restaurar tus compras | Come ripristinare i tuoi acquisti (porta alla sezione giusta dell'articolo) |
| Privacy, link | Política de privacidad completa de la app | Informativa privacy completa dell'app |

Con le catture in spagnolo (whatool-swift#550), l'esempio del file esportato dice «Yo hago tortas», come il messaggio che si vede nella cattura. Controllato dal revisore.
