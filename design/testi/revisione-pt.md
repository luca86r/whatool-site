# Revisione della traduzione in portoghese del Brasile (#3)

Traduzione buona: naturale, coerente con l'app, senza forme europee, e tutte le etichette fra virgolette esistono nei testi dell'app, di iOS 26.5 o nella guida di WhatsApp.
32 osservazioni: 1 errore (una domanda della FAQ che promette l'impossibile), 22 da migliorare, 9 di gusto. Lo spazio è stimato dalla lunghezza dei testi: le foto delle pagine portoghesi restano da guardare.

## Osservazioni

| N. | File e chiave | Testo attuale | Retrotraduzione | Problema | Gravità | Correzione proposta |
|---|---|---|---|---|---|---|
| 1 | `pt.ts` · faq.import.list[2].q | Posso guardar uma conversa depois de apagá-la no WhatsApp? | Posso salvare una chat dopo averla cancellata in WhatsApp? | «guardar» qui si legge «mettere da parte, salvare»: la domanda diventa se si può salvare una chat già cancellata, e la risposta «Sim» promette una cosa impossibile. L’inglese chiede se la copia resta. | errore | Posso manter uma conversa mesmo depois de apagá-la no WhatsApp? |
| 2 | `pt.ts` · footer.legalTitle | legalTitle: 'Legal' | Legale / «Forte!» | Da solo, in Brasile «Legal» è prima di tutto «bello, forte»: come titolo di colonna è un calco dall’inglese. | da migliorare | legalTitle: 'Informações legais' |
| 3 | `pt.ts` · nav.cards[1].line | Pelo menu de compartilhamento ou app Arquivos | Dal menu di condivisione o app File | Manca la preposizione davanti al secondo elemento: la frase zoppica. | da migliorare | Pelo menu de compartilhamento ou pelo app Arquivos |
| 4 | `pt.ts` · home.seo.desc | Abra conversas exportadas do WhatsApp no iPhone e no iPad e busque por palavra, remetente ou data. Grátis, sem conta, offline, e elas ficam no seu aparelho. | Apri chat esportate di WhatsApp su iPhone e iPad e cerca per parola, mittente o data. Gratis, senza account, offline, ed esse restano sul tuo dispositivo | «elas» è lontano da «conversas»: non si capisce che cosa resta sul dispositivo, ed è l’argomento più forte. La nuova descrizione è di 160 caratteri. | da migliorare | Abra conversas exportadas do WhatsApp no iPhone e iPad e busque por palavra, remetente ou data. Grátis, sem conta e offline: as conversas ficam no seu aparelho. |
| 5 | `pt.ts` · home.lead | Não pede conta, não faz upload e funciona offline. | Non chiede account, non fa upload e funziona offline | Manca il soggetto (nella frase prima è «você»), e «pedir a conta» in Brasile è chiedere il conto. La forma nominale dice lo stesso dell’inglese ed è più netta. | da migliorare | Sem conta, sem upload, e funciona offline. |
| 6 | `pt.ts` · faq.privacy.list[2].a | remove os anúncios e, onde a sua região exige consentimento para anúncios, você pode alterá-lo em Ajustes | toglie gli annunci e, dove la tua regione esige il consenso per gli annunci, puoi cambiarlo in Ajustes | «onde a sua região exige» è il calco di «where your region asks»: in portoghese la regione non sta «dove». | da migliorare | remove os anúncios e, se a sua região exige consentimento para anúncios, você pode alterá-lo em Ajustes |
| 7 | `pt.ts` · privacy.app.list[2].p | Onde a sua região exige consentimento para anúncios, você pode alterá-lo | Dove la tua regione esige il consenso per gli annunci, puoi cambiarlo | Come sopra. | da migliorare | Se a sua região exige consentimento para anúncios, você pode alterá-lo |
| 8 | `pt.ts` · faq.import.list[4].a | O Whatool lê o texto das suas mensagens, e por isso “Sem mídia” é a exportação certa a escolher. | Whatool legge il testo dei tuoi messaggi, e perciò «Sem mídia» è l’esportazione giusta da scegliere | «a exportação certa a escolher» è un calco di «the export to choose»: un brasiliano non lo direbbe. «só» chiarisce il No iniziale. | da migliorare | O Whatool lê só o texto das suas mensagens. Por isso, ao exportar, escolha “Sem mídia”. |
| 9 | `pt.ts` · faq.purchases.list[0].a | abrem espaço para mais conversas e ampliam o limite do MERGE. | fanno spazio a più chat e ampliano il limite del MERGE | L’inglese dice «lift», togliere: un acquisto toglie del tutto il limite (scheda dei fatti). «ampliam» promette meno. | da migliorare | abrem espaço para mais conversas e removem o limite do MERGE. |
| 10 | `pt.ts` · support.try.help.p | De “Exportar conversa” que não aparece a um arquivo que o Whatool não consegue ler. | Da «Exportar conversa» che non compare a un file che Whatool non riesce a leggere | «não aparece a um arquivo» si legge «non appare a un file»: la coppia de… a… si perde. | da migliorare | Desde a opção “Exportar conversa” que não aparece até um arquivo que o Whatool não consegue ler. |
| 11 | `pt.ts` · guide.cards.help[1] | O que verificar, de “Exportar conversa” que não aparece a um arquivo que o Whatool não consegue ler. | Che cosa controllare, da «Exportar conversa» che non compare a un file che Whatool non riesce a leggere | Come sopra. | da migliorare | O que verificar, desde a opção “Exportar conversa” que não aparece até um arquivo que o Whatool não consegue ler. |
| 12 | `pt.ts` · support.restore.p | vá em Ajustes no app, depois em “Recursos adicionais” e em “Restaurar”. | vai in Ajustes nell’app, poi in «Recursos adicionais» e in «Restaurar» | «vá em» è parlato, fuori registro; tutto il resto del sito dice «abra Ajustes». | da migliorare | abra Ajustes no app, depois “Recursos adicionais” e “Restaurar”. |
| 13 | `pt.ts` · privacy.app.list[1].p | e o app mede como é usado com o Google Firebase. | e l’app misura come viene usata con Google Firebase | Ambiguo: si legge «misura come la si usa insieme a Google Firebase». È una dichiarazione di privacy, deve essere univoca. | da migliorare | e o app usa o Google Firebase para medir como é usado. |
| 14 | `pt.ts` · article.who.group[1] | Peça a um admin para desativar Conversa restrita e exporte de novo | Chiedi a un admin di disattivare Conversa restrita ed esporta di nuovo | Manca l’articolo, che la guida di WhatsApp mette («ativar a Conversa restrita»). | da migliorare | Peça a um admin para desativar a Conversa restrita e exporte de novo |
| 15 | `pt.ts` · article.file.lines[0] | Mãe: Quem vai pra praia no domingo? Eu faço os sanduíches | Mamma: Chi va al mare domenica? Faccio io i panini | La chat vetrina dell’app in portoghese dice «Quem vem pra praia», che è anche il senso di «Who’s coming». | da migliorare | Mãe: Quem vem pra praia no domingo? Eu faço os sanduíches |
| 16 | `pt.ts` · article.file.lines[3] | Leo: Eu levo a bola | Leo: Porto io il pallone | Nella chat vetrina in portoghese il fratello è Lucas: Leo non esiste, e le catture mostreranno Lucas. | da migliorare | Lucas: Eu levo a bola |
| 17 | `pt.ts` · article.file.lines[4] | Anna: A gente sai às 10, o carro tá cheio | Anna: Partiamo alle 10, la macchina è piena | In Brasile il nome si scrive Ana, ed è Ana nella chat vetrina. | da migliorare | Ana: A gente sai às 10, o carro tá cheio |
| 18 | `pt.ts` · guide.seo.desc | Como exportar uma conversa do WhatsApp ou do LINE no iPhone, abrir no Whatool e buscar por palavra, remetente ou data. Passo a passo, com os nomes das opções. | Come esportare una chat di WhatsApp o di LINE su iPhone, aprirla in Whatool e cercare per parola, mittente o data. Passo passo, con i nomi delle opzioni | Si è perso «the labels WhatsApp shows»: «os nomes das opções» non dice di chi sono. | da migliorare | Exporte conversas do WhatsApp ou do LINE no iPhone, abra no Whatool e busque por palavra, remetente ou data. Passo a passo, com as opções que o WhatsApp mostra. |
| 19 | `export.mdx` · Scheda «Abra a exportação no Whatool» | Compartilhe do app Arquivos, do mesmo jeito. | Condividi dall’app File, allo stesso modo | Manca l’oggetto, e «compartilhar do app» si legge «condividere l’app»: si condivide «pelo app». | da migliorare | Compartilhe-o pelo app Arquivos, do mesmo jeito. |
| 20 | `merge.mdx` · titolo «Busque na conversa unida» | ## Busque na conversa unida | Cerca nella chat unita | «conversa unida» vuol dire «chat affiatata»; ovunque altrove, nell’app e sul sito, il verbo è «juntar», e l’etichetta della stessa pagina dice «conversas juntas». | da migliorare | ## Busque nas conversas juntas |
| 21 | `merge.mdx` · ultimo paragrafo | Busque na conversa unida por palavra, remetente ou data, como em qualquer outra. | Cerca nella chat unita per parola, mittente o data, come in qualunque altra | Come sopra. | da migliorare | Busque nas conversas juntas por palavra, remetente ou data, como em qualquer outra conversa. |
| 22 | `open.mdx` · title | title: "Whatool \| Como abrir conversa exportada do WhatsApp no iPhone" | Come aprire chat esportata di WhatsApp su iPhone | Manca l’articolo, che l’h1 e gli altri titoli «Como…» hanno; con «uma» sono 65 caratteri, dentro il limite. | da migliorare | title: "Whatool \| Como abrir uma conversa exportada do WhatsApp no iPhone" |
| 23 | `purchases.mdx` · «Restaure suas compras», passo 1 | Confira se você está na App Store com a Conta Apple usada na compra. | Controlla di essere nell’App Store con l’Apple Account usato nell’acquisto | «estar na App Store» si legge «avere aperto l’App Store»: si perde «signed in», che è il controllo da fare. | da migliorare | Confira se a Conta Apple em uso na App Store é a mesma da compra. |
| 24 | `pt.ts` · faq.purchases.list[2].a | As compras voltam na Conta Apple com que foram feitas; | Gli acquisti tornano nell’Apple Account con cui sono stati fatti | Corretto ma rigido. | gusto | As compras voltam com a mesma Conta Apple usada para fazê-las; |
| 25 | `pt.ts` · support.restore.p | Suas compras voltam na Conta Apple com que foram feitas. | I tuoi acquisti tornano nell’Apple Account con cui sono stati fatti | Come sopra. | gusto | Suas compras voltam com a mesma Conta Apple usada para fazê-las. |
| 26 | `pt.ts` · support.report.write | Você também pode escrever para [whatool@lucarubin.com]. Conte para nós: | Puoi anche scrivere a […]. Raccontaci: | Davanti a un elenco (versione, modello) «conte para nós» è troppo colloquiale. | gusto | Você também pode escrever para [whatool@lucarubin.com]. Informe: |
| 27 | `pt.ts` · privacy.app.list[0].p | Suas mensagens não vão para ninguém, nem para o desenvolvedor. | I tuoi messaggi non vanno a nessuno, neanche allo sviluppatore | Vicino all’inglese «go to no one»; il verbo «enviar» è quello del resto della pagina. | gusto | Suas mensagens não são enviadas a ninguém, nem mesmo ao desenvolvedor. |
| 28 | `pt.ts` · article.file.label | com a data, a hora, o remetente e as palavras | con la data, l’ora, il mittente e le parole | In portoghese di un messaggio si dice «o texto». | gusto | com a data, a hora, o remetente e o texto |
| 29 | `pt.ts` · guide.lead | Como tirar uma conversa do WhatsApp, abri-la no iPhone ou iPad | Come togliere una chat da WhatsApp, aprirla su iPhone o iPad | «tirar» può far pensare che la chat sparisca da WhatsApp; «exportar» è anche la parola cercata. | gusto | Como exportar uma conversa do WhatsApp, abri-la no iPhone ou iPad |
| 30 | `pt.ts` · home.privacy.p | Ele não pede conta, e suas conversas abrem | Non chiede account, e le tue chat si aprono | Forma più abituale in Brasile. | gusto | Não é preciso criar uma conta, e suas conversas abrem |
| 31 | `pt.ts` · guide.cards.merge[1] | Várias conversas em uma única linha do tempo, em ordem. | Varie chat su una sola linea del tempo, in ordine | «em ordem» può voler dire «a posto»; «cronológica» toglie il dubbio. | gusto | Várias conversas em uma única linha do tempo, em ordem cronológica. |
| 32 | `site.ts` · SLUGS.pt.articles.open | abrir-conversa-whatsapp-exportada | aprire-chat-whatsapp-esportata | L’ordine naturale, e quello cercato, è «conversa exportada do WhatsApp». Cambiarlo costa solo dopo la pubblicazione. | gusto | abrir-conversa-exportada-whatsapp |

Dopo la n. 20 cambia l'ancora del titolo in `merge.mdx`: nessun link la usa.

## Dubbi

- **«toque e segure»** (`open.mdx`, `help.mdx`): il glossario lo dà come termine di iOS, ma nei testi di iOS 26.5 «touch and hold» è quasi sempre «mantenha pressionado» («Mantenha qualquer foto pressionada»). «Toque e segure» è naturale e chiaro in Brasile: si può tenere, ma la fonte nel glossario è da correggere.
- **«menu de compartilhamento»**: viene dalla scheda dello store, non da iOS, che dice «Folha de Compartilhamento» o «Tela de Compartilhamento». È il termine più comprensibile: da tenere, con la fonte giusta.
- **«Pelada de quinta»**: in Brasile «pelada» è la partitella fra amici, ma vuol dire anche «nuda». Come nome di un gruppo è normalissimo, e viene dalle chat vetrina dell'app; l'alternativa neutra è «Futebol de quinta», da cambiare prima nell'app.
- **«FAQ»**: si capisce, ma in Brasile si cerca e si scrive di più «Perguntas frequentes», come già nell'indirizzo. Nel menu è più lungo: decide chi vede lo spazio.

## Esiti degli altri testi

### Elementi comuni, menu e piè di pagina (`pt.ts`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| close.title | Cerca nelle tue vecchie chat dall'iPhone | ok |
| close.line | Gratis per iPhone e iPad, in 10 lingue. Creato da Luca Rubin, sviluppatore indipendente, e sull'App Store dal 2014 | ok |
| common.download | Scarica dall'App Store | ok |
| common.get | Scarica gratis (senza «Whatool», per stare nella barra) | ok |
| common.getApp | Scarica Whatool | ok |
| common.proof | Gratis sull'App Store · iPhone e iPad · Le chat restano sul tuo dispositivo | ok |
| common.scan | Inquadra con la fotocamera dell'iPhone o iPad | ok |
| common.qrAlt | Codice QR di Whatool sull'App Store | ok |
| common.skip | Vai al contenuto | ok |
| common.quick | Azioni rapide | ok |
| common.breadcrumb | Percorso di navigazione | ok |
| common.store (label, name, free, devices) | Whatool sull'App Store: «Whatool: busca nas conversas», di Luca Rubin, gratis · iPhone e iPad · 10 lingue. Il nome è quello della scheda dello store | ok |
| nav.label, menu, guide, faq, support | Principale, Menu, Guida, FAQ, Supporto | ok |
| nav.cards[0] | Esportare una chat su iPhone · Tocca il nome e «Exportar conversa» | ok |
| nav.cards[1].title | Aprire una chat esportata | ok (riga: n. 3) |
| nav.cards[2] | Cercare in una chat · Per parola, mittente o data | ok |
| footer.langs, speaks, choose | Le dieci lingue di Whatool · Lingue dell'app · Lingua del sito | ok |
| footer.lede | Leggi e cerca nelle chat esportate di WhatsApp e LINE su iPhone e iPad | ok |
| footer.guide, links | Guida: Esportare su iPhone, Aprire un'esportazione, Cercare in una chat, Unire con MERGE | ok |
| footer.help, faq, support, news, privacy, legal | Aiuto, FAQ, Supporto, Novità, Privacy, Note legali | ok |
| footer.trademarks | WhatsApp e LINE sono marchi dei rispettivi proprietari; Whatool non è affiliato a loro | ok |

### Home (`home`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo.title | Whatool \| Apri le chat esportate di WhatsApp su iPhone e iPad (64 caratteri) | ok |
| seo.ogDesc | Apri le chat che esporti da WhatsApp e cerca per parola, mittente o data | ok |
| close | Cerca nelle tue vecchie chat dall'iPhone · Gratis sull'App Store per iPhone e iPad. Prova prima la chat d'esempio e poi porta le tue. Creato da Luca Rubin… dal 2014 | ok |
| os | iOS 16.0 o successivo | ok |
| h1 | Cerca nelle chat esportate di WhatsApp su iPhone | ok |
| lead, prima frase | Apri il file che WhatsApp crea quando esporti una chat e cerca in anni di messaggi per parola, mittente o data | ok (seconda frase: n. 5) |
| how | Guarda come esportare una chat | ok |
| art | Whatool in modalità scura su tre iPhone: davanti una ricerca di «praia» in tutte le chat con i risultati in arancione; accanto la lista con Família appena importata e la chat Família aperta | ok |
| steps.h2, label | Da WhatsApp a Whatool in tre passi · I tre passi, ognuno con la parte dello schermo in cui avviene | ok |
| steps.list[0] | Esporta la chat: in WhatsApp apri la chat, toccane il nome e poi «Exportar conversa». Scegli «Sem mídia» per un file piccolo, solo con i messaggi. Alt: il menu di condivisione per WhatsApp Chat - Família.zip, con Whatool e Importar no Whatool | ok |
| steps.list[1] | Invia a Whatool: con Whatool installato, tocca «Importar no Whatool» nel menu di condivisione. Whatool importa la chat da solo. Alt: la lista, Família in Chegando, pronta da aprire | ok |
| steps.list[2] | Fai la ricerca: scrivi una parola, scegli un mittente o definisci un intervallo di date. Whatool evidenzia ogni risultato. Alt: ricerca di «praia» in Família, quattro messaggi trovati | ok |
| privacy.h2, link, art | Le tue chat restano sul tuo iPhone · Vedi i dettagli sulla privacy · Whatool su iPhone, la chat Família aperta, letta sul dispositivo | ok |
| privacy.p | Whatool legge e conserva i tuoi messaggi sul tuo iPhone o iPad e non ne invia nessuno a un server. Non chiede account, e le chat si aprono anche senza connessione, in aereo o all'estero | ok (gusto: n. 30) |
| search.h2, more, art | Cerca per parola, mittente e data · Cerca in una chat o in tutte insieme · La schermata Filtros aperta, Mãe scelta in Pessoas e gli anni in Período | ok |
| search.p | Combina i filtri per trovare tutti i messaggi che tua madre ha inviato nel 2024 e che menzionano [praia]. Vai dritto a un giorno invece di scorrere anni di messaggi | ok |
| keep.h2, p, alt | Una copia che dura più del cellulare · La chat con qualcuno che manca, il gruppo di un viaggio. Esporta prima di cambiare cellulare, conserva i file in Arquivos o iCloud Drive, e Whatool li apre su qualunque iPhone o iPad, anni dopo · Quattro chat esportate: Família, Lisboa 2026, Mãe e Pelada de quinta | ok |
| merge.h2, p | MERGE unisce varie chat in una sola linea del tempo · Un viaggio combinato nel gruppo, in una chat a parte e con tua sorella si legge come una chat sola, in ordine. Ogni messaggio mantiene mittente e ora registrati nell'esportazione | ok |
| merge.art, video | Família e Lisboa 2026 spuntate nella lista, accanto alla registrazione delle due lette insieme · Registrazione: due chat scelte con MERGE e poi lette in una sola linea del tempo | ok |
| faq.h2, all | Domande su Whatool · Vedi tutte le domande | ok |
| faq.list[0] | La mia chat resta privata? Sì. Whatool la legge e la conserva sul tuo iPhone o iPad e non ne invia nulla a un server | ok |
| faq.list[1] | Posso provare prima di esportare qualcosa? Sì. Apri la chat d'esempio nell'app e fai subito una ricerca | ok |
| faq.list[2] | Posso aprire una chat esportata anni fa? Sì. Apre gli .zip di oggi e i .txt più vecchi, dal menu di condivisione, da Arquivos o da iCloud Drive | ok |
| faq.list[3] | Whatool è di WhatsApp? No. È un'app indipendente, creata da Luca Rubin, sull'App Store dal 2014, non affiliata a WhatsApp | ok |

### FAQ (`faq`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo | FAQ: chat esportate di WhatsApp su iPhone e iPad (64) · Risposte brevi su Whatool: dove stanno le chat, come importare da WhatsApp, come funziona la ricerca e come ripristinare gli acquisti (155) | ok |
| h1, lead, art | Domande sulle chat esportate di WhatsApp su iPhone · Whatool apre le chat che esporti e permette di cercarvi. Sotto, risposte brevi, con un link alla guida quando c'è altro da dire · La chat Família aperta, in modalità scura | ok |
| app.h2 | L'app | ok |
| app.list[0] | Che cosa fa Whatool? Apre le chat che esporti da WhatsApp o LINE e permette di leggerle e cercarvi. Link: Come aprire una chat esportata | ok |
| app.list[1] | Posso cercare in tutte le chat insieme? Sì. In una o in tutte, per parola, mittente o intervallo di date, e combina i filtri. Vai dritto a un giorno, senza scorrere. Link: Come cercare in una chat | ok |
| app.list[2] | Che cosa fa MERGE? Unisce varie chat in una sola linea del tempo, in ordine. Ogni messaggio mantiene mittente e ora. Link: Come unire chat | ok |
| app.list[3] | Whatool è di WhatsApp? No. App indipendente di Luca Rubin. Apre esportazioni di WhatsApp e LINE e non è affiliata a nessuno dei due | ok |
| app.list[4] | Su quali dispositivi funziona? iPhone e iPad con iOS 16 o successivo | ok |
| app.list[5] | In quali lingue è disponibile? Le dieci lingue, tutte presenti | ok |
| privacy.h2, alt | Privacy · Una chat aperta con una ricerca di «praia» | ok |
| privacy.list[0] | Le mie chat escono dal cellulare? No. Whatool le importa, legge e conserva sul dispositivo e non ne invia nessuna a un server | ok |
| privacy.list[1] | Mi serve un account? No. Non chiede account né login e apre le chat senza connessione | ok |
| privacy.list[2] | La versione gratuita mostra annunci? Sì, con Google AdMob. Gli annunci non hanno mai accesso alle chat. Un acquisto li toglie… Ajustes → «Opções de privacidade» | ok tranne n. 6 |
| import.h2 | Come importare una chat di WhatsApp | ok |
| import.list[0] | Come porto una chat in Whatool? Prima installa Whatool. In WhatsApp tocca il nome, «Exportar conversa» e, se lo chiede, «Sem mídia». Nel menu tocca «Importar no Whatool»; se non compare, «Editar Ações…» e aggiungila | ok |
| import.list[1] | Posso aprire un'esportazione salvata prima? Sì. Un file già in Arquivos o iCloud Drive si apre come uno condiviso da WhatsApp | ok |
| import.list[2].a | Sì. L'esportazione è una copia separata: cancellare la chat in WhatsApp non la cambia. Conservala in Arquivos o iCloud Drive e Whatool la apre su qualunque iPhone o iPad | ok (domanda: n. 1) |
| import.list[3] | Perché «Exportar conversa» non compare? Probabilmente la chat ha l'opzione Conversa restrita attiva, o la Privacidade avançada da conversa, che essa ha sostituito. Finché è attiva nessuno può esportarla. In un gruppo la disattiva un admin dal suo cellulare principale; in una chat a due, uno qualunque dei due. L'ancora funziona | ok |
| import.list[4].q | Posso vedere foto e audio? | ok (risposta: n. 8) |
| import.list[5] | Whatool apre il mio backup di WhatsApp su iCloud? No. Apre le chat che esporti, una alla volta. Il backup resta com'è | ok |
| purchases.h2, alt | La versione gratuita e gli acquisti · La lista con Família appena importata in cima | ok |
| purchases.list[0] | Whatool è gratis? Sì. Scaricarlo è gratis, e conserva fino a 3 chat senza costi. Gli acquisti facoltativi tolgono gli annunci, fanno spazio a più chat… | ok tranne n. 9 |
| purchases.list[1] | Posso provare prima di esportare? Sì. Tocca «Experimente a conversa de exemplo» e fai subito una ricerca. Puoi cancellarla quando vuoi | ok |
| purchases.list[2] | Come ripristino gli acquisti su un iPhone nuovo? Ajustes, «Recursos adicionais», «Restaurar»; se manca ancora qualcosa controlla quale Conta Apple stai usando | ok (gusto: n. 24) |

### Supporto (`support`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo | Supporto: aiuto con le chat esportate di WhatsApp (61) · Aiuto con Whatool: le guide da consultare prima, come segnalare un problema e ripristinare gli acquisti (130) · Supporto di Whatool | ok |
| h1, lead | Supporto di Whatool per le chat esportate di WhatsApp · La maggior parte delle domande ha già risposta nella guida o nelle FAQ. Se la tua no, scrivici | ok |
| toReport, toRestore, art | Segnalare un problema · Ripristinare gli acquisti · La pagina Ajuda di Whatool, in modalità scura | ok |
| try.h2, export, faq | Comincia dalla guida e dalle FAQ · Come esportare una chat: tocca il nome e poi «Exportar conversa» · FAQ di Whatool: privacy, importazione, versione gratuita e acquisti | ok |
| try.help.h3 | Quando una chat esportata non si apre | ok (testo: n. 10) |
| report.h2, lead | Segnala un problema · Il modo più rapido è dall'app: Ajustes e poi «Relatar um problema». L'email include già la versione di iOS e quella dell'app | ok |
| report.list, art | la versione dell'app, in Ajustes → «Versão» · il modello e la versione di iOS · che cosa hai fatto e che cosa è successo invece · Recomende o Whatool, Site oficial, Relatar um problema, Versão (voci dell'app) | ok |
| restore.h2, art | Ripristina i tuoi acquisti · Recursos adicionais in cima e il pulsante per ripristinare | ok |
| restore.p | Su un iPhone o iPad nuovo, o dopo aver reinstallato Whatool… Se manca ancora qualcosa, controlla quale Conta Apple stai usando | ok tranne n. 12 e 25 |

### Privacy (`privacy`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo | Privacy: le tue chat restano sul tuo dispositivo (59) · Whatool legge e conserva le tue chat e non ne invia nessuna a un server. Che cosa raccoglie l'app e quali sono le tue opzioni (151) | ok |
| close | Leggi e cerca nelle tue chat esportate su iPhone e iPad · Le tue chat non sono mai inviate a un server | ok |
| h1, lead, policy, art | Le tue chat restano sul tuo dispositivo · Whatool legge e conserva i messaggi… Non serve avere un account · Informativa sulla privacy completa · Una chat aperta con una ricerca di «praia» | ok |
| app.h2, list[0] | L'app · Le tue chat esportate: Whatool importa e legge le esportazioni e fa le ricerche sul dispositivo, e funziona senza connessione | ok (gusto: n. 27) |
| app.list[1] | Annunci e statistiche: la versione gratuita mostra annunci con Google AdMob… La sezione privacy sull'App Store elenca che cosa raccolgono: identificatori, posizione approssimativa e dati pubblicitari. Le tue chat non ne fanno parte | ok tranne n. 13 |
| app.list[2] | Le tue opzioni sugli annunci: un acquisto li toglie… Ajustes → «Opções de privacidade» | ok tranne n. 7 |
| app.link, alt | Leggi l'informativa completa dell'app · Quattro chat esportate in Arquivos | ok |
| site.h2, lead | Il sito di Whatool · Questo sito non usa cookie né strumenti di statistica, perciò non ha l'avviso sui cookie | ok |
| site.p, art | Il sito è ospitato su GitHub, che registra e conserva gli indirizzi IP dei visitatori per sicurezza. I pulsanti dell'App Store portano il nome della pagina e la posizione, perché Apple possa mostrare allo sviluppatore quanti download porta ciascuno. Il link non porta nulla su di te · Questo sito su iPhone, prima schermata | ok |

### Note legali (`legal`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| seo, h1, lead, art, h2 | Note legali · Marchi, licenza e crediti del sito di Whatool · Note legali di Whatool, l'app per le chat esportate · La lista delle chat in modalità scura | ok |
| trademarks | Marchi di WhatsApp, LINE e Apple · Sono marchi dei rispettivi proprietari; app indipendente, non affiliata, né approvata o sponsorizzata · Apple… marchi di Apple Inc., registrati negli USA e in altri Paesi · Sei titolare di un marchio citato e hai notato un problema? Scrivi e verificheremo | ok |
| license | Il codice è distribuito con la licenza MIT. Testi, immagini e marchio no: tutti i diritti riservati. Il codice sorgente è su GitHub | ok |
| maker, fonts | Chi fa Whatool: Luca Rubin, sviluppatore indipendente · Caratteri: Manrope e JetBrains Mono, SIL Open Font License | ok |

### Indice della guida e parti fisse degli articoli (`guide`, `article`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| guide.seo.title, ogTitle, h1 | Guida alle chat esportate di WhatsApp su iPhone (60) | ok |
| guide.start, art | Comincia dall'esportazione · La pagina Ajuda con l'esportazione in cinque passi; accanto, il menu di condivisione con Importar no Whatool | ok |
| guide.out, read, help | Esporta le tue chat di WhatsApp e LINE · Leggi e cerca nelle tue chat · Aiuto e soluzione dei problemi | ok |
| cards.export | Come esportare una chat su iPhone · Tocca il nome, poi «Exportar conversa», e scegli dove va il file | ok |
| cards.line | Come esportare una chat di LINE · Salvala in un file che Whatool apre | ok |
| cards.open | Come aprire una chat esportata · Dal menu di condivisione o da un file salvato in Arquivos | ok |
| cards.search | Come cercare in una chat · Per parola, mittente o data, in una chat o in tutte | ok |
| cards.old | Come trovare vecchi messaggi · In una chat esportata vai dritto a un giorno, invece di scorrere anni di messaggi | ok |
| cards.merge | Come unire chat di WhatsApp | ok (riga, gusto: n. 31) |
| cards.purchases | Come ripristinare gli acquisti · Recuperali su un iPhone o iPad nuovo | ok |
| cards.help, titolo | Quando una chat esportata non si apre | ok (riga: n. 11) |
| guide.video, importAlt | Registrazione: una ricerca in Família, risultati evidenziati · Importar no Whatool: il file WhatsApp Chat - Família.zip, 17 KB, e il pulsante con la freccia | ok |
| article.onPage, related, proof | In questa pagina · Guide collegate · Gratis sull'App Store · la chat resta sul tuo dispositivo | ok |
| article.who.label, group[0], two | Chi può attivare o disattivare Conversa restrita: in un gruppo un admin, in una chat a due uno qualunque dei due · In un gruppo · In una chat fra due persone: tocca il nome, poi Conversa restrita, e disattiva l'opzione | ok |
| article.file.name, kind | WhatsApp Chat - Família.zip · File ZIP | ok |
| article.file.lines[1], [2] | Papà: Ci sto, porto le sedie · Mamma: Porta l'ombrellone grande (registro familiare giusto: «Tô dentro», «guarda-sol») | ok |

### Articolo `export.mdx`

| Testo | Retrotraduzione | Esito |
|---|---|---|
| title, description, h1 | Come esportare una chat di WhatsApp su iPhone (58) · Tocca il nome e «Exportar conversa». I passi, con o senza media, che cosa c'è nello .zip e che fare se l'opzione non compare (150) | ok |
| lead, install, jump | Apri la chat, tocca il nome in alto, scorri giù e tocca «Exportar conversa». Scegli se includere i media e poi dove va il file · Vuoi leggerla e cercarvi? Installa prima Whatool… · Vedi i cinque passi | ok |
| label, related, close | La pagina Ajuda e Importar no Whatool · Aprire, Cercare, Trovare · Leggi e cerca nella tua chat esportata. Gratis, e la chat resta sul dispositivo | ok |
| Passi 1-5 | Apri WhatsApp e la chat · Tocca il nome in alto · Scorri giù, «Exportar conversa» · Se ci sono foto o video: «Com todas as mídias», «Com as mídias selecionadas…», «Sem mídia» (come nella guida di WhatsApp); per Whatool scegli «Sem mídia» · Si apre il menu: Mensagens, Salvar em Arquivos, Notas, Mail o un'app come Whatool | ok |
| Figura, Scheda | Passo 5, il menu di condivisione · Apri l'esportazione in Whatool: in Arquivos è un lungo file di testo; Whatool la ritrasforma in una chat facile da leggere e vi cerca. Installa e tocca «Importar no Whatool» al passo 5… | ok tranne n. 19 |
| O que vem na exportação | WhatsApp crea uno .zip con il nome della chat. Dentro, un file di testo con i messaggi, mittente e ora, e i media se inclusi. I messaggi di visualizzazione unica non si esportano. Il file è una copia: se poi cancelli la chat, resta com'è | ok |
| Exportação ou backup | Il backup ripristina le chat in WhatsApp quando cambi o perdi il cellulare. L'esportazione è un testo di una sola chat: WhatsApp non la reimporta, ma puoi conservarla, aprirla e cercarvi | ok |
| Quando “Exportar conversa” não aparece | Probabilmente Conversa restrita è attiva, chiamata Privacidade avançada da conversa nelle versioni precedenti. Nessuno può esportare. In un gruppo decide un admin, in due uno qualunque | ok |

### Articolo `line.mdx`

| Testo | Retrotraduzione | Esito |
|---|---|---|
| title, description, h1 | Come esportare una chat di LINE su iPhone (54) · Salvala come file di testo: dal menu della chat apri le impostazioni ed esporta la cronologia. Poi leggila e cerca in Whatool (160) | ok |
| lead, install, jump | Apri la chat in LINE, tocca l'icona del menu, entra nelle impostazioni e scegli l'opzione per esportare la cronologia; scegli dove inviare il file · Installa prima Whatool… passo 4 · Vedi i quattro passi. Nessuna voce di LINE fra virgolette | ok |
| label, related, close | Una ricerca di «praia» in una chat esportata · Aprire, Cercare, Esportare · Leggi e cerca nella tua chat di LINE | ok |
| Passi 1-4 | Come l'inglese. In più: «Il nome può cambiare secondo la lingua di LINE», aggiunta voluta, presente anche in spagnolo e italiano. I passi sono gli stessi su iPhone e iPad | ok |
| Scheda | Tocca «Importar no Whatool» e poi la freccia; se non compare, «Editar Ações…». Se chiede «De qual app?», tocca «Escolher» e poi LINE. Il file torna a essere una chat | ok |
| O que vem; Exportação ou backup | LINE salva solo i messaggi che compaiono nella chat in quel momento · LINE non ripristina da questo file: è una copia da conservare. Per un cellulare nuovo usa il backup di LINE | ok |

### Articolo `open.mdx`

| Testo | Retrotraduzione | Esito |
|---|---|---|
| description, h1 | Apri il file .zip o .txt che WhatsApp esporta e rileggi tutto come chat, dal menu di condivisione o da Arquivos (156) · Come aprire una chat esportata di WhatsApp su iPhone | ok (title: n. 22) |
| lead, jump | Installa Whatool, condividi lo .zip e tocca «Importar no Whatool». Rileggi l'esportazione come chat, con fumetti, mittenti e date. Non serve decomprimere nulla · Vedi i sei passi | ok |
| label, related, close | La lista con Família pronta; accanto, gli .zip in Arquivos · Cercare, Esportare, Quando non si apre · Apri la tua chat esportata | ok |
| Passi 1-6 | Installa · In Arquivos trova l'esportazione (comincia con «WhatsApp Chat») · Tocca e tieni premuto, «Compartilhar» · «Importar no Whatool» · Freccia: Whatool si apre e importa da solo · Quando compare «Pronta» toccala; la prima volta chiede chi sei | ok |
| Figura, Scheda | Passo 4 · Da file di testo a chat, di nuovo: Whatool restituisce ai messaggi fumetti, nomi e date, e poi cerca | ok |
| Abra direto do WhatsApp | Puoi saltare Arquivos: esporta e tocca «Importar no Whatool» appena compare il menu | ok |
| Quais arquivos abrem | Gli .zip di oggi, con o senza media (solo testo) · i .txt che WhatsApp creava prima · i file di testo di LINE. Il backup su iCloud è un'altra cosa | ok |
| De qual app? | Whatool riconosce l'esportazione dall'inizio del nome del file. Se comincia diversamente, tocca «Escolher» e seleziona l'app | ok |

### Articolo `search.mdx`

| Testo | Retrotraduzione | Esito |
|---|---|---|
| title, description, h1 | Cercare in una chat di WhatsApp per parola, nome o data (66) · Cerca per parola, mittente o data e combina i tre. Trova tutto ciò che una persona ha inviato in un anno o fra due giorni (159) · Come cercare in una chat… | ok |
| lead, install, jump, label, related, close | Esporta, apri in Whatool e scrivi una parola. Poi affina per mittente, anno o fra due date · Installa prima Whatool · Vedi come cercare · Ricerca di «praia» e Filtros · Trovare, Aprire, Unire · Cerca in anni di messaggi sul tuo iPhone | ok |
| Passi 1-3 | Esporta e apri · Tocca il campo sotto il nome, scrivi, tocca Buscar (è il tasto di iOS) · Evidenzia tutto in arancione e porta al più recente; frecce per i più vecchi o recenti; «Apenas os resultados» nasconde il resto | ok |
| Busque por remetente | Pulsante Filtros, il cerchio con tre linee. In «Pessoas» scegli uno o più nomi e tocca «OK». «Todas as pessoas» apre l'elenco. Campo vuoto: leggi tutto ciò che hanno scritto | ok |
| Busque por data, Figura | In «Período» tocca un anno o definisci «De» e «Até» nel calendario. Un punto segna i giorni con messaggi. Un solo giorno: stessa data. Poi «OK» | ok |
| Combine os filtros | «praia» + Mãe + 2024: tutti i messaggi con «praia» di tua madre in quell'anno. Ogni filtro si toglie da solo | ok |
| Scheda | Trovalo nella tua chat: cerca in anni di messaggi, anche senza connessione. Non hai esportato nulla? «Experimente a conversa de exemplo» | ok |
| O que o próprio WhatsApp faz | WhatsApp cerca una parola e ti porta a una data che scegli. Per una sola persona, un anno o un periodo, apri la chat in Whatool. Nessuna ricerca con calendario attribuita a WhatsApp | ok |
| Todas as conversas, Figura | Usa il campo sopra la lista: cerca in tutte le chat importate e raggruppa per chat · 6 messaggi | ok |
| Dicas de busca | Più parole, in qualunque ordine · Frase esatta fra virgolette · «aniver» trova «aniversário» · «cafe» trova «Café» | ok |

### Articolo `old.mdx`

| Testo | Retrotraduzione | Esito |
|---|---|---|
| title, description, h1 | Come trovare vecchi messaggi di WhatsApp su iPhone (64) · Trova un messaggio di anni fa senza scorrere. Vai dritto all'anno o al giorno, e conserva la chat (153) | ok |
| lead, install, jump, label, related, close | Non devi scorrere anni di messaggi: esporta, apri in Whatool e tocca l'anno che ricordi · Vedi come trovarli · Filtros con un pulsante per anno · Trova il messaggio che ricordi | ok |
| Vá direto à época, Figura | Esporta e apri · Filtros · In «Período» l'anno e poi «OK»: mostra solo quell'anno e apre sull'ultimo messaggio; scorri su per i precedenti. Se sai i giorni, «De» e «Até» | ok |
| Leia as primeiras mensagens | Il calendario comincia dal giorno del primo messaggio: sceglilo in «De» e in «Até», poi «OK» | ok |
| Quando só se lembra de uma palavra | Scrivila: un luogo, un soprannome, un ristorante. Bastano alcune lettere. Link a «cerca in tutte le chat» (ancora giusta) | ok |
| Scheda | Anni di messaggi, una sola ricerca: trova il giorno, la persona o la parola | ok |
| Guarde uma conversa | Conserva una chat prima che vada persa: è una copia di quel giorno, non cambia quando svuoti la chat. Esporta ora quelle importanti, tieni i file in iCloud Drive | ok |
| Mensagens apagadas | Se hai esportato prima della cancellazione, il messaggio può essere ancora lì. Se è stato cancellato prima, l'esportazione non lo contiene e Whatool non può recuperarlo | ok |

### Articolo `merge.mdx`

| Testo | Retrotraduzione | Esito |
|---|---|---|
| title, description, h1 | Come unire chat di WhatsApp su iPhone (53) · Unisci due chat in una linea del tempo e leggi tutti i messaggi in ordine. Come funziona MERGE (157) | ok |
| lead, install, jump, label, related, close | Esporta le due chat, aprile in Whatool e tocca «Juntar com Outras Conversas». In WhatsApp restano come sono · Vedi i cinque passi · Leggi le tue chat in una sola linea del tempo | ok |
| Passi 1-5 e nota | Esporta e importa · Apri ogni chat una volta e di' chi sei · «…» e «Juntar com Outras Conversas» · Tocca l'altra chat e «OK» · Avvisa che può volerci qualche minuto: «OK». In alto «MODO MERGE»; tornando alla lista sono di nuovo separate | ok |
| Quando vale a pena juntar | Chi ha cambiato numero · Un viaggio: il gruppo e i messaggi scambiati a parte · Un evento di famiglia: ciò che tua madre ha scritto a tutti e a te | ok |
| Scheda; ultimo paragrafo, prima frase | Leggi due chat come una sola: Whatool le riunisce e cerca in tutte insieme · Ogni messaggio mantiene mittente e ora | ok (il resto: n. 20 e 21) |

### Articolo `purchases.mdx`

| Testo | Retrotraduzione | Esito |
|---|---|---|
| title, description, h1 | Come rimuovere gli annunci e ripristinare gli acquisti (51) · Con un solo acquisto… fai spazio a più chat o recupera gli acquisti su un iPhone o iPad nuovo (150) | ok |
| lead, jump, label, related, close | Ajustes e «Remover anúncios». Già comprato? Tornano quando apri Whatool con la stessa Conta Apple · Ripristina i tuoi acquisti · Recursos adicionais e Anúncios removidos (voci dell'app) | ok |
| Remova os anúncios | Ajustes, «Remover anúncios» · Controlla il prezzo nella tua valuta e conferma. Spariscono il banner e gli annunci a tutto schermo. Paghi una volta sola. Nessun prezzo scritto | ok |
| O que você pode comprar | Usare Whatool è gratis. Ogni acquisto si paga una volta, senza abbonamento: rimuovi gli annunci · conserva quante chat vuoi (gratis 3) · unisci più di due chat, fino a 5 o quante vuoi · tutto in un solo acquisto | ok |
| Limite atingido | Importando: sei arrivato alle 3 chat gratuite, quella d'esempio conta. Togli il limite o cancella una chat, e quella in attesa si importa da sola. Unendo: più di due chat | ok |
| Restaure suas compras | Di solito tornano da soli. Passi 2 e 3: Ajustes, «Recursos adicionais», «Restaurar», non paghi di nuovo | ok (passo 1: n. 23) |
| “Não há compras para restaurar” | Vedi prima se ciò che hai comprato funziona già: il messaggio è lo stesso. Altrimenti hai comprato con un'altra Conta Apple: entra con quella e tocca di nuovo «Restaurar». È l'inizio del messaggio dell'app («… nesta Conta Apple»), come in inglese | ok |
| Ainda falta alguma coisa? | Scrivi e di' quale acquisto manca | ok |

### Articolo `help.mdx`

| Testo | Retrotraduzione | Esito |
|---|---|---|
| title, description, h1 | Chat esportata di WhatsApp non si apre? Che cosa controllare (66) · Si apre come testo, «Importar no Whatool» non compare o il file non è stato importato: che cosa significa e come risolvere (158) | ok |
| lead, jump, index, label, related, close | Controlla due cose: che il file sia lo .zip creato da WhatsApp e che «Importar no Whatool» sia attivo nel menu · Trova il tuo caso · Apri la tua chat esportata | ok |
| O arquivo abre como texto simples, Scheda | È così che WhatsApp esporta: un testo dentro uno .zip. Installa Whatool, tieni premuto lo .zip, «Compartilhar», «Importar no Whatool» · Leggi l'esportazione come una chat | ok |
| “Importar no Whatool” não aparece | Controlla che Whatool sia installato, condividi un file alla volta, poi «Editar Ações…» | ok |
| “Exportar conversa” não aparece | Conversa restrita attiva; in un gruppo la disattiva un admin, in due uno qualunque. Link con l'ancora giusta | ok |
| “De qual app?” | Dal nome Whatool non sa da quale app viene. «Escolher» e seleziona l'app | ok |
| “Não importada” | Non ha potuto leggere il file come chat. Usa il file com'è; se l'hai modificato forse non si legge più. Esporta di nuovo con «Sem mídia» | ok |
| “Importada em parte” | Ha tenuto i messaggi letti prima dell'errore o dell'interruzione. Se manca qualcosa esporta di nuovo: arriva come chat nuova e puoi cancellare la prima | ok |
| “Limite atingido” | Non c'è ancora spazio per un'altra. Link: Come fare spazio a più chat (ancora giusta) | ok |
| Fotos e vídeos; A importação demora | Whatool mostra il testo, il resto sta nel file esportato · Importa una chat alla volta; con foto e video il file è molto più grande, scegli «Sem mídia» | ok |
| Ainda com problemas? | Ajustes, «Relatar um problema»: l'email ha già le versioni. O scrivi; racconta che cosa vedi, e non includere la chat | ok |

### Indirizzi (`SLUGS.pt`)

| Chiave | Retrotraduzione | Esito |
|---|---|---|
| guia, perguntas-frequentes, suporte, privacidade, aviso-legal | guida, domande frequenti, supporto, privacy, note legali | ok |
| export, line, search, old, merge, purchases, help | esportare-chat-whatsapp-iphone, esportare-chat-line, cercare-in-chat-whatsapp, trovare-messaggi-vecchi-whatsapp, unire-chat-whatsapp, rimuovere-annunci-e-ripristinare-acquisti, soluzione-di-problemi | ok (open, gusto: n. 32) |

## Decisioni (19-12-2026)

Applicate tutte le 32 osservazioni. Dai dubbi: «tela de compartilhamento» e «mantenha pressionado», come iOS; «FAQ» resta nel menu per lo spazio; «Pelada de quinta» resta, perché è il nome della chat vetrina.

Testi accorciati dopo la revisione di design e ricontrollati da un revisore linguistico indipendente, con le sue tre correzioni:

| Dove | Testo | Retrotraduzione |
|---|---|---|
| Home, titolo | Pesquise no iPhone conversas exportadas do WhatsApp | Cerca su iPhone chat esportate da WhatsApp |
| FAQ, titolo | Perguntas sobre conversas exportadas do WhatsApp | Domande sulle chat esportate da WhatsApp |
| FAQ, link | Como exportar uma conversa do WhatsApp · Como abrir uma conversa exportada | Come esportare una chat WhatsApp · Come aprire una chat esportata |
| Guida, gruppo | Exporte conversas do WhatsApp e do LINE | Esporta chat da WhatsApp e LINE |
| Guida, cercare, titolo | Como buscar em uma conversa do WhatsApp no iPhone | Come cercare in una chat WhatsApp su iPhone |
| Supporto, scheda | Como exportar uma conversa · No WhatsApp, toque no nome e em “Exportar conversa”. | Come esportare una chat · In WhatsApp tocca il nome e «Esporta chat» |
| Piè di pagina | Buscar mensagens | Cercare messaggi |
| Privacy, link | Política de privacidade completa do app | Informativa privacy completa dell'app |
| Note legali, titolo | Aviso legal do app Whatool | Note legali dell'app Whatool |
