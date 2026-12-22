# Revisione della traduzione araba (#3)

La traduzione è buona. È fedele, scritta in arabo standard moderno senza regionalismi, e usa sempre la seconda persona singolare. Ogni etichetta fra « » esiste lettera per lettera nell'app, in iOS o nella guida araba di WhatsApp (controllo automatico di tutti i testi fra « », più la lettura di ogni contesto). Non ci sono caratteri di controllo della direzione né cifre arabo-indiche, e le frecce dei percorsi puntano a sinistra («الإعدادات ← …»). Nessun errore; 7 punti da migliorare e 5 di gusto.
I punti che contano di più sono due frasi dove il soggetto scivola: la chiusura fa leggere che Luca Rubin «è disponibile sull'App Store», e la FAQ fa leggere che è «il download» a conservare 3 chat. Inoltre la nota legale sui caratteri non nomina Readex Pro, il carattere arabo che solo queste pagine caricano.

## Le scelte del traduttore, verificate

- **Messaggi a sinistra** («على اليسار»): è giusto. L'app araba dice «ستظهر رسائلك على اليسار» (`CONVERSATION_MYNAME_VIEW_CONTROLLER.GATE.EXPLANATION`), e il codice lo conferma: `UIBubbleTableViewCell.m` capovolge l'intera riga in un'interfaccia da destra a sinistra, quindi le bolle dell'utente vanno a sinistra.
- **«واتساب» nel testo, «WhatsApp» nei nomi dei file e nei marchi**: è giusto. È la grafia della guida araba di WhatsApp e della scheda dello store, ed è anche quella che si cerca.
- **«محادثة» nei titoli, «دردشة» nel testo**: va bene per la ricerca, perché «محادثات واتساب» si cerca molto più di «دردشات واتساب». Per un arabo le due parole sono sinonimi, e l'app usa entrambe («المحادثات», «جرّب دردشة المثال»). Due punti non seguono la regola: vedi l'osservazione 6.
- **«تصدير» per l'azione, «نقل الدردشة» per l'etichetta**: è giusto. «نقل الدردشة» è la voce della guida di WhatsApp, dell'app (`HELP_PAGE_VIEW…STEP_2`) e della scheda.
- **«المس … مطولًا»**: è corretto e chiaro, ma non viene dal glossario. Vedi l'osservazione 9.
- **«ملصق الخصوصية في App Store»**: confermato. Apple, nella sua pagina araba, li chiama «ملصقات الخصوصية» (apple.com/sa-ar/privacy/labels).
- **«موافق» al passo 5 di MERGE**: è giusto, perché è il pulsante dell'avviso (`…ALERT.SLOW_MERGE.ACTIONS.OK` = «موافق»). Il «Done» del passo 4 è «تم» (`CONVERSATIONS_SELECTED_TABLE_VIEW_CONTROLLER.DONE`), come nel testo.
- **Consigli di ricerca**: sono veri. La ricerca usa `CONTAINS[cd]` (`WTSearchTerms.m`), e l'ho provata con `NSPredicate` su macOS: «مرحبا» trova «مَرْحَبًا» e «مرحبًا», «سفر» trova «سفرنا», «cafe» trova «Café». Non si eguagliano invece le varianti di hamza e tā' marbūṭa («احمد»/«أحمد», «مدرسه»/«مدرسة»), ma il testo non lo promette. Le virgolette « » funzionano per la frase esatta (`kWTQuotes`).
- **Ancore in caratteri arabi**: corrispondono agli id che github-slugger genera dai titoli (verificato per tutte e quattro). Vedi i dubbi.
- **Menu «الأسئلة الشائعة» e pulsante «نزّل Whatool مجانًا»**: sono naturali. «الأسئلة الشائعة» è molto più lungo di «FAQ»: va guardato nelle foto della testata.

## Osservazioni

File: `ar.ts` è `src/i18n/ar.ts`; gli articoli stanno in `src/content/guida/ar/`.

| N. | File e chiave | Testo attuale | Retrotraduzione | Problema | Gravità | Correzione proposta |
|---|---|---|---|---|---|---|
| 1 | `ar.ts`, `close.line` (const in cima); `home.close.line`; `purchases.mdx`, close.line | …طوّره Luca Rubin، وهو مطوّر مستقل، ومتوفر على App Store منذ 2014. | L'ha sviluppato Luca Rubin, che è uno sviluppatore indipendente, e disponibile sull'App Store dal 2014 | «ومتوفر» continua la frase aperta da «وهو» (Luca), quindi si legge che è Luca a essere disponibile sull'App Store dal 2014 | da migliorare | `close.line` e `purchases.mdx`: مجاني لأجهزة iPhone وiPad، بـ 10 لغات. متوفر على App Store منذ 2014، من تطوير Luca Rubin، وهو مطوّر مستقل. — `home.close.line`: مجاني على App Store لأجهزة iPhone وiPad. جرّب دردشة المثال أولًا، ثم استورد دردشاتك. متوفر على App Store منذ 2014، من تطوير Luca Rubin، وهو مطوّر مستقل. |
| 2 | `ar.ts`, `faq.purchases.list[0].a` | نعم. تنزيل Whatool مجاني، ويحتفظ بما يصل إلى 3 دردشات مجانًا. | Sì. Il download di Whatool è gratuito, e (il download) conserva fino a 3 chat gratis | Il soggetto di «يحتفظ» è grammaticalmente «تنزيل» (il download), non l'app | da migliorare | نعم. Whatool مجاني التنزيل، ويحتفظ بما يصل إلى 3 دردشات مجانًا. (il resto invariato) |
| 3 | `search.mdx`, lead | ثم ضيّق النتائج حسب المرسل أو السنة أو بين تاريخين، أو بها كلها معًا إن شئت. | Poi restringi i risultati per mittente, anno o fra due date, o con tutti insieme se vuoi | «أو بها كلها» non si aggancia a «حسب»: la frase zoppica | da migliorare | ثم ضيّق النتائج حسب المرسل أو السنة أو بين تاريخين، أو اجمع بينها كلها إن شئت. |
| 4 | `ar.ts`, `legal.fonts.p` | الخطوط: Manrope وJetBrains Mono، بموجب ترخيص SIL Open Font License. | Caratteri: Manrope e JetBrains Mono, con licenza SIL OFL | Le pagine arabe caricano anche Readex Pro (`public/css/rtl.css`, `public/fonts/readex-pro-arabic.woff2`, licenza OFL): proprio su questa pagina il credito è incompleto | da migliorare | الخطوط: Manrope وReadex Pro وJetBrains Mono، بموجب ترخيص SIL Open Font License. |
| 5 | `ar.ts`, `faq.purchases.list[0].link` | ['كيفية استعادة مشترياتك', 'guide:purchases'] | Come ripristinare i tuoi acquisti | Il link promette il ripristino ma apre l'articolo in cima, sulla pubblicità. In italiano, spagnolo, tedesco e francese porta alla sezione, e l'ancora araba esiste (la usa già `jump`) | da migliorare | ['كيفية استعادة مشترياتك', 'guide:purchases#استعادة-مشترياتك'] |
| 6 | `line.mdx`, related | فتح دردشة مُصدَّرة / البحث في دردشة بالكلمة أو المرسل أو التاريخ | Aprire una chat esportata / Cercare in una chat per parola… | Sono nomi di articoli: altrove il traduttore usa «محادثة» («فتح محادثة واتساب مُصدَّرة»), qui «دردشة» | da migliorare | فتح محادثة مُصدَّرة / البحث في محادثة بالكلمة أو المرسل أو التاريخ |
| 7 | `ar.ts`, `faq.import.list[3].a`; `export.mdx`, «عندما لا يظهر «نقل الدردشة»»; `help.mdx`, «نقل الدردشة» لا يظهر في واتساب | على الأرجح أن «الدردشة المقيّدة» مفعّلة… | Probabilmente che «Chat con restrizioni» è attiva… | «على الأرجح» è un avverbio e non regge «أنّ»: in arabo curato si dice «الأرجح أنّ» («la cosa più probabile è che») | da migliorare | In tutti e tre i punti, sostituire «على الأرجح أن» con «الأرجح أن» (il resto della frase invariato) |
| 8 | `export.mdx`, install; `line.mdx`, install | تريد قراءة الدردشة والبحث فيها على iPhone؟ | Vuoi leggere la chat e cercarci su iPhone? | Senza «هل» la domanda è parlata; nello scritto si apre con «هل» | gusto | هل تريد قراءة الدردشة والبحث فيها على iPhone؟ … / هل تريد قراءتها والبحث فيها على iPhone؟ … |
| 9 | `open.mdx`, passo 3; `help.mdx`, «يُفتح الملف كنص عادي» | المس الملف مطولًا / المس ملف `.zip` مطولًا | Tocca a lungo il file | È chiaro, ma non viene dal glossario. Ricordo che la guida araba dell'iPhone di Apple dice «المس … مع الاستمرار», però non ho potuto verificarlo (support.apple.com non era raggiungibile) | gusto | Se si conferma: المس الملف مع الاستمرار / المس ملف `.zip` مع الاستمرار |
| 10 | `ar.ts`, `legal.maker.p` | يصنع Luca Rubin، وهو مطوّر مستقل، تطبيق Whatool وهذا الموقع. | Fa Luca Rubin, sviluppatore indipendente, l'app Whatool e questo sito | Un inciso lungo fra verbo e oggetto: si legge a fatica | gusto | Whatool وهذا الموقع من صنع Luca Rubin، وهو مطوّر مستقل. للتواصل: [whatool@lucarubin.com]. |
| 11 | `ar.ts`, `support.report.lead` | أسرع طريقة من داخل التطبيق: … | La via più rapida dall'interno dell'app | Senza «هي» la frase nominale resta sospesa | gusto | أسرع طريقة هي من داخل التطبيق: … (il resto invariato) |
| 12 | `open.mdx`, passo 6 | عندما تظهر «جاهزة» تحت الدردشة | Quando appare «Pronta» sotto la chat | Nell'app lo stato sta sotto il nome della riga (`WTIncomingCell.m`): «sotto il nome» è più preciso | gusto | عندما تظهر «جاهزة» تحت اسم الدردشة |

## Esiti degli altri testi

Tutti «ok». Retrotraduzione breve.

### Comuni, menu, piede (`ar.ts`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| common.download | Scarica dall'App Store (glossario) | ok |
| common.get / getApp | Scarica Whatool gratis / Scarica Whatool | ok |
| common.proof | Gratis sull'App Store · iPhone e iPad · le chat restano sul tuo dispositivo | ok |
| common.scan, qrAlt | Inquadra il codice con la fotocamera; codice QR di Whatool sull'App Store | ok |
| common.skip, quick, breadcrumb | Vai al contenuto; azioni rapide; percorso di navigazione | ok |
| common.store | Nome «Whatool: بحث في المحادثات», uguale allo store; gratis; iPhone e iPad · 10 lingue | ok |
| nav.label, menu, guide, faq, support | Navigazione principale, menu, guida, domande frequenti, assistenza | ok |
| nav.cards | Esportare una conversazione su iPhone / tocca il nome, poi «نقل الدردشة»; aprire una conversazione esportata / dal menu di condivisione o da File; cercare in una conversazione / per parola, mittente o data | ok |
| footer.langs, speaks, choose | Le dieci lingue di Whatool; le lingue dell'app; lingua del sito | ok |
| footer.lede | Leggi e cerca le chat esportate di WhatsApp e LINE su iPhone e iPad | ok |
| footer.links | L'esportazione su iPhone; aprire un file esportato; cercare in una chat; unire con MERGE | ok (gusto: «البحث في دردشة» qui, «البحث في محادثة» nella scheda del menu) |
| footer.help…legal | Aiuto, FAQ, assistenza, novità, informazioni legali, privacy, note legali | ok |
| footer.trademarks | WhatsApp e LINE sono marchi dei loro proprietari; Whatool non è affiliato a nessuno dei due | ok |

### Home

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo.title (57) | Visualizzatore di conversazioni WhatsApp esportate su iPhone e iPad | ok |
| seo.desc (147), ogDesc | Apri le conversazioni esportate e cercale per parola, mittente o data. Gratis, senza account, offline, le chat restano sul dispositivo | ok |
| os | iOS 16.0 o successivo | ok |
| h1 | Cerca nelle conversazioni WhatsApp esportate su iPhone | ok |
| lead | Apri il file che WhatsApp crea quando esporti una chat e cerca in anni di messaggi… Senza account, senza caricare file, offline | ok |
| how | Come esportare una chat | ok |
| art | Tre iPhone: ricerca di «البحر» in tutte le chat, la lista con Famiglia appena importata, la chat Famiglia aperta | ok |
| steps.h2, label | Da WhatsApp a Whatool in tre passi; i tre passi con la parte di schermo | ok |
| steps 1 (alt, h3, p) | Menu di condivisione per «WhatsApp Chat - العائلة.zip»; esporta la chat; tocca il nome, poi «نقل الدردشة»; scegli «بلا وسائط» | ok |
| steps 2 | Famiglia in «عمليات الاستيراد»; inviala a Whatool; tocca «استيراد إلى Whatool», Whatool la importa da solo | ok |
| steps 3 | Ricerca di «البحر», quattro messaggi in arancione; scrivi una parola, scegli un mittente o un intervallo; Whatool evidenzia ogni risultato | ok |
| privacy (h2, p, link, art) | Le chat restano sull'iPhone; nessun server, nessun account, si aprono senza connessione, in aereo o all'estero; leggi i dettagli | ok |
| search (h2, p, more, art) | Cerca per parola, mittente e data; ogni messaggio di Mamma del 2024 con [البحر]; vai a un giorno; una chat o tutte; filtri con Mamma e gli anni | ok |
| keep (h2, p, alt) | Una copia che dura più del telefono; esportale prima di cambiare telefono, tienile in File o iCloud Drive; Famiglia, Lisbona 2026, Mamma, Calcio del giovedì | ok |
| merge (h2, p, art, video) | MERGE riunisce più chat in una linea del tempo; un viaggio in tre chat letto come una conversazione; mittente e ora dell'export restano | ok |
| faq.h2, all | Domande su Whatool; tutte le domande | ok |
| faq.list 1–4 | Privata? sì, nessun server; provarla prima? sì, chat d'esempio; aprire export di anni fa? sì, .zip di oggi e .txt vecchi; fatta da WhatsApp? no, indipendente, dal 2014 | ok |

### FAQ

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo.title (54), desc (132) | FAQ sulle conversazioni WhatsApp esportate; risposte brevi su dove stanno le chat, importare, cercare, ripristinare | ok |
| h1, lead, art | Domande sulle conversazioni esportate su iPhone; risposte brevi con link alla guida | ok |
| app.h2, list 1–6 | Che cosa fa; cercare in tutte; MERGE; fatta da WhatsApp?; dispositivi (iOS 16); le dieci lingue | ok |
| privacy.h2, alt | Privacy; chat aperta e cercata per «البحر» | ok |
| privacy.list 1–2 | Le chat lasciano il telefono? no; serve un account? no, si apre senza connessione | ok |
| privacy.list 3 | Pubblicità con Google AdMob, che non accede alle chat; si toglie con un acquisto; consenso in الإعدادات ← «خيارات الخصوصية» | ok |
| import.h2 | Importare una chat da WhatsApp | ok |
| import.list 1 | Installa prima; nome, «نقل الدردشة», «بلا وسائط» se chiesto; «استيراد إلى Whatool», o «تعديل الإجراءات…» | ok |
| import.list 2–3 | Un file già in File si apre allo stesso modo; l'export è una copia separata, resta se cancelli la chat | ok |
| import.list 4 | Perché manca «نقل الدردشة»: chat con restrizioni o privacy avanzata; l'amministratore dal telefono principale, o uno dei due | ok (oss. 7) |
| import.list 5–6 | Foto e messaggi vocali? no, per questo «بلا وسائط»; backup iCloud? no, una chat esportata alla volta | ok |
| purchases.h2, alt | Versione gratuita e acquisti; Famiglia appena importata in cima | ok |
| purchases.list 1 | Gratis, fino a 3 chat; gli acquisti tolgono pubblicità, fanno spazio, tolgono il limite di MERGE | oss. 2 e 5 |
| purchases.list 2–3 | Provare: «جرّب دردشة المثال», si cancella quando vuoi; ripristinare: Impostazioni, «ميزات إضافية», «استعادة», stesso account Apple | ok |

### Assistenza

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo (52/103), ogTitle | Assistenza: aiuto con le conversazioni esportate; guide, segnalare un problema, ripristinare | ok |
| h1, lead, toReport, toRestore, art | Assistenza Whatool; la risposta è quasi sempre in guida o FAQ, altrimenti scrivici | ok |
| try (h2, export, help, faq) | Comincia da guida e FAQ; nome, poi «نقل الدردشة»; quando una chat non si apre; privacy, importazione, versione gratuita, acquisti | ok |
| report.write, list, art | Scrivici a…; versione in الإعدادات ← «الإصدار», modello e iOS, cosa hai fatto e cosa è successo; le ultime righe delle Impostazioni | ok |
| report.lead | Impostazioni, poi «الإبلاغ عن مشكلة»; la mail contiene già iOS e versione | ok (oss. 11) |
| restore (h2, p, art) | Ripristina gli acquisti: Impostazioni, «ميزات إضافية», «استعادة»; stesso account Apple | ok |

### Privacy

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo (42/123) | Le tue chat restano sul dispositivo; che cosa raccoglie l'app, le tue scelte | ok |
| close, h1, lead, policy, art | Leggi e cerca le chat esportate; mai inviate a un server; nessun account; informativa completa | ok |
| app.list 1 | Importa, legge e cerca sul dispositivo, offline; i messaggi non arrivano a nessuno, nemmeno allo sviluppatore | ok |
| app.list 2 | AdMob e Firebase; l'etichetta della privacy dell'App Store elenca identificativi, posizione approssimativa, dati pubblicitari; le chat no | ok |
| app.list 3, link, alt | Un acquisto toglie la pubblicità; consenso in «خيارات الخصوصية»; informativa completa dell'app | ok |
| site (h2, lead, p, art) | Nessun cookie, nessuna statistica, nessun banner; GitHub registra gli IP; i pulsanti portano nome e posizione della pagina; il link non porta nulla su di te | ok |

### Note legali

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo, h1, lead, art, h2 | Note legali; marchi, licenza e riconoscimenti | ok |
| trademarks (h3, p, apple, own) | Marchi dei proprietari, app indipendente non affiliata né sponsorizzata; formula di Apple; se possiedi un marchio scrivici | ok |
| license | Codice con licenza MIT; testi, immagini e marchio riservati; il sorgente è su GitHub | ok |
| maker, fonts | Chi fa Whatool; caratteri | oss. 10 e 4 |

### Guida (pagina e parti fisse)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo (51/145), ogTitle, h1, lead, start, art | Guida alle conversazioni esportate; esportare, aprire, cercare, con le etichette di WhatsApp | ok |
| out, read, help | Esportare le chat di WhatsApp e LINE; leggere e cercare; aiuto e soluzione dei problemi | ok |
| cards (8) | Uguali ai titoli degli articoli, con la frase breve di ciascuno | ok |
| video, importAlt | Registrazione della ricerca; il file da 17 KB e il pulsante con la freccia | ok |
| article.onPage, related, proof | In questa pagina; guide correlate; gratis, la chat resta sul dispositivo | ok |
| article.who (label, group) | Chi può attivarla o disattivarla; nel gruppo chiedi a un amministratore | ok |
| article.who.two | Tocca il nome, poi «الدردشة المقيّدة», e disattivala | ok (vedi i dubbi) |
| article.file | Export aperto come testo; «أرشيف ZIP»; Mamma, Papà, عمر, سارة, la spiaggia («البحر»), ombrellone, partenza alle 10 | ok |

### Articoli

| Articolo, parte | Retrotraduzione | Esito |
|---|---|---|
| export: title (46), description (136), h1, lead, jump, label, related, close | Come esportare una conversazione WhatsApp; nome, poi «نقل الدردشة»; con o senza media; cosa c'è nello .zip | ok |
| export: install | Vuoi leggerla su iPhone? installa prima Whatool | ok (oss. 8) |
| export: passi 1–5 | Apri la chat; tocca il nome; «نقل الدردشة»; «مع كل الوسائط», «مع الوسائط المحددة…», «بلا وسائط»; menu di condivisione: Messaggi, Salva in File, Note, Mail | ok |
| export: figura, scheda | Passo 5; in File è un lungo file di testo, Whatool lo ritrasforma in chat; «تعديل الإجراءات…» | ok |
| export: contenuto, export o backup | .zip «WhatsApp Chat - العائلة.zip», testo con mittente e ora; «visualizza una volta» escluso; copia; il backup ripristina, l'export no | ok |
| export: quando manca | Chat con restrizioni, prima «privacy avanzata»; nel gruppo l'amministratore, fra due persone uno dei due | ok (oss. 7) |
| open: title (53), description (135), h1, lead, jump, label, related, close | Come aprire una conversazione esportata; niente da decomprimere | ok |
| open: passi 1–6 | Installa; trova «WhatsApp Chat…»; tocca a lungo, «مشاركة»; «استيراد إلى Whatool»; freccia; «جاهزة», scegli il tuo nome, messaggi a sinistra | ok (oss. 9 e 12) |
| open: scheda, da WhatsApp, file che si aprono, «من أي تطبيق؟» | Bolle, nomi e date; senza passare da File; .zip di oggi, .txt vecchi, file di LINE; backup iCloud è altro; «اختيار» | ok |
| search: title (61), description (135), h1, install, jump, label, related, close | Cercare per parola, mittente o data; i messaggi di una persona in un anno o fra due giorni | ok |
| search: lead | Restringi per mittente, anno o date | oss. 3 |
| search: passi, mittente, data | Campo sotto il nome, «بحث»; arancione, frecce, «النتائج فقط»; Filtri: «الأشخاص», «تم», «كل الأشخاص»; «الفترة», «من», «إلى», il punto sui giorni | ok |
| search: combinare, scheda, WhatsApp, tutte le chat | «البحر» + Mamma + 2024; «جرّب دردشة المثال»; WhatsApp cerca una parola e va a una data (come l'originale); ricerca in tutte, raggruppata | ok |
| search: consigli | Più parole: tutte; frase fra virgolette; «سفر» trova «السفر» e «سفرنا»; diacritici e maiuscole: «مرحبا» → «مَرْحَبًا», «cafe» → «Café» | ok (verificato) |
| old: tutto | Trovare vecchi messaggi senza scorrere; anno in «الفترة», «تم», si apre all'ultimo messaggio; primi messaggi con «من» e «إلى»; una parola basta; tieni una copia prima che sparisca («مسح الدردشة» non la tocca); i messaggi cancellati | ok |
| merge: tutto | Unire chat; «دمج مع محادثات أخرى» dal menu «…»; «تم», poi «موافق»; «وضع MERGE»; numero cambiato, viaggio, evento di famiglia; cerca nella chat unita | ok |
| line: title, description, h1, lead, passi, scheda, contenuto, backup | Esportare una chat di LINE; le voci di LINE descritte senza virgolette, il nome può cambiare con la lingua (come nelle altre lingue); «من أي تطبيق؟» → «اختيار» → LINE | ok |
| line: install | Vuoi leggerla su iPhone? | ok (oss. 8) |
| line: related | Articoli correlati | oss. 6 |
| purchases: title (50), description, h1, lead, jump, label | Togliere la pubblicità e ripristinare; «إزالة الإعلانات»; stesso account Apple | ok |
| purchases: corpo | Prezzo nella tua valuta, paghi una volta; «ميزات إضافية»: pubblicità, chat illimitate, MERGE fino a 5 o senza limite, tutto; «تم بلوغ الحد الأقصى» importando e unendo; «استعادة»; «لا توجد مشتريات لاستعادتها»; scrivici | ok |
| purchases: close | Chiusura | oss. 1 |
| help: title (62), description (130), h1, lead, jump, index, label, related, close | La chat esportata non si apre? che cosa controllare | ok |
| help: sezioni | Si apre come testo; «استيراد إلى Whatool» non c'è; manca «نقل الدردشة»; «من أي تطبيق؟»; «غير مستوردة»; «مستوردة جزئيًا»; «تم بلوغ الحد الأقصى»; foto e video; importazione lenta; scrivici senza la chat | ok (oss. 7 e 9) |

## Dubbi

- **«الدردشة المقيّدة» come voce da toccare** (`article.who.two`). La guida araba di WhatsApp usa sia «الدردشة المقيّدة» sia, dove descrive l'impostazione come appare, «سيظهر الإعداد على أنه **دردشة مقيّدة**». La voce nella schermata del contatto è quindi probabilmente «دردشة مقيّدة», senza articolo. L'inglese qui non usa virgolette. Senza un iPhone con WhatsApp in arabo non posso deciderlo. Le alternative: togliere le virgolette in quel punto («ثم على الدردشة المقيّدة»), oppure scrivere «دردشة مقيّدة».
- **Ancore in caratteri arabi**: funzionano. Ma gli slug sono in lettere latine proprio perché un indirizzo arabo copiato diventa una fila di `%D8%…`, e un link con l'ancora (`…/troubleshooting/#عندما-…`) ha lo stesso problema. Per evitarlo servirebbero id espliciti sui titoli: è una decisione da prendere, non un errore di traduzione.
- **Spazio**: non ho visto pagine arabe costruite (`dist/ar` non c'è). Da guardare nelle foto: «الأسئلة الشائعة» nella testata al posto di «FAQ», e i titoli lunghi delle card con «المُصدَّرة».

## Decisioni (20-12-2026)

Applicate le 7 osservazioni da migliorare e quattro di gusto (8, 10, 11, 12). Non applicata la 9: «المس … مع الاستمرار» non è confermata da una fonte (la guida di Apple non si apre da qui), e «مطولًا» è chiara. Il credito dei caratteri nomina Readex Pro finché Luca non sceglie il carattere arabo.

Dubbio su «الدردشة المقيّدة» nel passo da toccare: tolte le virgolette, come in inglese, perché la voce esatta sullo schermo non ha una fonte. Le ancore in caratteri arabi restano: funzionano, e un'ancora si copia di rado.


## Catture in arabo (22-12-2026, whatool-swift#553)

Le catture vengono dall'app e da iOS in arabo con la regione Arabia Saudita: calendario dell'Egira e cifre arabo-indiche in tutto ciò che l'app e iOS formattano. Sotto «إلى» spunta un messaggio della chat: il ritaglio del foglio Filtri si ferma a «من».

Un revisore indipendente ha confrontato i testi con le catture. Applicato: i due testi alternativi del foglio Filtri citano solo «من» per la data di inizio; nei quattro testi alternativi della lista e della ricerca il titolo è «دردشاتك», come nell'app; il file d'esempio pesa 18 KB come nelle catture (il nome arabo lo allunga); «أرشيف Zip» come in iOS. Respinto: il tasto della tastiera con la lente al posto di «بحث», che segue il testo inglese approvato.

Decisioni di Luca (22-12-2026), sulle proposte:
1. **Calendario.** L'articolo sulla ricerca e la home dicono «اضغط على 2024» e «في عام 2024», ma il foglio Filtri mostra «١٤٤٥ هـ»…«١٤٤٨ هـ». Proposte: il testo non nomina l'anno («اضغط على سنة»), così vale con l'Egira e con il calendario gregoriano; oppure gli anni dell'Egira; oppure catture con il calendario gregoriano.
2. **Cifre.** Il glossario dice «cifre 0-9 come nell'app», ma l'app e iOS usano le cifre arabo-indiche; le cifre latine compaiono solo nei testi scritti dalle persone («لشبونة 2026»). Proposte: il sito resta su 0-9 per scelta tipografica, e il glossario lo dice così; oppure cifre arabo-indiche dove si cita un numero che l'app mostra.

Luca ha scelto la prima proposta in entrambi i casi. L'articolo sulla ricerca dice «واضغط على سنة… في تلك السنة» e la home «في سنة بعينها», con le parole del revisore; le cifre restano 0-9 e il glossario ne dice la ragione.
