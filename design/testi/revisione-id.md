# Revisione della traduzione in indonesiano (#3)

Traduzione buona: senso fedele, registro giusto, «chat» e «file» sempre uguali, prefissi me-/di- e «di» staccato corretti, e tutte le etichette dell'app e di iOS fra virgolette esistono lettera per lettera. Restano alcuni calchi dall'inglese e una frase che può dire il contrario.
55 osservazioni: 1 errore, 36 da migliorare, 18 di gusto. Lavoro fatto sui sorgenti: le pagine non erano ancora costruite, quindi lo spazio è stimato dalla lunghezza dei testi e le foto restano da guardare.

## Osservazioni

Nella colonna «Testo attuale» c'è il pezzo esatto da sostituire. Ogni pezzo compare una volta sola nel suo file, tranne il n. 2 (due volte). Il n. 32 sta una volta in ognuno dei sei file.

| N. | File e chiave | Testo attuale | Retrotraduzione | Problema | Gravità | Correzione proposta |
|---|---|---|---|---|---|---|
| 1 | `open.mdx` · «Buka langsung dari WhatsApp» | Anda bisa melewati aplikasi File. | Puoi passare per l'app File / puoi saltare l'app File | «melewati» vuol dire sia «saltare» sia «passare attraverso»: la frase può dire il contrario di «You can skip Files». | errore | Anda tidak perlu lewat aplikasi File. |
| 2 | `id.ts` · legal.seo.desc e legal.lead (stesso testo) | Merek dagang, lisensi, dan kredit untuk situs web Whatool. | Marchi, licenza e credito/prestito per il sito di Whatool | «kredit» in indonesiano è prima di tutto il prestito: «kredit untuk situs web» si legge «finanziamento per il sito». È anche la descrizione nei motori di ricerca. | da migliorare | Merek dagang, lisensi, dan atribusi situs web Whatool. |
| 3 | `id.ts` · legal.h2 | h2: 'Merek dagang, lisensi, dan kredit' | Marchi, licenza e credito/prestito | Come sopra. | da migliorare | h2: 'Merek dagang, lisensi, dan atribusi' |
| 4 | `id.ts` · home.lead | lalu cari di antara pesan bertahun-tahun berdasarkan kata, pengirim, atau tanggal. | poi cerca fra messaggi di anni per parola, mittente o data | «cari» resta senza oggetto, e «di antara pesan bertahun-tahun» è un calco di «search years of messages». «riwayat chat» è il termine di WhatsApp. | da migliorare | lalu cari pesan di riwayat chat bertahun-tahun berdasarkan kata, pengirim, atau tanggal. |
| 5 | `id.ts` · home.keep.h2 | Salinan yang lebih awet dari ponsel Anda | Una copia più duratura del tuo telefono | Nel comparativo l'indonesiano corretto vuole «daripada»; «dari» è del parlato, e questo è un titolo. | da migliorare | Salinan yang lebih awet daripada ponsel Anda |
| 6 | `id.ts` · home.keep.p | Chat dengan orang yang Anda rindukan, grup dari sebuah perjalanan. | La chat con qualcuno che ti manca, il gruppo proveniente da un viaggio | «grup dari sebuah perjalanan» è il calco di «the group from a trip»: nessuno lo direbbe. | da migliorare | Chat dengan orang yang Anda rindukan, grup liburan bersama. |
| 7 | `id.ts` · home.merge.p | di chat terpisah, dan dengan saudara perempuan Anda terbaca | in una chat a parte, e con la tua sorella (di sesso femminile) si legge | «saudara perempuan» è da dizionario: si dice «kakak» o «adik». Manca anche «di chat» davanti al terzo elemento. | da migliorare | di chat terpisah, dan di chat dengan kakak Anda terbaca |
| 8 | `id.ts` · faq.app.list[0].q | Apa yang dilakukan Whatool? | Che cosa sta facendo / fa Whatool? | Calco di «What does Whatool do?». La domanda su MERGE, due righe sotto, dice già «Apa fungsi…». | da migliorare | Apa fungsi Whatool? |
| 9 | `id.ts` · faq.import.list[3].a | Kemungkinan besar “Obrolan terbatas” aktif di chat itu, atau “Privasi obrolan tingkat lanjut”, pengaturan yang digantikannya. | Molto probabilmente «Obrolan terbatas» è attivo in quella chat, o «Privasi obrolan tingkat lanjut», l'impostazione da esso sostituita | «yang digantikannya» non dice quale delle due sostituisce l'altra. Meglio dire che è il nome nelle versioni precedenti, come nella guida. | da migliorare | Kemungkinan besar pengaturan “Obrolan terbatas” aktif di chat itu. Di versi WhatsApp sebelumnya, namanya “Privasi obrolan tingkat lanjut”. |
| 10 | `id.ts` · faq.import.list[4].a | Whatool membaca teks pesan Anda. | Whatool legge il testo dei tuoi messaggi | Dopo «Tidak» serve il «solo»: così com'è non spiega il no. | da migliorare | Whatool hanya membaca teks pesan Anda. |
| 11 | `id.ts` · faq.purchases.list[2].a | Pembelian Anda kembali jika Anda memakai Akun Apple yang sama seperti saat membeli; jika masih ada yang kurang, periksa Akun Apple mana yang sedang Anda gunakan. | I tuoi acquisti tornano se usi lo stesso Apple Account come quando hai comprato; se manca ancora qualcosa, controlla quale Apple Account stai usando | Tre «Anda» in una frase, e «yang sama» regge «dengan», non «seperti». | da migliorare | Pembelian akan kembali jika Anda memakai Akun Apple yang sama dengan saat membeli; jika masih ada yang kurang, periksa Akun Apple mana yang sedang digunakan. |
| 12 | `id.ts` · support.restore.p | Pembelian Anda kembali jika Anda memakai Akun Apple yang sama seperti saat membeli. Jika masih ada yang kurang, periksa Akun Apple mana yang sedang Anda gunakan. | Come sopra | Come sopra. | da migliorare | Pembelian akan kembali jika Anda memakai Akun Apple yang sama dengan saat membeli. Jika masih ada yang kurang, periksa Akun Apple mana yang sedang digunakan. |
| 13 | `id.ts` · support.report.write | Anda juga bisa menulis ke [whatool@lucarubin.com]. | Puoi anche scrivere a […] | «menulis ke» è il calco di «write to»: in indonesiano si manda un'email. | da migliorare | Anda juga bisa mengirim email ke [whatool@lucarubin.com]. |
| 14 | `id.ts` · legal.trademarks.own | Tulis ke [whatool@lucarubin.com] dan kami akan memeriksanya. | Scrivi a […] e lo controlleremo | Come sopra. | da migliorare | Kirim email ke [whatool@lucarubin.com] dan kami akan memeriksanya. |
| 15 | `help.mdx` · «Masih belum teratasi?» | Atau tulis ke [whatool@lucarubin.com](mailto:whatool@lucarubin.com). | Oppure scrivi a […] | Come sopra. | da migliorare | Atau kirim email ke [whatool@lucarubin.com](mailto:whatool@lucarubin.com). |
| 16 | `purchases.mdx` · «Masih ada yang kurang?» | Tulis ke [whatool@lucarubin.com](mailto:whatool@lucarubin.com) | Scrivi a […] | Come sopra. | da migliorare | Kirim email ke [whatool@lucarubin.com](mailto:whatool@lucarubin.com) |
| 17 | `id.ts` · privacy.seo.title | Whatool \| Privasi: chat Anda tetap di perangkat Anda | Privacy: le tue chat restano sul tuo dispositivo | Due «Anda» in sei parole. Il resto del sito dice già «chat tetap di perangkat Anda». | da migliorare | Whatool \| Privasi: chat tetap di perangkat Anda |
| 18 | `id.ts` · privacy.h1 | h1: 'Chat Anda tetap di perangkat Anda' | Le tue chat restano sul tuo dispositivo | Come sopra, ed è il titolo della pagina. | da migliorare | h1: 'Chat tetap di perangkat Anda' |
| 19 | `id.ts` · legal.trademarks.p | Whatool adalah aplikasi independen: tidak berafiliasi dengan, tidak didukung, dan tidak disponsori oleh WhatsApp atau LINE. | Whatool è un'app indipendente: non affiliata con, non sostenuta e non sponsorizzata da WhatsApp o LINE | «berafiliasi dengan, …» con la preposizione sospesa è sintassi inglese: in indonesiano non si può lasciare «dengan» senza il suo nome. | da migliorare | Whatool adalah aplikasi independen: tidak berafiliasi dengan WhatsApp atau LINE, dan tidak didukung atau disponsori oleh keduanya. |
| 20 | `export.mdx` · «Jika “Ekspor chat” tidak ada» | Kemungkinan “Obrolan terbatas” aktif di chat itu. Di versi WhatsApp sebelumnya, namanya “Privasi obrolan tingkat lanjut”. | Può darsi che «Obrolan terbatas» sia attivo in quella chat. Nelle versioni precedenti si chiamava «Privasi obrolan tingkat lanjut» | La guida di WhatsApp scrive le due voci sia con «Obrolan» sia con «Chat»: qui, dove rimandano FAQ e supporto, il lettore deve trovare entrambe le forme. E «probably» è «kemungkinan besar». | da migliorare | Kemungkinan besar pengaturan “Obrolan terbatas” aktif di chat itu; namanya bisa juga “Chat terbatas”. Di versi WhatsApp sebelumnya, namanya “Privasi obrolan tingkat lanjut” atau “Privasi chat tingkat lanjut”. |
| 21 | `help.mdx` · «“Ekspor chat” tidak ada di WhatsApp» | Kemungkinan “Obrolan terbatas” aktif di chat itu. | Può darsi che «Obrolan terbatas» sia attivo in quella chat | «probably» si è indebolito in «può darsi». | da migliorare | Kemungkinan besar pengaturan “Obrolan terbatas” aktif di chat itu. |
| 22 | `help.mdx` · jump | jump: ["Temukan masalah Anda", "#find"] | Trova i tuoi problemi | Si legge «scopri i tuoi problemi»: buffo su un pulsante. | da migliorare | jump: ["Lihat daftar masalah", "#find"] |
| 23 | `help.mdx` · index | index: "Temukan masalah Anda" | Trova i tuoi problemi | Come sopra, come titolo dell'indice. | da migliorare | index: "Masalah yang Anda alami" |
| 24 | `help.mdx` · «“Diimpor sebagian”» | Whatool menyimpan pesan yang sudah dibaca sebelum terjadi masalah, | Whatool conserva i messaggi già letti prima che succedesse un problema | «pesan yang sudah dibaca» per chi usa WhatsApp sono i messaggi letti da lui (le spunte blu), non quelli elaborati dall'app. | da migliorare | Whatool menyimpan pesan yang sempat diproses sebelum terjadi masalah, |
| 25 | `open.mdx` · lead | Anda membaca hasil ekspornya kembali sebagai chat, dengan balon chat, pengirim, dan tanggal, dan bisa mencari pesan di dalamnya. | Tu leggi di nuovo il risultato dell'esportazione come chat, con fumetti, mittenti e date, e puoi cercarvi messaggi | Calco di «You read the export as a chat again», con due «dan» di fila: frase zoppa nel punto più letto della pagina. | da migliorare | Hasil ekspornya tampil lagi sebagai chat, lengkap dengan balon chat, pengirim, dan tanggal, dan Anda bisa mencari pesan di dalamnya. |
| 26 | `open.mdx` · «File yang bisa dibuka», ultimo paragrafo | Cadangan WhatsApp di iCloud adalah hal lain: cadangan memulihkan chat Anda ke WhatsApp. | Un backup WhatsApp in iCloud è un'altra cosa: il backup ripristina le tue chat in WhatsApp | «adalah hal lain» è il calco di «is something else». | da migliorare | Cadangan WhatsApp di iCloud berbeda: fungsinya memulihkan chat Anda ke WhatsApp. |
| 27 | `search.mdx` · h1 | h1: "Cara mencari di chat WhatsApp berdasarkan kata, pengirim, atau tanggal" | Come cercare nella chat WhatsApp in base a parola, mittente o data | «mencari» vuole l'oggetto: «mencari di chat» suona monco. È anche l'h1 più lungo del sito (70 caratteri, l'inglese 53). | da migliorare | h1: "Cara mencari pesan WhatsApp menurut kata, pengirim, atau tanggal" |
| 28 | `search.mdx` · description | Cari di chat WhatsApp di iPhone berdasarkan kata, pengirim, atau tanggal, dan padukan ketiganya. Temukan semua pesan seseorang dalam setahun atau antara dua hari. | Cerca nella chat WhatsApp su iPhone per parola, mittente o data, e combina i tre. Trova tutti i messaggi di qualcuno in un anno o fra due giorni | Come sopra; 162 caratteri, e «antara dua hari» si legge «nel giro di due giorni». | da migliorare | Cari pesan di chat WhatsApp di iPhone menurut kata, pengirim, atau tanggal, atau ketiganya. Temukan semua pesan seseorang dalam setahun atau antara dua tanggal. |
| 29 | `search.mdx` · lead | Setelah itu, persempit berdasarkan pengirim, tahun, atau rentang antara dua tanggal, bisa juga semuanya sekaligus. | Dopo, restringi in base a mittente, anno o intervallo fra due date, si può anche tutto insieme | Manca l'oggetto di «persempit», e «rentang antara dua tanggal» è ridondante. | da migliorare | Setelah itu, persempit hasilnya berdasarkan pengirim, tahun, atau rentang tanggal, bisa juga semuanya sekaligus. |
| 30 | `search.mdx` · close.title | Cari di antara pesan WhatsApp bertahun-tahun di iPhone Anda | Cerca fra messaggi WhatsApp di anni sul tuo iPhone | Come in home.lead. | da migliorare | Cari pesan di riwayat chat WhatsApp bertahun-tahun di iPhone |
| 31 | `search.mdx` · Scheda «Temukan di chat Anda sendiri» | Whatool mencari di antara pesan bertahun-tahun di iPhone atau iPad Anda, bahkan tanpa koneksi. | Whatool cerca fra messaggi di anni sul tuo iPhone o iPad, anche senza connessione | Come sopra. | da migliorare | Whatool mencari pesan di riwayat chat bertahun-tahun di iPhone atau iPad Anda, bahkan tanpa koneksi. |
| 32 | `export, help, merge, old, open, purchases (.mdx)` · related, la voce «search» | Mencari di chat WhatsApp berdasarkan kata, pengirim, atau tanggal | Cercare nella chat WhatsApp in base a parola, mittente o data | Come l'h1 a cui porta: «mencari» senza oggetto. | da migliorare | Mencari pesan WhatsApp menurut kata, pengirim, atau tanggal |
| 33 | `line.mdx` · related, la voce «search» | Mencari di dalam chat berdasarkan kata, pengirim, atau tanggal | Cercare dentro la chat in base a parola, mittente o data | Come sopra. | da migliorare | Mencari pesan di chat menurut kata, pengirim, atau tanggal |
| 34 | `line.mdx` · description | Setelah itu, baca dan cari di Whatool. | Dopo, leggi e cerca in Whatool | Senza oggetto si legge «cerca dentro Whatool», non nella chat. | da migliorare | Setelah itu, baca dan cari isinya di Whatool. |
| 35 | `old.mdx` · description | Temukan pesan WhatsApp dari bertahun-tahun lalu tanpa menggulir jauh. Langsung ke tahun atau harinya, | Trova messaggi WhatsApp di anni fa senza scorrere lontano. Direttamente all'anno o al giorno | Le parole che si scrivono cercando sono «chat lama» e «scroll»: il titolo dice già «pesan lama», la descrizione può portare le altre due. | da migliorare | Cari chat WhatsApp lama dari bertahun-tahun lalu tanpa scroll jauh. Langsung ke tahun atau harinya, |
| 36 | `purchases.mdx` · «Batas tercapai», importazione | Saat Anda mengimpor chat, artinya Anda sudah mencapai 3 chat yang ditampung versi gratis. | Quando importi una chat, significa che hai già raggiunto le 3 chat contenute dalla versione gratuita | Senza soggetto la frase dice che importare una chat significa avere raggiunto il limite: calco di «When you import a chat, it means…». | da migliorare | Jika pesan ini muncul saat Anda mengimpor chat, artinya batas 3 chat di versi gratis sudah tercapai. |
| 37 | `purchases.mdx` · «Batas tercapai», MERGE | Saat Anda menggabungkan chat, artinya Anda memilih lebih dari dua chat: | Quando unisci chat, significa che scegli più di due chat | Come sopra. | da migliorare | Jika muncul saat menggabungkan chat, artinya Anda memilih lebih dari dua chat: |
| 38 | `id.ts` · nav.cards[2].line | line: 'Berdasarkan kata, pengirim, atau tanggal' | In base a parola, mittente o data | 40 caratteri contro i 38 della scheda accanto: non stona, ma «Menurut» dice lo stesso, è la parola della scheda dello store e accorcia a 36. | gusto | line: 'Menurut kata, pengirim, atau tanggal' |
| 39 | `id.ts` · home.seo.desc | di iPhone dan iPad, cari berdasarkan kata, pengirim, atau tanggal. Gratis, tanpa akun, | su iPhone e iPad, cerca in base a parola, mittente o data | Due frasi unite da una virgola: con «lalu» scorre, e resta entro 160. | gusto | di iPhone dan iPad, lalu cari menurut kata, pengirim, atau tanggal. Gratis, tanpa akun, |
| 40 | `id.ts` · home.h1 | Cari isi chat WhatsApp yang diekspor, langsung di iPhone | Cerca il contenuto delle chat WhatsApp esportate, direttamente su iPhone | 56 caratteri contro 45: corretto, ma il titolo più visto può essere più netto. Da decidere sulle foto. | gusto | Cari isi chat WhatsApp yang diekspor di iPhone |
| 41 | `id.ts` · faq.h1 | h1: 'Pertanyaan tentang chat WhatsApp yang diekspor di iPhone' | Domande sulle chat WhatsApp esportate su iPhone | Come il titolo portoghese già accorciato; toglie anche il dubbio «esportate su iPhone». | gusto | h1: 'Pertanyaan tentang chat WhatsApp yang diekspor' |
| 42 | `id.ts` · faq.app.list[0].a | Whatool membuka chat yang Anda ekspor dari WhatsApp atau LINE, lalu Anda bisa membacanya dan mencari pesan di dalamnya di iPhone atau iPad. | Whatool apre le chat che esporti da WhatsApp o LINE, poi puoi leggerle e cercarvi messaggi su iPhone o iPad | «di dalamnya di iPhone» inciampa. | gusto | Whatool membuka chat yang Anda ekspor dari WhatsApp atau LINE, sehingga bisa dibaca dan dicari isinya di iPhone atau iPad. |
| 43 | `id.ts` · faq.app.list[4].q | Di perangkat apa saja Whatool berjalan? | Su quali dispositivi gira Whatool? | Vicino a «does it run on»; la domanda dopo ha già la forma naturale «Whatool tersedia dalam…». | gusto | Whatool bisa dipakai di perangkat apa saja? |
| 44 | `id.ts` · faq.privacy.list[1].a | Anda tidak perlu membuat akun atau masuk, | Non devi creare un account o entrare | «masuk» da solo è «entrare»; nel parlato di oggi è «login». | gusto | Anda tidak perlu membuat akun atau login, |
| 45 | `id.ts` · support.report.lead | Cara tercepat adalah dari aplikasi: | Il modo più rapido è dall'app | «lewat» è la preposizione del mezzo. | gusto | Cara tercepat adalah lewat aplikasi: |
| 46 | `id.ts` · privacy.app.list[0].p | Whatool mengimpor dan membaca file ekspor serta mencari pesan di dalamnya di perangkat Anda, dan bisa dipakai tanpa koneksi. | Whatool importa e legge i file esportati e cerca messaggi al loro interno sul tuo dispositivo, e si usa senza connessione | «di dalamnya di perangkat» inciampa; «sul dispositivo» è il punto e va in testa. | gusto | Di perangkat Anda, Whatool mengimpor dan membaca file ekspor serta mencari pesan di dalamnya, bahkan tanpa koneksi. |
| 47 | `id.ts` · privacy.app.list[1].p | dan aplikasi menghitung statistik penggunaannya dengan Google Firebase. | e l'app calcola le statistiche del suo uso con Google Firebase | «mengumpulkan statistik penggunaan» è la forma abituale, e più chiara in una dichiarazione di privacy. | gusto | dan aplikasi mengumpulkan statistik penggunaan melalui Google Firebase. |
| 48 | `id.ts` · legal.h1 | Informasi hukum aplikasi chat Whatool | Informazioni legali dell'app di chat Whatool | «aplikasi chat» è un'app per chattare: italiano, portoghese e tedesco dicono già solo «app Whatool». | gusto | Informasi hukum aplikasi Whatool |
| 49 | `id.ts` · guide.seo.desc | lalu cari menurut kata, pengirim, atau tanggal, dengan nama menu dari WhatsApp. | poi cerca per parola, mittente o data, con nomi di menu da WhatsApp | La coda si attacca a «cerca»: sembra che si cerchi con i nomi dei menu. | gusto | lalu cari menurut kata, pengirim, atau tanggal. Nama menunya sesuai WhatsApp. |
| 50 | `id.ts` · article.who.two[1] | Ketuk namanya, lalu “Obrolan terbatas”, dan nonaktifkan | Tocca il nome, poi «Obrolan terbatas», e disattiva | Con il verbo «buka» i tre passi sono netti. | gusto | Ketuk namanya, buka “Obrolan terbatas”, lalu nonaktifkan |
| 51 | `export.mdx` · «Ekspor chat, langkah demi langkah», passo 5 | Catatan, Mail, atau aplikasi seperti Whatool. | Note, Mail o un'app come Whatool | In line.mdx la stessa frase dice «aplikasi lain seperti Whatool». | gusto | Catatan, Mail, atau aplikasi lain seperti Whatool. |
| 52 | `export.mdx` · «Ekspor atau cadangan» | Cadangan WhatsApp memulihkan chat Anda ke WhatsApp | Il backup di WhatsApp ripristina le tue chat in WhatsApp | In Indonesia si dice e si cerca molto «backup»: una volta fra parentesi aiuta chi legge e chi cerca. | gusto | Cadangan (backup) WhatsApp memulihkan chat Anda ke WhatsApp |
| 53 | `help.mdx` · «“Dari app mana?”» | Ketuk “Pilih” dan tentukan aplikasi tempat Anda mengekspornya. | Tocca «Pilih» e stabilisci l'app dove l'hai esportata | Più diretto, e si capisce che è l'app di partenza. | gusto | Ketuk “Pilih”, lalu pilih aplikasi asal ekspornya. |
| 54 | `old.mdx` · «Langsung ke waktu yang Anda ingat» | Jika Anda tahu tanggalnya, atur “Dari” dan “Hingga” sebagai gantinya. | Se conosci le date, imposta «Dari» e «Hingga» in sua sostituzione | «sebagai gantinya» è «instead» tradotto: qui basta «cukup». | gusto | Jika Anda tahu tanggalnya, cukup atur “Dari” dan “Hingga”. |
| 55 | `site.ts` · SLUGS.id.articles.search | search: 'cari-di-chat-whatsapp' | cercare-in-chat-whatsapp | Come l'h1: con «pesan» lo slug è naturale e porta la parola cercata. Si cambia solo adesso, prima della pubblicazione. | gusto | search: 'cari-pesan-di-chat-whatsapp' |

## Punti chiesti in particolare

- **«Obrolan terbatas» e «Privasi obrolan tingkat lanjut»**: nella stessa pagina della guida di WhatsApp in indonesiano si leggono, per la voce nuova, «Obrolan terbatas» (la più frequente, ed è il nome dell'interruttore), «Chat terbatas» e «Obrolan dibatasi» (la riga da toccare); per la vecchia, «Privasi obrolan tingkat lanjut» e «Privasi chat tingkat lanjut». La stampa indonesiana (titolo di Liputan6) usa «chat» per la vecchia. Conviene tenere «Obrolan terbatas» e «Privasi obrolan tingkat lanjut» dappertutto, e dare le due forme con «chat» una volta sola, nell'articolo dell'esportazione (n. 20), dove portano i rimandi di FAQ e risoluzione dei problemi.
- **Terza scheda del menu**: 40 caratteri contro i 23 dell'inglese, ma la scheda accanto ne ha 38: se sta quella, sta anche questa. Con «Menurut» scende a 36 (n. 38).
- **«Anda»**: 169 contro i 223 fra «you» e «your» dell'inglese, già sfoltiti. Pesano solo nei punti n. 11, 12, 17 e 18.
- **Istruzioni passo per passo**: ricontrollate una per una con i testi dell'app e di iOS 26.5; portano dove dicono. «Semua orang» nell'app ha il numero fra parentesi, come «All the people» in inglese.
- **Messaggi d'esempio**: colloquiali e naturali («ya», «udah», i genitori che parlano di sé come Ibu e Ayah).
- **Parole cercate**: i titoli usano «cara mengekspor chat WhatsApp», «cara mencari pesan lama WhatsApp», «cara membuka chat WhatsApp»: giusti. Non avevo volumi di ricerca, solo i titoli delle pagine indonesiane che escono; lì ricorrono «pesan» e «chat», «berdasarkan tanggal», «ekspor» e «export».

## Dubbi

- **Le voci vere di WhatsApp in indonesiano**: la guida si contraddice e non ho potuto vedere l'app. Si verifica in un minuto su un iPhone: Impostazioni → App → WhatsApp → Lingua → Bahasa Indonesia, poi si apre una chat e si tocca il nome. Se l'app scrive «Chat terbatas», va cambiata dappertutto.
- **Dewi nel file d'esempio**: nelle chat vetrina Dewi è l'amica e nel gruppo Keluarga non scrive (ci sono Ibu, Ayah, Bayu e Putri). Il glossario la vuole lì; «Putri» sarebbe coerente con le catture.
- **«cara export chat WA»**: è probabile che molti scrivano «export» e «WA». Il sito segue l'etichetta di WhatsApp, «Ekspor chat»; con un dato di ricerca si potrebbe aggiungere «(export)» a una descrizione.

## Esiti degli altri testi

Dove c'è un numero, il resto del testo va bene e l'osservazione riguarda solo il pezzo citato sopra.

### Elementi comuni, menu e piè di pagina (`id.ts`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| close.title | Cerca nel contenuto delle tue vecchie chat su iPhone | ok |
| close.line | Gratis per iPhone e iPad, in 10 lingue. Creato da Luca Rubin, sviluppatore indipendente, sull'App Store dal 2014 | ok |
| common.download, get, getApp | Scarica dall'App Store · Scarica gratis (senza «Whatool», per stare nella barra) · Scarica Whatool | ok |
| common.proof | Gratis sull'App Store · iPhone e iPad · Le chat restano sul tuo dispositivo | ok |
| common.scan, qrAlt | Scansiona con la fotocamera di iPhone o iPad · Codice QR di Whatool sull'App Store | ok |
| common.skip, quick, breadcrumb | Vai direttamente al contenuto · Azioni rapide · Percorso di navigazione | ok |
| common.store (label, name, free, devices) | Whatool sull'App Store: «Whatool: cari chat», di Luca Rubin, gratis · iPhone e iPad · 10 lingue. Il nome è quello della scheda dello store | ok |
| nav.label, menu, guide, faq, support | Principale, Menu, Guida, FAQ, Supporto | ok |
| nav.cards[0] | Esportare una chat su iPhone · Tocca il nome, poi «Ekspor chat» | ok |
| nav.cards[1] | Aprire una chat esportata · Dal foglio di condivisione o dall'app File | ok |
| nav.cards[2].title | Cerca dentro una chat | ok (riga: n. 38) |
| footer.langs, speaks, choose | Dieci lingue di Whatool · Lingue dell'app · Lingua del sito | ok |
| footer.lede | Leggi le chat WhatsApp e LINE esportate e cercane i messaggi, su iPhone e iPad | ok |
| footer.guide, links | Guida: Esportare su iPhone, Aprire un file esportato, Cercare dentro una chat, Unire chat | ok |
| footer.help, faq, support, news | Aiuto, FAQ, Supporto, Novità | ok |
| footer.legalTitle, privacy, legal | Legale, Privacy, Informazioni legali | ok |
| footer.trademarks | WhatsApp e LINE sono marchi dei rispettivi proprietari; Whatool non è affiliato a nessuno dei due | ok |

### Home (`home`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo.title | Whatool \| Apri le chat WhatsApp esportate su iPhone e iPad (61 caratteri) | ok |
| seo.desc | Apri chat WhatsApp esportate su iPhone e iPad, cerca per parola, mittente o data. Gratis, senza account, funziona offline, le chat restano sul dispositivo (158) | ok (gusto: n. 39) |
| seo.ogDesc | Apri le chat che esporti da WhatsApp e cerca per parola, mittente o data | ok |
| close | Cerca nel contenuto delle tue vecchie chat su iPhone · Gratis sull'App Store. Prova prima la chat d'esempio, poi metti dentro le tue. Creato da Luca Rubin… dal 2014 | ok |
| os | iOS 16.0 o più recente | ok |
| h1 | Cerca nel contenuto delle chat WhatsApp esportate, direttamente su iPhone | ok (gusto: n. 40) |
| lead | Apri il file creato da WhatsApp quando esporti una chat… Senza account, senza caricare nulla, e si usa offline | n. 4 |
| how | Guarda come esportare una chat | ok |
| art | Whatool in modalità scura su tre iPhone: davanti la ricerca «pantai» in tutte le chat, risultati in arancione; accanto la lista con Keluarga appena importata e la chat Keluarga aperta | ok |
| steps.h2, label | Da WhatsApp a Whatool in tre passi · I tre passi, ognuno con la parte dello schermo dove si fa | ok |
| steps.list[0] | Esporta la chat: in WhatsApp apri la chat, tocca il nome, poi «Ekspor chat». Scegli «Tanpa media» perché il file sia piccolo e con i soli messaggi. Alt: foglio di condivisione con Whatool e Impor ke Whatool fra le azioni | ok |
| steps.list[1] | Invia a Whatool: dopo aver installato Whatool, tocca «Impor ke Whatool». Whatool importa la chat in automatico. Alt: la lista, Keluarga sotto Chat Masuk, pronta da aprire | ok |
| steps.list[2] | Cerca il messaggio: scrivi una parola, scegli un mittente o fissa un intervallo di date. Whatool evidenzia ogni risultato. Alt: «pantai» in Keluarga, quattro messaggi trovati | ok |
| privacy.h2, link | Le tue chat restano salvate su iPhone · Leggi i dettagli sulla privacy | ok |
| privacy.p | Whatool legge e conserva i tuoi messaggi su iPhone o iPad e non ne invia nessuno a un server. Non serve un account, e le chat si aprono anche senza connessione, in aereo o all'estero | ok |
| privacy.art | La chat Keluarga aperta, con i messaggi del file esportato letti sul telefono | ok |
| search.h2, more | Cerca per parola, mittente e data · Cerca in una chat, o in tutte insieme | ok |
| search.p | Combina i filtri per trovare ogni messaggio di Ibu nel 2024 che nomina [pantai]. Apri direttamente il giorno che cerchi, senza scorrere anni di messaggi | ok |
| search.art | Pannello Filter aperto: Ibu scelta sotto Orang, gli anni sotto Periode | ok |
| keep.h2 | Una copia più duratura del tuo telefono | n. 5 |
| keep.p | …Esporta le chat prima di cambiare telefono e conserva i file nell'app File o in iCloud Drive. Whatool li apre su qualunque iPhone o iPad, anni dopo | n. 6 |
| keep.alt | Quattro chat esportate nell'app File: Keluarga, Lisbon 2026, Ibu e Futsal Kamis, ognuna uno zip con data e dimensione | ok |
| merge.h2 | MERGE unisce più chat in una sola linea del tempo | ok |
| merge.p | Un viaggio pianificato nel gruppo, in una chat a parte… si legge come una chat sola, in ordine. Ogni messaggio conserva mittente e ora scritti nel file | n. 7 |
| merge.art, video | Keluarga e Lisbon 2026 spuntate nella lista, accanto alla registrazione delle due lette insieme · Registrazione: due chat scelte con MERGE, poi lette in una linea del tempo | ok |
| faq.h2, all | Domande su Whatool · Vedi tutte le domande | ok |
| faq.list[0] | Le mie chat restano private? Sì. Whatool le legge e le conserva sul tuo iPhone o iPad e non ne invia il contenuto a nessun server | ok |
| faq.list[1] | Posso provarlo prima di esportare una chat? Sì. Apri la chat d'esempio nell'app e prova subito a cercarvi | ok |
| faq.list[2] | Posso aprire una chat esportata anni fa? Sì. Apre gli .zip di oggi e i .txt più vecchi, dal foglio di condivisione, dall'app File o da iCloud Drive | ok |
| faq.list[3] | Whatool è fatto da WhatsApp? No. App indipendente di Luca Rubin, sull'App Store dal 2014, non affiliata a WhatsApp | ok |

### FAQ (`faq`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo | FAQ: chat WhatsApp esportate su iPhone e iPad (61) · Risposte brevi: dove stanno le chat, come importarle, come funziona la ricerca, come ripristinare gli acquisti (156) | ok |
| h1 | Domande sulle chat WhatsApp esportate su iPhone | ok (gusto: n. 41) |
| lead, art | Whatool apre le chat che esporti perché tu possa cercarvi messaggi. Sotto, risposte brevi, con un link alla guida se la spiegazione è più lunga · La chat Keluarga aperta, in modalità scura | ok |
| app.h2, app.list[0] | L'app · Che cosa fa Whatool? Apre le chat esportate da WhatsApp o LINE, da leggere e in cui cercare. Link: Come aprire una chat esportata | n. 8 (gusto: n. 42) |
| app.list[1] | Posso cercare in tutte le chat insieme? Sì. In una o in tutte, per parola, mittente o intervallo di date, combinando i filtri. Apri un giorno preciso senza scorrere. Link: Come cercare messaggi nelle chat WhatsApp | ok |
| app.list[2] | A che cosa serve MERGE? Unisce più chat in una linea del tempo, in ordine; ogni messaggio conserva mittente e ora. Link: Come unire chat WhatsApp | ok |
| app.list[3] | Whatool è fatto da WhatsApp? No. App indipendente di Luca Rubin. Apre i file esportati da WhatsApp e LINE, e non è affiliata a nessuno dei due | ok |
| app.list[4] | Su quali dispositivi gira? iPhone e iPad con iOS 16 o più recente | ok (gusto: n. 43) |
| app.list[5] | In quali lingue è disponibile? Le dieci lingue, tutte presenti | ok |
| privacy.h2, alt | Privacy · Una chat aperta con la ricerca «pantai» | ok |
| privacy.list[0] | Le mie chat escono dal telefono? No. Whatool le importa, legge e conserva sul dispositivo, e non ne invia nessuna a un server | ok |
| privacy.list[1] | Mi serve un account? No. Nessun account né accesso, e le chat si aprono senza connessione | ok (gusto: n. 44) |
| privacy.list[2] | La versione gratuita mostra pubblicità? Sì, con Google AdMob. Gli annunci non hanno mai accesso alle chat, che restano sul dispositivo. Un acquisto li toglie e, se la tua regione richiede il consenso, puoi cambiare la scelta in Pengaturan → «Opsi privasi» | ok |
| import.h2 | Importare una chat WhatsApp | ok |
| import.list[0] | Come metto una chat in Whatool? Prima installa Whatool. In WhatsApp tocca il nome, «Ekspor chat» e «Tanpa media» se chiesto. Poi «Impor ke Whatool»; se non c'è, «Edit Tindakan…» e aggiungi. Whatool importa da solo | ok |
| import.list[1] | Posso aprire un file esportato già salvato? Sì. Un file già nell'app File o in iCloud Drive si apre come uno condiviso da WhatsApp | ok |
| import.list[2] | La copia della chat resta dopo averla cancellata in WhatsApp? Sì. Il file è una copia separata: cancellare la chat non lo cambia. Conservalo nell'app File o in iCloud Drive | ok |
| import.list[3] | Perché «Ekspor chat» non c'è? … Finché è attivo, nessuno può esportare. In un gruppo lo disattiva un admin dal suo telefono principale; in una chat a due, tu o l'altro | n. 9 |
| import.list[4] | Posso vedere foto e messaggi vocali? No… Perciò, quando esporti, scegli «Tanpa media» | n. 10 |
| import.list[5] | Whatool apre il mio backup su iCloud? No. Apre le chat che esporti, una alla volta. Il backup non cambia | ok |
| purchases.h2, alt | Versione gratuita e acquisti · La lista con Keluarga appena importata in cima | ok |
| purchases.list[0] | Whatool è gratis? Sì. Si scarica gratis e conserva fino a 3 chat gratis. Gli acquisti facoltativi tolgono la pubblicità, fanno spazio a più chat e tolgono il limite di MERGE | ok |
| purchases.list[1] | Posso provarlo prima di esportare? Sì. Tocca «Coba dengan chat contoh» e cerca subito. Puoi cancellarla quando vuoi | ok |
| purchases.list[2] | Come ripristino gli acquisti su un iPhone nuovo? Pengaturan, «Fitur tambahan», «Pulihkan»… | n. 11 |

### Supporto (`support`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo | Supporto: aiuto per le chat WhatsApp esportate (61) · Aiuto per Whatool: guide da provare prima, come segnalare un problema, come ripristinare gli acquisti (142) | ok |
| h1, lead | Supporto di Whatool per le chat WhatsApp esportate · Quasi tutte le domande hanno già risposta nella guida o nelle FAQ. Se la tua non ce l'ha, mandaci un'email | ok |
| toReport, toRestore, art | Segnala un problema · Ripristina gli acquisti · La pagina Bantuan dell'app in modalità scura | ok |
| try | Comincia dalla guida e dalle FAQ · Come esportare una chat: tocca il nome, poi «Ekspor chat» · Se una chat esportata non si apre: per esempio se «Ekspor chat» non c'è o Whatool non legge il file · FAQ: privacy, importazione, versione gratuita, acquisti | ok |
| report.h2, lead | Segnala un problema · Dall'app: tocca Pengaturan, poi «Laporkan masalah». L'email che si apre contiene già le versioni di iOS e dell'app | ok (gusto: n. 45) |
| report.write | Puoi anche scrivere a […]. Dicci: | n. 13 |
| report.list, art | Versione dell'app, in Pengaturan → «Versi» · modello e versione di iOS · che cosa hai fatto e che cosa è successo invece · Alt: Rekomendasikan Whatool, Situs web resmi, Laporkan masalah, Versi | ok |
| restore.h2, p | Ripristina i tuoi acquisti · Su un iPhone o iPad nuovo, o dopo aver reinstallato: Pengaturan nell'app, «Fitur tambahan», «Pulihkan»… | n. 12 |
| restore.art | Impostazioni con Fitur tambahan in alto, e dentro il pulsante per ripristinare gli acquisti | ok |

### Privacy (`privacy`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo.title, h1 | Le tue chat restano sul tuo dispositivo | n. 17, 18 |
| seo.desc | Whatool legge e conserva le tue chat WhatsApp su iPhone o iPad e non ne invia nessuna a un server. Che cosa raccoglie l'app, e le tue scelte (156) | ok |
| close | Leggi le chat esportate e cercane i messaggi su iPhone e iPad · Le tue chat non vengono mai inviate a un server | ok |
| lead, policy, art | Whatool legge e conserva i messaggi sul dispositivo e non ne invia nessuno a un server. Non serve un account · Informativa completa · Una chat aperta con la ricerca «pantai» | ok |
| app.list[0] | Le chat che esporti: … I tuoi messaggi non vengono inviati a nessuno, compreso lo sviluppatore | ok (gusto: n. 46) |
| app.list[1] | Pubblicità e statistiche: annunci con Google AdMob… L'etichetta dell'App Store elenca che cosa raccolgono i due: identificatori, posizione approssimativa e dati pubblicitari. Le chat non ne fanno parte | ok (gusto: n. 47) |
| app.list[2] | Le tue scelte sulla pubblicità: un acquisto la toglie. Se la tua regione richiede il consenso, lo cambi in Pengaturan → «Opsi privasi» | ok |
| app.h2, link, alt | L'app · Leggi l'informativa completa dell'app · Quattro chat esportate nell'app File | ok |
| site.h2, lead | Il sito di Whatool · Non mette cookie e non usa strumenti di analisi, quindi non c'è il banner | ok |
| site.p, art | Ospitato da GitHub, che registra e conserva gli indirizzi IP per sicurezza. I pulsanti portano nome e posizione della pagina, così Apple mostra allo sviluppatore quanti download vengono da ognuno. Il link non contiene nulla su di te · Il sito su iPhone, prima schermata | ok |

### Note legali (`legal`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo.title, ogTitle | Informazioni legali | ok |
| seo.desc, lead, h2 | Marchi, licenza e crediti | n. 2, 3 |
| h1 | Informazioni legali dell'app di chat Whatool | ok (gusto: n. 48) |
| art | La lista delle chat di Whatool su iPhone, in modalità scura | ok |
| trademarks.h3, p | Marchi di WhatsApp, LINE e Apple · Marchi dei rispettivi proprietari… | n. 19 |
| trademarks.apple | Apple, il logo Apple, App Store, iPhone e iPad sono marchi di Apple Inc., registrati negli USA e in altri Paesi | ok |
| trademarks.own | Possiedi un marchio citato nel sito e trovi un problema?… | n. 14 |
| license | Il codice del sito è rilasciato con Licenza MIT. Testi, immagini e marchio Whatool non sono compresi: tutti i diritti riservati. [Il sorgente è su GitHub.] | ok |
| maker, fonts | Chi ha creato Whatool: Whatool e il sito sono di Luca Rubin, sviluppatore indipendente. Contatto · Font: Manrope e JetBrains Mono, con SIL Open Font License | ok |

### Indice della guida e parti fisse degli articoli (`guide`, `article`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo.title, ogTitle, h1 | Guida alle chat WhatsApp esportate su iPhone (55 con «Whatool \|») | ok |
| seo.desc | Passo per passo: esporta una chat WhatsApp o LINE su iPhone, aprila in Whatool, poi cerca per parola, mittente o data, con i nomi dei menu di WhatsApp (160) | ok (gusto: n. 49) |
| lead, start | Come esportare una chat da WhatsApp, aprirla su iPhone o iPad e trovare il messaggio che ti serve · Comincia dall'esportazione | ok |
| art | La pagina Bantuan dell'app, con i cinque passi; accanto, il foglio di condivisione con Impor ke Whatool | ok |
| out, read, help | Esporta chat WhatsApp e LINE · Leggi le chat e cerca messaggi · Aiuto e risoluzione dei problemi | ok |
| cards.export, line | Come esportare una chat WhatsApp su iPhone: tocca il nome, «Ekspor chat», scegli la destinazione · Come esportare una chat LINE: salvala come file che Whatool apre | ok |
| cards.open, search | Come aprire una chat esportata: dal foglio di condivisione o da un file nell'app File · Come cercare messaggi in una chat: per parola, mittente o data, in una o in tutte | ok |
| cards.old, merge | Come cercare vecchi messaggi: nelle chat esportate, apri un giorno preciso senza scorrere anni · Come unire chat: più chat in una linea del tempo, in ordine | ok |
| cards.purchases, help | Come ripristinare gli acquisti su un iPhone o iPad nuovo · Se una chat esportata non si apre: che cosa controllare | ok |
| video, importAlt | Registrazione: ricerca in Keluarga, risultati evidenziati · Impor ke Whatool: il file, 17 KB, e il pulsante freccia | ok |
| article.onPage, related, proof | In questa pagina · Guide correlate · Gratis sull'App Store · la chat resta sul tuo dispositivo | ok |
| article.who.label, group | Chi può attivare o disattivare Obrolan terbatas: in un gruppo, un admin; a due, entrambi · In un gruppo: chiedi a un admin di disattivare «Obrolan terbatas», poi esporta di nuovo | ok |
| article.who.two | In una chat a due: tocca il nome, poi «Obrolan terbatas», e disattiva | ok (gusto: n. 50) |
| article.file.label, name, kind | Il file Keluarga aperto come testo semplice: una riga per messaggio, con data, ora, mittente e testo · WhatsApp Chat - Keluarga.zip · Archivio ZIP | ok |
| article.file.lines | Ibu: Chi viene in spiaggia domenica? Faccio i panini · Ayah: Vengo, porto io le sedie · Ibu: Porta l'ombrellone grande · Bayu: Porto il pallone · Dewi: Partiamo alle 10, la macchina è già piena | ok (Dewi: vedi Dubbi) |

### Articolo `export.mdx`

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| title, h1 | Come esportare una chat WhatsApp su iPhone (49) | ok |
| description | Tocca il nome, poi «Ekspor chat». I passi su iPhone, con o senza media, che cosa contiene il .zip, e la soluzione se l'opzione non c'è (145) | ok |
| lead | Apri la chat, tocca il nome in alto, scorri in basso e tocca «Ekspor chat». Scegli se includere i media, poi la destinazione | ok |
| install, jump, label | Vuoi leggerla e cercarvi su iPhone? [Installa prima Whatool], e comparirà «Impor ke Whatool» · Vedi i cinque passi · La pagina Bantuan e Impor ke Whatool | ok |
| related, close | Aprire una chat esportata, cercare vecchi messaggi · Leggi la chat esportata e cercane i messaggi. Gratis, la chat resta sul tuo dispositivo | n. 32 (voce «search») |
| passi 1-3 | Apri WhatsApp e la chat da conservare, singola o di gruppo · Tocca il nome in alto · Scorri e tocca «Ekspor chat» | ok |
| passo 4 | Se ci sono foto o video: «Dengan semua media», «Dengan media terpilih…» o «Tanpa media». La terza fa un file piccolo con i messaggi; le altre allegano i media e il file è molto più grande. Per Whatool scegli «Tanpa media»: serve solo il testo | ok |
| passo 5 | Si apre il foglio di condivisione. Scegli la destinazione: Pesan, Simpan ke File, Catatan, Mail o un'app come Whatool | ok (gusto: n. 51) |
| Scheda, Figura | Aperto nell'app File è un solo lungo testo. Whatool lo ritrasforma in una chat comoda da leggere e vi cerca. Installalo, tocca «Impor ke Whatool» al passo 5; se manca, «Edit Tindakan…». File già salvato? Condividilo dall'app File allo stesso modo | ok |
| Isi file ekspor | WhatsApp crea un .zip col nome della chat. Dentro, un testo con i messaggi, mittente e ora, e i media se inclusi. I messaggi da vedere una volta non si esportano. Il file è una copia: cancellare la chat non lo cambia | ok |
| Ekspor atau cadangan | Il backup ripristina le chat in WhatsApp quando cambi o perdi il telefono. L'esportazione è il testo di una chat: WhatsApp non la reimporta, ma puoi conservarla, aprirla e cercarvi | ok (gusto: n. 52) |
| Jika “Ekspor chat” tidak ada | … Finché è attivo, nessuno può esportare. In un gruppo lo attiva o disattiva un admin; a due, tu o l'altro | n. 20 |

### Articolo `line.mdx`

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| title, h1 | Come esportare una chat LINE su iPhone (45) | ok |
| description | Salva una chat LINE come file di testo: apri il menu, entra nelle impostazioni, esporta la cronologia… | n. 34 |
| lead | Apri la chat in LINE, tocca l'icona del menu in alto, entra nelle impostazioni, tocca l'opzione che esporta la cronologia. LINE la salva come testo e scegli dove mandarla. Nessuna voce di LINE fra virgolette | ok |
| install, jump, label | Installa prima Whatool, e «Impor ke Whatool» compare al passo 4 · Vedi i quattro passi · Ricerca «pantai» in una chat esportata | ok |
| related, close | Aprire una chat esportata, esportare una chat WhatsApp · Leggi la tua chat LINE e cercane i messaggi. Gratis | n. 33 (voce «search») |
| passi 1-4 | Apri LINE e la chat · Tocca il menu in alto, apri le impostazioni · Tocca l'opzione che esporta la cronologia; il nome può cambiare con la lingua di LINE · Scegli la destinazione. Stessi passi su iPhone e iPad. La nota sulla lingua c'è anche nelle altre traduzioni | ok |
| Scheda | Tocca «Impor ke Whatool», poi la freccia. Se non si vede, «Edit Tindakan…». Se chiede «Dari app mana?», tocca «Pilih», poi LINE. Il testo torna una chat | ok |
| Isi file ekspor | LINE salva solo i messaggi che si vedono nella chat quando la esporti | ok |
| Ekspor atau cadangan | LINE non può ripristinare da questo file. È una copia da conservare, leggere e consultare. Per cambiare telefono usa il backup di LINE | ok |

### Articolo `open.mdx`

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| title, h1 | Come aprire una chat WhatsApp esportata su iPhone (60) | ok |
| description | Apri il .zip o .txt esportato da WhatsApp e rileggilo come chat. Dal foglio di condivisione o da un file nell'app File (149) | ok |
| lead | Installa Whatool, condividi il .zip, tocca «Impor ke Whatool»… Non c'è nulla da estrarre, e la chat resta sul dispositivo | n. 25 |
| jump, label, related, close | Vedi i sei passi · La lista con Keluarga pronta; accanto i .zip nell'app File · Esportare, se non si apre · Apri le chat che esporti | n. 32 (voce «search») |
| passi 1-3 | Installa Whatool · Nell'app File trova il file, il nome comincia con «WhatsApp Chat» · Tienilo premuto, poi «Bagikan» | ok |
| passi 4-6 | Tocca «Impor ke Whatool», o «Edit Tindakan…» per aggiungerla · Tocca la freccia, Whatool si apre e importa da solo · Quando compare «Siap», tocca la chat. La prima volta chiede chi sei: tocca il tuo nome, e i tuoi messaggi vanno a destra | ok |
| Scheda, Figura | Dentro il .zip c'è un lungo testo, i messaggi in fila. Whatool li mostra di nuovo con fumetti, nomi e date, poi vi cerca | ok |
| Buka langsung dari WhatsApp | … Esporta in WhatsApp e tocca «Impor ke Whatool» appena compare il foglio. Tutti i passi nell'articolo sull'esportazione | n. 1 |
| File yang bisa dibuka | Il .zip di oggi, con o senza media: mostra il testo, senza foto e video · I .txt di una volta · I testi di LINE… Per leggere una chat in Whatool, esportala | n. 26 |
| Jika Whatool bertanya “Dari app mana?” | Whatool riconosce il file dall'inizio del nome. Se è diverso, per esempio perché rinominato, tocca «Pilih» e indica l'app di origine | ok |

### Articolo `search.mdx`

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| title | Cerca chat WhatsApp: parola, mittente o data (58) | ok |
| h1, description, lead | Come cercare in una chat WhatsApp per parola, mittente o data · Esporta la chat, aprila in Whatool, scrivi una parola… | n. 27, 28, 29 |
| install, jump, label, related | Installa prima Whatool · Vedi come cercare · Ricerca «pantai» in Keluarga, accanto Filter con persone e anni · Vecchi messaggi, aprire, unire | ok |
| close | Cerca fra anni di messaggi · Per parola, mittente o data. Gratis | n. 30 |
| passi | Esporta e apri · Tocca il campo di ricerca sotto il nome della chat, scrivi, tocca Cari · Evidenzia in arancione e porta al risultato più recente. Frecce per i più vecchi o più nuovi, «Hanya hasil» per nascondere gli altri messaggi | ok |
| Cari berdasarkan pengirim | Tocca Filter, il cerchio con tre righe accanto al campo. Sotto «Orang» scegli uno o più nomi, poi «Selesai». Nei gruppi grandi «Semua orang» apre l'elenco intero. Campo vuoto per leggere tutto ciò che hanno scritto | ok |
| Cari berdasarkan tanggal | Sotto «Periode» tocca un anno, o imposta «Dari» e «Hingga» nel calendario. Un punto segna i giorni con messaggi. Per un giorno solo, la stessa data in entrambi. Poi «Selesai» | ok |
| Padukan ketiganya | Scrivi «pantai», scegli Ibu, tocca 2024: vedi ogni messaggio di Ibu di quell'anno con quella parola. I filtri si tolgono uno per uno | ok |
| Scheda | … Non hai ancora un file? Tocca «Coba dengan chat contoh» e comincia subito a cercare | n. 31 |
| Yang bisa dilakukan WhatsApp sendiri | WhatsApp cerca una parola e ti porta a una data che scegli. Per vedere solo una persona, un anno intero o il periodo fra due date, apri la chat in Whatool | ok |
| Cari di semua chat sekaligus | Non sai in quale chat fosse? Usa il campo sopra la lista. Whatool cerca in tutte le chat importate e raggruppa per chat. Alt: 6 messaggi | ok |
| Tips mencari | Più parole: tutte, in qualunque ordine · Frase esatta: fra virgolette · Parte di parola: «foto» trova «fotonya» (esempio giusto in indonesiano) · Accenti e maiuscole: «cafe» trova «Café» | ok |

### Articolo `old.mdx`

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| title, h1 | Come cercare vecchi messaggi WhatsApp su iPhone (52) | ok |
| description | Trova messaggi di anni fa… e conserva la chat per dopo | n. 35 |
| lead | Non devi scorrere anni di messaggi. Esporta, apri in Whatool, tocca l'anno che ricordi: si vedono solo i messaggi di quell'anno | ok |
| install, jump, label, related, close | Installa prima Whatool · Vedi come cercarli · «pantai» in tutte le chat, accanto Filter con un pulsante per anno · Trova il messaggio che ricordi | n. 32 (voce «search») |
| Langsung ke waktu yang Anda ingat | Esporta e apri · Tocca Filter · Sotto «Periode» tocca l'anno, poi «Selesai»: mostra solo quell'anno e apre l'ultimo messaggio. Scorri in su per i precedenti | ok (gusto: n. 54) |
| Baca pesan pertama di sebuah chat | Il calendario comincia dal giorno del primo messaggio. Scegli quel giorno in «Dari» e in «Hingga», poi «Selesai»: sei ai primi messaggi | ok |
| Jika Anda hanya ingat satu kata | Scrivila nel campo: un luogo, un soprannome, un ristorante. Bastano poche lettere. Se non sai in quale chat, cerca in tutte insieme | ok |
| Scheda | Anni di messaggi, una ricerca · Whatool apre le chat esportate e trova il giorno, la persona o la parola che ricordi | ok |
| Simpan chat sebelum hilang | È una copia della chat com'era quel giorno, e non cambia se svuoti la chat in WhatsApp. Esporta ora le chat importanti e conservale in iCloud Drive: si aprono anni dopo, anche su un iPhone nuovo | ok |
| Pesan yang sudah dihapus | Se hai esportato prima della cancellazione, apri il file e cerca: forse c'è ancora. Se è stato cancellato prima, il file non lo contiene e Whatool non può recuperarlo | ok |

### Articolo `merge.mdx`

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| title, h1, description | Come unire chat WhatsApp su iPhone (52) · Metti due chat su una linea del tempo e leggi ogni messaggio in ordine. Come funziona MERGE, passo per passo (159) | ok |
| lead | Esporta le due chat, aprile in Whatool, tocca «Gabungkan dengan Percakapan Lain». Le leggi in una linea del tempo, nell'ordine d'invio. In WhatsApp non cambia nulla | ok |
| install, jump, label, related, close | Installa prima Whatool · Vedi i cinque passi · Due chat unite, accanto la lista dove le scegli · Leggi le tue chat in una linea del tempo | n. 32 (voce «search») |
| passi 1-5 | Esporta e importa ogni chat · Aprile una volta e di' chi sei · In una, tocca «…» in alto, poi «Gabungkan dengan Percakapan Lain» · Tocca l'altra, poi «Selesai» · Avvisa che può volerci qualche minuto: «OKE» | ok |
| dopo i passi | In alto c'è scritto «MODE MERGE». Tornando alla lista le due chat sono di nuovo separate, e puoi riunirle quando vuoi | ok |
| Kapan penggabungan berguna | Chi ha cambiato numero: la vecchia e la nuova, lette come una · Un viaggio: il gruppo e i messaggi privati · Un evento di famiglia: i messaggi di Ibu a tutti e quelli a te | ok |
| Scheda | Leggi due chat come una · Whatool unisce le chat esportate e cerca in tutte insieme | ok |
| Cari di chat yang digabungkan | Ogni messaggio conserva mittente e ora. Cerca per parola, mittente o data, come nelle altre chat | ok |

### Articolo `purchases.mdx`

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| title, h1, description | Come togliere la pubblicità e ripristinare gli acquisti (55) · Togli la pubblicità con un solo acquisto, fai spazio a più chat, o ripristina su un dispositivo nuovo (155) | ok |
| lead | Apri Pengaturan in Whatool e tocca «Hapus iklan». Già comprato? Gli acquisti tornano aprendo Whatool con lo stesso Apple Account | ok |
| jump, label, related, close | Ripristina i tuoi acquisti · Impostazioni con Fitur tambahan in alto e Iklan dihapus · Cerca nel contenuto delle tue vecchie chat | n. 32 (voce «search») |
| Hapus iklan | Pengaturan, «Hapus iklan» · Controlla il prezzo, nella tua valuta, e conferma. Banner e annunci a tutto schermo spariscono. Si paga una volta sola. Nessun prezzo scritto | ok |
| Yang bisa Anda beli | Whatool si usa gratis. Ogni acquisto si paga una volta, senza abbonamento: togliere la pubblicità · tenere quante chat vuoi (la gratuita ne contiene 3) · unire più di due chat, fino a 5 o quante vuoi · tutto in un acquisto | ok |
| Batas tercapai | … La chat d'esempio conta come una. Togli il limite, o cancella una chat, e quella in attesa si importa da sola · … la versione gratuita ne unisce due alla volta | n. 36, 37 |
| Pulihkan pembelian Anda | Dopo un cambio di iPhone, un iPad in più o una reinstallazione, gli acquisti di solito tornano da soli. Se no: controlla l'Apple Account dell'App Store · Pengaturan, «Fitur tambahan» · «Pulihkan», senza pagare di nuovo | ok |
| Tidak ada pembelian yang dapat dipulihkan | Prima controlla se ciò che hai comprato funziona già: il messaggio è lo stesso con gli acquisti attivi. Se no, forse hai comprato con un altro Apple Account: accedi con quello e tocca di nuovo «Pulihkan» | ok |
| Masih ada yang kurang? | Scrivi a […] e dicci quale acquisto non è tornato | n. 16 |

### Articolo `help.mdx`

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| title, h1, description | La chat WhatsApp esportata non si apre? Controlla questo (64) · Se una chat WhatsApp esportata non si apre · Si apre come testo, «Impor ke Whatool» manca, o il file non è importato: che cosa vuol dire e come risolvere (142) | ok |
| lead | Controlla due cose: che il file sia il .zip creato da WhatsApp, e che «Impor ke Whatool» sia attivo. Se non è quello, cerca qui sotto il problema che hai | ok |
| jump, index | Trova i tuoi problemi | n. 22, 23 |
| label, related, close | Impor ke Whatool col file e la freccia; accanto il foglio · Aprire, esportare · Apri le chat che esporti | n. 32 (voce «search») |
| File terbuka sebagai teks biasa | WhatsApp esporta proprio così: un testo dentro un .zip. Installa Whatool, tieni premuto il .zip nell'app File, «Bagikan», poi «Impor ke Whatool» | ok |
| Scheda | Leggi il file esportato come chat · Whatool lo ritrasforma in una chat da leggere e consultare | ok |
| “Impor ke Whatool” tidak ada di lembar berbagi | Assicurati che Whatool sia installato, e condividi un file alla volta. Poi «Edit Tindakan…» e aggiungi «Impor ke Whatool» | ok |
| “Ekspor chat” tidak ada di WhatsApp | … In un gruppo lo disattiva un admin; a due, tu o l'altro. Link all'articolo | n. 21 |
| “Dari app mana?” | Whatool non capisce dal nome del file da quale app venga la chat… | ok (gusto: n. 53) |
| “Tidak diimpor” | Non ha potuto leggere il file come chat. Usalo com'è: modificato altrove può non leggersi più. Se hai ancora la chat, riesportala con «Tanpa media» | ok |
| “Diimpor sebagian” | … Puoi aprirli e cercarvi. Se manca qualcosa, riesporta e importa il file nuovo: arriva come chat nuova, poi cancelli la prima | n. 24 |
| “Batas tercapai” | Se compare importando, non c'è ancora posto per un'altra chat. Link: Come fare spazio a più chat | ok |
| Foto dan video tidak muncul | Whatool mostra il testo. Foto, video e vocali restano nel file | ok |
| Impor berjalan lama | Importa una chat alla volta, le altre aspettano. Con foto e video il file è molto più grande: scegli «Tanpa media» | ok |
| Masih belum teratasi? | Pengaturan, «Laporkan masalah»: l'email ha già le versioni… Dicci che cosa vedi e che cosa stavi facendo, senza il contenuto della chat | n. 15 |

### Indirizzi (`SLUGS.id`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| panduan, pertanyaan-umum, dukungan, privasi, informasi-hukum | guida, domande frequenti, supporto, privacy, informazioni legali | ok |
| export, line, open | esporta-chat-whatsapp-iphone, esporta-chat-line, apri-chat-whatsapp-esportata | ok |
| search | cerca-in-chat-whatsapp | ok (gusto: n. 55) |
| old, merge, purchases, help | cerca-vecchi-messaggi-whatsapp, unisci-chat-whatsapp, togli-pubblicità-e-ripristina-acquisti, risoluzione-problemi | ok |

## Decisioni (19-12-2026)

Applicate tutte le 55 osservazioni. Dubbio sui nomi: nel file d'esempio «Dewi» è diventata «Putri», chi usa il telefono nella chat vetrina; era un errore del glossario, corretto anche in tedesco (Lena) e in francese (Camille). Sulle voci di WhatsApp si segue il consiglio del revisore: «Obrolan terbatas» ovunque, l'altra forma una volta sola nell'articolo dell'esportazione.

## Catture in indonesiano (22-12-2026, whatool-swift#553)

Un revisore indipendente ha confrontato i testi con le catture indonesiane della 3.0. Applicato: la riga del file d'esempio dice «Ibu bawa roti isi», come il messaggio nelle catture. Respinti: «Pulihkan pembelian» al posto di «Pulihkan» (i testi seguono la 2.5 sullo Store, si cambia con la 3.0: #56); «Beri nilai Whatool di App Store» nella descrizione della segnalazione, che il testo inglese approvato non ha.
