# Revisione della traduzione turca (#3)

La traduzione è buona: fedele, con un «siz» uniforme, i suffissi scritti secondo le regole della TDK (attaccati dopo le virgolette, con l’apostrofo dopo i nomi propri) e in armonia vocalica corretta; le etichette dell’app, di iOS e della guida di WhatsApp sono esatte e le istruzioni portano dove dicono.
Nessun errore. 12 punti da migliorare, quasi tutti parole che in turco hanno due sensi («ada», «yükleme», «sırasıyla», «açmak», «arar»), e 13 di gusto.

## Osservazioni

File: `tr.ts` è `src/i18n/tr.ts`, gli articoli sono in `src/content/guida/tr/`. «Testo attuale» e «Correzione proposta» sono pezzi da sostituire così come sono.

| N. | File e chiave | Testo attuale | Retrotraduzione | Problema | Gravità | Correzione proposta |
|---|---|---|---|---|---|---|
| 1 | `tr.ts`, home.seo.title | Whatool \| iPhone ve iPad için WhatsApp sohbet görüntüleyici | Visualizzatore di chat WhatsApp per iPhone e iPad | Si è perso «exported»: il titolo promette di vedere le chat di WhatsApp, cosa che l’app non fa (e che ricorda le app spia). iPhone e iPad restano nella descrizione. 63 caratteri | da migliorare | Whatool \| Dışa aktarılan WhatsApp sohbetleri için görüntüleyici |
| 2 | `tr.ts`, home.lead | Hesap yok, yükleme yok, çevrimdışı da çalışır. | Niente account, niente caricamento/installazione, funziona anche offline | «Yükleme» vuol dire anche «installazione», e il sito stesso usa «Whatool’u yükleyin» per «installa Whatool»: si può leggere «non serve installare nulla» | da migliorare | Hesap yok, sunucuya yükleme yok, çevrimdışı da çalışır. |
| 3 | `tr.ts`, nav.cards, export, line | Ada, ardından “Sohbeti Dışa Aktar”a dokunun | Al nome (o: Isola), poi tocca «Sohbeti Dışa Aktar» | «Ada» (al nome) è anche la parola «isola», e qui apre la riga, da sola, seguita da una virgola. Con il possessivo il senso è uno solo, e la riga cresce di 2 caratteri | da migliorare | Adına, ardından “Sohbeti Dışa Aktar”a dokunun |
| 4 | `tr.ts`, article.who.two | Ada, ardından “Kısıtlı sohbet”e dokunun ve ayarı kapatın | Al nome (o: Isola), poi tocca «Kısıtlı sohbet» e disattiva l’impostazione | Come sopra | da migliorare | Kişinin adına, ardından “Kısıtlı sohbet”e dokunun ve ayarı kapatın |
| 5 | `export.mdx`, passo 2 | Ekranın üstündeki ada dokunun. | Tocca il nome in cima allo schermo (o: l’isola in cima allo schermo) | Come sopra, e qui peggio: in cima allo schermo dell’iPhone c’è davvero la Dynamic Island. Il testo dell’app dice «ekranın üstündeki adına dokunun» | da migliorare | Ekranın üstündeki sohbet adına dokunun. |
| 6 | `tr.ts`, home.merge.p | sırasıyla tek bir sohbet gibi okunur | si legge come una sola chat, rispettivamente / in ordine | «Sırasıyla» si usa soprattutto per «rispettivamente» (nelle elencazioni). «Tarih sırasıyla» dice senza dubbi «in ordine di data» | da migliorare | tarih sırasıyla tek bir sohbet gibi okunur |
| 7 | `tr.ts`, faq.app, «MERGE ne işe yarar?» | Birkaç sohbeti sırasıyla tek bir zaman çizgisinde birleştirir. | Unisce rispettivamente/in ordine più chat su una sola linea del tempo | Come sopra | da migliorare | Birkaç sohbeti tarih sırasıyla tek bir zaman çizgisinde birleştirir. |
| 8 | `tr.ts`, guide.cards.merge | Birkaç sohbet, sırasıyla tek bir zaman çizgisinde. | Più chat, rispettivamente/in ordine, su una linea del tempo | Come sopra | da migliorare | Birkaç sohbet, tarih sırasıyla tek bir zaman çizgisinde. |
| 9 | `merge.mdx`, description | her mesajı sırasıyla okuyun | leggi ogni messaggio in ordine | Come sopra, per coerenza; diventa di 155 caratteri | da migliorare | her mesajı tarih sırasıyla okuyun |
| 10 | `open.mdx`, lead | Zip dosyasını açmanız gerekmez; | Non serve che apra il file zip | Tutta la pagina spiega come «aprire» (açmak) l’export, e qui dice che non serve aprirlo. «Nothing to unzip» in turco è «ayıklamak» (estrarre, la parola dei programmi di archivi) | da migliorare | Zip dosyasını ayıklamanız gerekmez; |
| 11 | `export.mdx`, scheda «Dışa aktarılan sohbeti Whatool’da açın» | Whatool onu iPhone’unuzda veya iPad’inizde yeniden okunabilir bir sohbete dönüştürür ve kelimeye, gönderene veya tarihe göre arar. | …la trasforma in una chat leggibile e la cerca per parola, mittente o data | «Onu … arar» vuol dire «la cerca» (va a cercarla), non «ci cerca dentro»; le altre pagine dicono giustamente «içinde arar» | da migliorare | Whatool onu iPhone’unuzda veya iPad’inizde yeniden okunabilir bir sohbete dönüştürür ve içinde kelimeye, gönderene veya tarihe göre arama yapar. |
| 12 | `search.mdx`, «Arama ipuçları», ultima voce | - **Aksanlar ve büyük harfler:** “cafe”, “Café”yi de bulur. | Accenti e maiuscole: «cafe» trova anche «Café» | «Aksan» in turco è soprattutto l’accento di pronuncia; un turco non scrive «Café» ma «kafe». Ciò che conta per chi scrive in turco sono ç ş ğ ö ü: la ricerca dell’app (`CONTAINS[cd]`) li trova anche scritti senza segni. Non vale per ı/i (vedi i dubbi), per questo la voce elenca le lettere | da migliorare | - **Ç, ş, ğ, ö, ü ve büyük harfler:** “cay”, “Çay”ı da bulur. |
| 13 | `tr.ts`, home.keep.h2 | Telefonunuzdan uzun yaşayan bir kopya | Una copia che vive a lungo dal tuo telefono | Corretto («-dan uzun» = più lungo di), ma con «daha» il paragone si legge al primo colpo | gusto | Telefonunuzdan daha uzun yaşayan bir kopya |
| 14 | `tr.ts`, home.keep.p | bir gezinin grubu | il gruppo di un viaggio | Un po’ secco; si dice il gruppo creato per un viaggio | gusto | bir gezi için kurulan grup |
| 15 | `tr.ts`, home.faq, «Yıllar önce…» | bugünkü .zip dosyalarını | i file .zip di oggi | Si può leggere «i .zip fatti oggi»; il contrasto con «eski .txt» lo chiarisce, ma «günümüzdeki» (di adesso) è più netto | gusto | günümüzdeki .zip dosyalarını |
| 16 | `tr.ts`, faq.lead | Aşağıda kısa yanıtlar var; anlatılacak daha çok şey olduğunda rehbere bir bağlantı da var. | Qui sotto ci sono risposte brevi; quando c’è di più da dire c’è anche un link alla guida | Due «var» di fila, frase da traduzione | gusto | Aşağıda kısa yanıtları bulabilirsiniz; anlatılacak daha çok şey varsa rehbere bir bağlantı da ekledik. |
| 17 | `tr.ts`, support.report.write | Ayrıca [whatool@lucarubin.com] adresine de yazabilirsiniz. | Inoltre può scrivere anche a… | «Ayrıca» e «de» dicono due volte «anche» | gusto | [whatool@lucarubin.com] adresine de yazabilirsiniz. |
| 18 | `tr.ts`, faq.purchases, «Whatool ücretsiz mi?» | reklamları kaldırır, daha fazla sohbete yer açar ve MERGE sınırını kaldırır. | rimuovono la pubblicità, fanno posto a più chat e rimuovono il limite di MERGE | «Kaldırır» due volte nella stessa frase | gusto | reklamları kaldırır, daha fazla sohbete yer açar ve MERGE sınırını ortadan kaldırır. |
| 19 | `tr.ts`, legal.trademarks.p | onlar tarafından onaylanmamış veya desteklenmemektedir. | non è approvata né sostenuta da loro | Due tempi diversi legati da «veya» (-mamış / -memektedir); si legge, ma stona in un testo legale | gusto | onlar tarafından onaylanmamakta veya desteklenmemektedir. |
| 20 | `tr.ts`, guide.importAlt | 17 KB, ve ok düğmesi | 17 KB, e il pulsante con la freccia | In turco non si mette la virgola prima di «ve» | gusto | 17 KB ve ok düğmesi |
| 21 | `tr.ts`, nav.label | Ana | Principale | Il lettore di schermo dice «Ana, gezinme»: corretto ma secco | gusto | Ana menü |
| 22 | `tr.ts`, guide.seo.desc | (167 caratteri) iPhone’da WhatsApp veya LINE sohbeti nasıl dışa aktarılır, Whatool’da nasıl açılır, kelimeye, gönderene veya tarihe göre nasıl aranır. WhatsApp’taki adlarla adım adım. | Come si esporta…, come si apre…, come si cerca… Passo per passo con i nomi di WhatsApp | La più lunga del sito. La nuova versione è di 147 caratteri e usa i verbi, che sono le parole cercate | gusto | iPhone’da WhatsApp veya LINE sohbetini dışa aktarın, Whatool’da açın, kelimeye, gönderene veya tarihe göre arayın. WhatsApp’taki adlarla adım adım. |
| 23 | `export.mdx`, description | (165 caratteri) .zip dosyasında neler olduğu | che cosa c’è nel file .zip | Accorcia a 157 caratteri | gusto | .zip’te neler olduğu |
| 24 | `help.mdx`, jump e index | jump «Durumunuzu bulun», index «Ne görüyorsunuz?» | «Trova la tua situazione», «Che cosa vedi?» | In inglese sono la stessa frase («Find what you see»); in turco due diverse. Funzionano tutte e due, si può lasciare | gusto | (lasciare, o index: «Durumunuzu bulun») |
| 25 | `help.mdx`, «“İçe aktarılmadı”» | id `i̇çe-aktarılmadı` | — | Il minuscolo di «İ» in JavaScript dà «i» più un punto combinante (U+0307): l’id è brutto se copiato, ma il link dell’indice lo usa identico e funziona | gusto | (lasciare) |

## Esiti completi

Tutto ciò che non è nelle osservazioni: ok. Retrotraduzione breve.

### Parti comuni (`tr.ts`, common, nav, footer)
| Chiave | Retrotraduzione | Esito |
|---|---|---|
| common.download | Scarica da App Store (dicitura ufficiale Apple) | ok |
| common.get | Scarica gratis (senza il nome: stessa lunghezza dell’inglese, 16) | ok |
| common.getApp | Scarica Whatool | ok |
| common.proof | Gratis su App Store · iPhone e iPad · Le chat restano sul tuo dispositivo | ok |
| common.scan | Inquadra con la fotocamera di iPhone o iPad | ok |
| common.qrAlt | Codice QR per Whatool su App Store | ok |
| common.skip, quick, breadcrumb | Vai al contenuto; Azioni rapide; Percorso della pagina | ok |
| common.store | Whatool su App Store: «Whatool: sohbet arama» (nome della scheda), di Luca Rubin, gratis; iPhone e iPad · 10 lingue | ok |
| nav (menu, guide, faq, support) | Menu, Guida, Domande frequenti (SSS), Assistenza | ok |
| nav.cards titoli e righe open/search | Esportare una chat su iPhone; Aprire una chat esportata – dal pannello di condivisione o da File; Cercare in una chat – per parola, mittente o data | ok |
| footer.langs, speaks, choose | Le dieci lingue di Whatool; Le lingue dell’app; Lingua del sito | ok |
| footer.lede | Leggi e cerca le chat WhatsApp e LINE esportate su iPhone e iPad | ok |
| footer.links | Esportare su iPhone; Aprire una chat esportata; Cercare in una chat; Unire con MERGE | ok |
| footer (help…legal) | Aiuto, SSS, Assistenza, Novità, Note legali, Privacy | ok |
| footer.trademarks | WhatsApp e LINE sono marchi dei loro titolari; Whatool non ha legami con nessuno dei due | ok |

### Home (`tr.ts`, home)
| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo.desc (162) | Apri le chat WhatsApp esportate su iPhone e iPad e cercale per parola, mittente o data. Gratis, senza account, offline; le chat restano sul dispositivo | ok |
| seo.ogDesc | Apri le chat che esporti da WhatsApp e cercale per parola, mittente o data | ok |
| close | Cerca nelle tue vecchie chat su iPhone; gratis su App Store, prova prima la chat d’esempio, poi porta le tue; Luca Rubin, sviluppatore indipendente, su App Store dal 2014 | ok |
| os | iOS 16.0 o successivo | ok |
| h1 | Cerca nelle tue chat WhatsApp esportate su iPhone | ok |
| lead (tranne n. 2) | Apri il file che WhatsApp crea quando esporti una chat e cerca negli anni di messaggi per parola, mittente o data | ok |
| how | Come si esporta una chat? | ok |
| art | Whatool in modalità scura su tre iPhone: davanti la ricerca di «deniz» in tutte le chat, risultati in arancione; accanto la lista con Aile appena importata e la chat Aile aperta | ok |
| steps.h2, label | Da WhatsApp a Whatool in tre passi; i tre passi, ognuno con la parte di schermo | ok |
| steps 1 (alt, h3, p) | Pannello di condivisione per WhatsApp Chat - Aile.zip con «Whatool’a Aktar»; Esporta la chat: apri, tocca il nome, poi «Sohbeti Dışa Aktar»; scegli «Medya dosyaları olmadan» per un file piccolo | ok |
| steps 2 | Sohbetler in Whatool: Aile sotto Gelenler, pronta; Mandala a Whatool: con Whatool installato tocca «Whatool’a Aktar», importa da sé | ok |
| steps 3 | Ricerca di «deniz» in Aile, quattro messaggi; Cerca: scrivi una parola, scegli un mittente o un intervallo di date; Whatool evidenzia ogni risultato | ok |
| privacy (h2, p, link, art) | Le tue chat restano sul tuo iPhone; legge e conserva sul dispositivo, nessun server, niente account, si aprono senza connessione, in aereo o all’estero | ok |
| search (h2, p, more, art) | Cerca per parola, mittente e data; combina i filtri e trova i messaggi di Annem del 2024 con [deniz]; vai a un giorno invece di scorrere anni; cerca in una chat o in tutte; Filtri con Annem sotto Kişiler | ok |
| keep.p (tranne n. 14), alt | La chat con chi ti manca; esportale prima di cambiare telefono, tienile in File o iCloud Drive, Whatool le apre anni dopo; quattro export in File: Aile, Lizbon 2026, Annem, Perşembe halı saha | ok |
| merge (h2, art, video; p tranne n. 6) | MERGE mette più chat su una linea del tempo; viaggio organizzato nel gruppo, in una chat a parte e con tua sorella; ogni messaggio tiene mittente e ora dell’export | ok |
| faq (h2, all, 4 domande) | Domande su Whatool; la chat è privata?; posso provare prima di esportare?; posso aprire una chat esportata anni fa? (.zip e .txt, da condivisione, File, iCloud Drive); Whatool è di WhatsApp? No, app indipendente dal 2014 | ok |

### FAQ (`tr.ts`, faq)
| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo.title (57), seo.desc (154) | SSS sulle chat WhatsApp esportate; dove restano le chat, come si importa, come funziona la ricerca, come si ripristinano gli acquisti | ok |
| h1, art | Domande sulle chat WhatsApp esportate su iPhone; Whatool in modalità scura, la chat Aile aperta | ok |
| app: cosa fa, cercare in tutte, MERGE (link), è di WhatsApp?, dispositivi, lingue | Apre le chat esportate da WhatsApp o LINE…; sì, in una o tutte, filtri combinabili; MERGE (vedi n. 7); no, indipendente; iPhone e iPad con iOS 16 o successivo; le dieci lingue (Endonezce, Vietnamca…) | ok |
| privacy: le chat escono dal telefono?, account?, pubblicità? | No; no, niente account né accesso; sì, Google AdMob, non vedono le chat, un acquisto le rimuove, consenso in Ayarlar → «Gizlilik seçenekleri» | ok |
| import: come la porto in Whatool? | Installa Whatool; nome, «Sohbeti Dışa Aktar», «Medya dosyaları olmadan» se chiesto; «Whatool’a Aktar», altrimenti «Eylemleri Düzenle…» | ok |
| import: export salvato prima | Sì, un file in File o iCloud Drive si apre allo stesso modo | ok |
| import: se cancello la chat, la copia esportata resta? | Sì, è una copia separata; cancellare la chat non la tocca | ok (riscrittura dichiarata: il senso è lo stesso) |
| import: perché manca «Sohbeti Dışa Aktar»? | Kısıtlı sohbet o Gelişmiş sohbet gizliliği attivi; nessuno può esportare; nel gruppo un amministratore dal telefono principale, in una chat a due uno qualsiasi dei due; link all’ancora | ok (ancora verificata nella pagina costruita) |
| import: foto e vocali? backup iCloud? | No, solo il testo, quindi «Medya dosyaları olmadan»; no, una chat esportata alla volta, il backup resta com’è | ok |
| purchases.h2, alt | La versione gratuita e gli acquisti; Sohbetler con Aile in cima | ok |
| purchases: gratis? (tranne n. 18), prova, ripristino | Sì, fino a 3 chat; «Örnek sohbetle deneyin», cancellabile; Ayarlar, «Ek özellikler», «Geri Yükle», stesso Apple Hesabı | ok |

### Assistenza, privacy, note legali (`tr.ts`)
| Chiave | Retrotraduzione | Esito |
|---|---|---|
| support.seo (64 / 132), ogTitle | Assistenza: aiuto per le chat WhatsApp esportate; guide da guardare prima, come segnalare, come ripristinare | ok |
| support.h1, lead | Assistenza Whatool per le chat esportate; quasi tutte le risposte sono nella guida o nelle SSS, altrimenti scrivici | ok |
| support.toReport, toRestore, art | Segnala un problema; Ripristina gli acquisti; la pagina Yardım dell’app | ok |
| support.try | Comincia da guida e SSS; esportare (nome, «Sohbeti Dışa Aktar»); quando una chat non si apre; SSS | ok |
| support.report (lead, list, art) | Dall’app: Ayarlar, «Sorun bildir», la mail ha già le versioni; versione in Ayarlar → «Sürüm», modello e iOS, che cosa hai fatto e che cosa è successo; Ayarlar con «Whatool’u bir arkadaşa öner», «Resmî web sitesi», «Sorun bildir», «Sürüm» | ok |
| support.restore | Su un nuovo iPhone o dopo reinstallare: Ayarlar, «Ek özellikler», «Geri Yükle»; stesso Apple Hesabı | ok |
| privacy.seo (51 / 157), close, h1, lead, policy, art | Le chat restano sul dispositivo; nessun server, niente account; informativa completa | ok |
| privacy.app (3 blocchi, link, alt) | Le chat esportate restano sul dispositivo, nemmeno lo sviluppatore le riceve; AdMob e Firebase, l’etichetta di App Store elenca identificativi, posizione approssimativa e dati pubblicitari, le chat no; un acquisto toglie la pubblicità, consenso in Ayarlar | ok |
| privacy.site | Nessun cookie né statistiche, quindi nessun banner; GitHub registra gli IP per sicurezza; i pulsanti di App Store portano nome e posizione, il link niente di te | ok |
| legal (seo, h1, lead, art, h2) | Note legali; marchi, licenza e riconoscimenti | ok |
| legal.trademarks (tranne n. 19), apple, own | Marchi dei titolari; formula Apple con «Apple Inc.’in»; se possiedi un marchio scrivi e guardiamo | ok |
| legal.license, maker, fonts | Codice MIT, testi e marchio con tutti i diritti riservati, sorgente su GitHub; fatto da Luca Rubin; Manrope e JetBrains Mono, SIL OFL | ok |

### Guida, indice e parti fisse (`tr.ts`, guide e article)
| Chiave | Retrotraduzione | Esito |
|---|---|---|
| guide.seo.title (62), ogTitle, h1 | Guida alle chat WhatsApp esportate su iPhone | ok |
| guide.lead, start, art | Come tirare fuori una chat da WhatsApp, aprirla e trovare il messaggio; Comincia dall’export | ok |
| guide.out, read, help | Esporta le chat WhatsApp e LINE; Leggi e cerca le chat; Aiuto e soluzione dei problemi | ok |
| guide.cards (tranne merge) | Titoli «come si…» e righe fedeli all’inglese | ok |
| guide.video | Registrazione: una ricerca nella chat Aile | ok |
| article.onPage, related, proof | In questa pagina; Guide correlate; gratis, la chat resta sul dispositivo | ok |
| article.who (label, group) | Chi può attivare o disattivare Kısıtlı sohbet; nel gruppo chiedi a un amministratore, poi esporta di nuovo | ok |
| article.file | Export di Aile aperto come testo; WhatsApp Chat - Aile.zip, archivio ZIP; Annem: chi viene al mare domenica? Faccio i panini; Babam: io ci sono, porto le sedie; Annem: porta anche l’ombrellone grande; Can: porto io il pallone; Elif: partiamo alle 10, la macchina è piena | ok |

### Articoli (`src/content/guida/tr/`)
| Articolo, parte | Retrotraduzione | Esito |
|---|---|---|
| export: title (57), h1, lead, install, jump, label, related, close | Come esportare una chat WhatsApp su iPhone; apri, tocca il nome, scorri, «Sohbeti Dışa Aktar»; installa prima Whatool e compare «Whatool’a Aktar» | ok |
| export: passi 1, 3, 4, 5 | Apri la chat; «Sohbeti Dışa Aktar»; le tre voci di WhatsApp lettera per lettera, scegli «Medya dosyaları olmadan»; Mesajlar, Dosyalar’a Kaydet, Notlar, Mail | ok |
| export: figura, scheda (tranne n. 11) | Passo 5 con «Whatool’a Aktar»; installa, «Whatool’a Aktar» al passo 5, altrimenti «Eylemleri Düzenle…»; già salvato? condividilo da File | ok |
| export: contenuto, copia, export o backup, quando manca | .zip con il nome della chat, testo con mittente e ora, i media se scelti, i messaggi «visualizza una volta» no; la copia resta; il backup ripristina in WhatsApp, l’export non si reimporta; Kısıtlı sohbet / Gelişmiş sohbet gizliliği, chi può spegnerlo | ok |
| help: title (64), description (159), h1, lead, label | Chat esportata che non si apre: che cosa controllare | ok |
| help: testo semplice, «Whatool’a Aktar» manca, «Sohbeti Dışa Aktar» manca | È così che WhatsApp esporta; tieni premuto in File, «Paylaş», «Whatool’a Aktar»; Whatool installato, un file alla volta, «Eylemleri Düzenle…»; link all’ancora di export | ok |
| help: «Hangi uygulamadan?», «İçe aktarılmadı», «Kısmen içe aktarıldı», «Sınıra ulaşıldı» | Etichette dell’app esatte; «Seç»; usa il file com’è; tiene i messaggi letti, il nuovo file arriva come chat nuova; link all’ancora di purchases | ok |
| help: foto, import lento, ancora bloccato | Solo testo; una chat alla volta, «Medya dosyaları olmadan»; «Sorun bildir», non mettere la chat nella mail | ok |
| line: title (53), description (163), h1, lead, install | Come esportare una chat LINE su iPhone; menu, impostazioni, esporta la cronologia: voci descritte, senza virgolette | ok |
| line: passi, scheda, contenuto, backup | Come l’inglese; aggiunge, come le altre lingue, che i nomi delle voci cambiano con la lingua di LINE; «Hangi uygulamadan?», «Seç», poi LINE | ok |
| merge: title (59), h1, lead, install, label, close | Come unire chat WhatsApp; «Diğer Sohbetlerle Birleştir»; in WhatsApp le chat restano come sono | ok |
| merge: passi 1-5, «MERGE MODU» | Esporta e importa; di’ chi sei; «…», «Diğer Sohbetlerle Birleştir»; l’altra chat, «Bitti»; «Tamam»; la chat dice «MERGE MODU», tornando alla lista si separano | ok |
| merge: a che serve, scheda, cercare | Chi ha cambiato numero; un viaggio; un evento di famiglia (vostra madre, «anneniz»: esempio generico); cerca come in ogni altra chat | ok |
| old: title (57), description (157), h1, lead, install, label | Come trovare vecchi messaggi WhatsApp; tocca l’anno che ricordi | ok |
| old: passi, Dal/Al, primi messaggi, una parola | Pulsante Filtreler (cerchio con tre linee); «Dönem», l’anno, «Bitti»; «Başlangıç» e «Bitiş»; stesso giorno in tutti e due; link all’ancora di search | ok |
| old: scheda, conservare, messaggi cancellati | Trova il giorno, la persona, la parola; l’export resta anche se svuoti la chat; se cancellato prima dell’export, Whatool non lo recupera | ok |
| open: title (64), description (164), h1, lead (tranne n. 10), label | Come aprire una chat WhatsApp esportata; bolle, mittenti e date | ok |
| open: passi 1-6, figura, scheda | Installa; trova «WhatsApp Chat - Aile.zip» in File; tieni premuto, «Paylaş»; «Whatool’a Aktar» o «Eylemleri Düzenle…»; freccia; «Hazır», tocca il tuo nome | ok |
| open: direttamente da WhatsApp, quali file, «Hangi uygulamadan?» | Salta File; .zip di oggi con o senza media, vecchi .txt, testo di LINE; il backup iCloud è altro; riconosce l’inizio del nome, altrimenti «Seç» | ok |
| purchases: title (62), description (160), h1, lead, jump, label, close | Come togliere la pubblicità e ripristinare gli acquisti; «Reklamları kaldır»; stesso Apple Hesabı | ok (ancora verificata) |
| purchases: togliere, cosa comprare, «Sınıra ulaşıldı», ripristinare | Prezzo nella tua valuta, paghi una volta; nessun abbonamento, 3 chat gratis, fino a 5 o illimitate, tutto insieme; la chat d’esempio conta; in MERGE oltre due; App Store con l’account giusto, «Ek özellikler», «Geri Yükle» | ok |
| purchases: «Bu Apple Hesabı için geri yüklenecek bir satın alma yok», ancora mancante | Il messaggio dell’app lettera per lettera; appare anche se gli acquisti sono già attivi; scrivi quale acquisto manca | ok |
| search: title (60), description (164), h1, lead, install, label, close | Cercare in una chat WhatsApp per parola, mittente, data | ok |
| search: passi, mittente, data, combinare | Campo di ricerca sotto il nome, tasto Ara della tastiera; arancione, frecce, «Yalnızca sonuçlar»; «Kişiler», «Bitti», «Tüm kişiler»; «Dönem», «Başlangıç», «Bitiş», il punto; «deniz», Annem, 2024 | ok |
| search: scheda, cosa fa WhatsApp, tutte le chat | Anche senza connessione, «Örnek sohbetle deneyin»; WhatsApp cerca una parola e porta a una data (nessun calendario attribuito); campo sopra la lista, risultati raggruppati per chat | ok |
| search: consigli (tranne n. 12) | Più parole in qualunque ordine; frase esatta fra virgolette; parte di una parola: «tatil» trova «tatilde» (adattamento dichiarato, giusto per il turco) | ok |

### Indirizzi (`src/lib/site.ts`, SLUGS.tr)
rehber, sss, destek, gizlilik, yasal-bilgiler; whatsapp-sohbetini-disa-aktarma-iphone, line-sohbetini-disa-aktarma, disa-aktarilan-whatsapp-sohbetini-acma, whatsapp-sohbetinde-arama, eski-whatsapp-mesajlarini-bulma, whatsapp-sohbetlerini-birlestirme, reklamlari-kaldirma-ve-satin-alimlari-geri-yukleme, sorun-giderme: naturali, senza lettere turche: ok.

## Verifiche fatte sulle scelte del traduttore (`note-tr.md`)
- Suffissi: dopo le virgolette senza apostrofo, come vuole la TDK; dopo i nomi propri con l’apostrofo. Armonia vocalica e consonantica controllata su tutti (WhatsApp’ta/’tan/’ın, Whatool’a/’u/’un/’da, iPhone’da, iPad’de, Drive’da, iCloud’daki, LINE’ı/’a/’dan, SSS’de/’ye, 2014’ten, 2024’te, 10’da, “Aktar”a, “olmadan”ı, “Düzenle…”ye, “deneyin”e, “Tamam”a): giusta.
- «Sohbeti Dışa Aktar»: è la voce che cita anche l’app (aiuto, passo 2) e la sua scheda; la guida di WhatsApp la mette al gerundio («Sohbeti dışa aktarma»), com’è suo uso. «Medya dosyaları olmadan» è la guida di WhatsApp: vedi i dubbi sull’app.
- «Annem» nelle didascalie, «anneniz» nell’esempio generico di MERGE: giusto.
- «Ücretsiz indirin»: stessa lunghezza di «Get Whatool free»; «Whatool: sohbet arama» è il nome nella scheda.
- Titolo «Bu Apple Hesabı için…»: identico all’app.
- «MERGE özelliği / sınırı / ile»: corretto, MERGE resta un nome invariabile.
- Le ancore fra pagine (export, purchases, search) esistono nelle pagine costruite in `dist/tr/`.

## Decisioni (20-12-2026)

Applicate le 12 osservazioni da migliorare e quelle di gusto dalla 13 alla 23; lasciate come sono la 24 e la 25, come propone il revisore. «Sohbeti Dışa Aktar» resta come nella scheda dello store; «Medya dosyaları olmadan» come nella guida di WhatsApp di oggi (l'aiuto dell'app scrive ancora «Medya Ekleme»: da segnalare allo sviluppo).


## Catture in turco (22-12-2026, whatool-swift#553)

Un revisore indipendente ha confrontato i testi con le catture turche della 3.0. Applicato: nei quattro testi alternativi della lista e della ricerca il titolo è «Sohbetleriniz», come nell'app; la riga del file d'esempio dice «Sandviçleri ben yaparım», come il messaggio nelle catture; nelle due descrizioni della cattura File i quattro file sono nell'ordine in cui compaiono (Aile, Annem, Lizbon 2026, Perşembe halı saha). Respinto: il tasto della tastiera con la lente al posto di «Ara», che segue il testo inglese approvato («tap Search»). Resta nota allo sviluppo la scritta «Medya Ekleme» della guida dell'app.
