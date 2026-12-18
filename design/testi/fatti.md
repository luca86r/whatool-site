# Scheda dei fatti e voce

Passo 2 del percorso (#22), issue #20. Ogni testo del sito si scrive **solo** da questi fatti; ciò che qui non c'è, nei testi non si afferma. Ogni riga dice da dove viene. Aggiornata il 06-12-2026.

## Fatti

| Campo | Fatto | Fonte |
|---|---|---|
| Che cos'è | Un'app che apre le chat esportate da WhatsApp (e LINE) e le rende leggibili e cercabili | descrizione App Store (`whatool-swift/fastlane/metadata/en-US/description.txt`) |
| Nome sullo store (en) | «Whatool: Saved Chat Search», sottotitolo «Your WhatsApp backup» | `name.txt`, `subtitle.txt` |
| Per chi | Chi ha un iPhone o un iPad e vuole rileggere o ritrovare qualcosa in una chat WhatsApp | descrizione App Store |
| Dispositivi | iPhone e iPad; sullo store oggi richiede **iOS 16.0** o successivo (il ramo di sviluppo è già a 17.0: il dato cambierà con la prossima versione) | API pubblica dell'App Store, 06-12-2026; `project.pbxproj` |
| Lingue dell'app | 10: inglese, italiano, spagnolo, tedesco, francese, indonesiano, portoghese, turco, vietnamita, arabo | API pubblica dell'App Store |
| Cosa apre | Il `.zip` che WhatsApp produce oggi (anche senza media), i `.txt` storici, gli export di LINE; un file già sul dispositivo si apre allo stesso modo | descrizione App Store; spec `parsing-chat` |
| Come ci arriva | In WhatsApp: nome della chat in alto → “Export chat” → “Without media” se chiede dei media → nel foglio di condivisione “Import to Whatool” (se manca: “Edit Actions…”) → pulsante freccia, e Whatool importa da sola | guida dell'app, `Base.lproj/Localizable.strings` (`HELP_PAGE_VIEW…STEP_1-5`), etichette verificate con il metodo dell'app |
| Ricerca | Per parola, per mittente, per intervallo di date; filtri combinabili; ricerca su tutte le chat o dentro una; salto al giorno | descrizione App Store; spec `ricerca-conversazioni`, `interfaccia-di-ricerca` |
| MERGE | Unisce più conversazioni in una sola linea del tempo; ogni messaggio tiene mittente e ora scritti nel file | descrizione App Store; spec `parsing-chat` («L'orario di un messaggio è quello scritto nel file») |
| Privacy | I messaggi sono letti e conservati sul dispositivo; nessuno viene inviato a un server; funziona senza connessione. **Attenzione:** l'app ha pubblicità (AdMob) e statistiche (Firebase), quindi la promessa riguarda **le chat**, non «nessun dato» | descrizione App Store; informativa iubenda 71611094 |
| Account | L'app **non chiede alcun account**: nel codice non c'è alcun framework di accesso (Firebase Auth, Sign in with Apple, Google Sign-In) | ricerca nel sorgente dell'app, 06-12-2026 |
| Pubblicità e chat | La versione gratuita mostra pubblicità (AdMob); l'etichetta privacy dell'App Store dichiara identificatori, posizione approssimativa e dati pubblicitari. Le chat non ne fanno parte, perché non lasciano il dispositivo | verbale `openspec/changes/archive/2026-09-03-etichette-privacy-e-raccolta-dati/` |
| Media | Whatool legge il **testo**: la guida dell'app fa scegliere “Without media” perché «Whatool only needs the text». Foto, video e note vocali non si vedono | guida dell'app, passo 3 |
| Backup di WhatsApp | Whatool **non** apre il backup di iCloud di WhatsApp: apre le chat esportate, una per volta. (Il sottotitolo dello store dice «Your WhatsApp backup» nel senso di «copia che conservi», non del backup tecnico) | descrizione App Store; spec `parsing-chat` |
| Prezzo | Gratis. Versione gratuita: **fino a 3 chat**, con pubblicità. Acquisti in-app: rimuovere la pubblicità, togliere il limite di chat, togliere il limite del MERGE (anche un pacchetto «sblocca tutto»). I prezzi non li scriviamo: li mostra l'App Store nella valuta di chi guarda | `WhatoolIAPHelper.h` (limite 3); spec `acquisti-in-app` |
| Chat di prova | Dentro l'app c'è «Try the sample chat»: si prova senza esportare nulla; occupa una delle 3 chat gratuite e si può cancellare | `EXPORT_GUIDE.TRY_SAMPLE`, `EXPORT_GUIDE.SAMPLE_NOTE` |
| Video nell'app | La guida dell'app ha un video di 1 minuto sull'export e brevi video su ricerca e MERGE | note di rilascio 2.5; `EXPORT_GUIDE.VIDEO` |
| Storia | Sull'App Store dal 2014 (id 818579485), ferma dal 2018 (1.18.1), rinnovata nel 2026: 2.0 a settembre, poi 2.1–2.5; la 2.5 è «Ready for Sale» dal 06-12-2026 | App Store Connect, versioni e invii in revisione, letti il 06-12-2026 |
| Versioni dalla 2.0 | 2.0 settembre 2026 · 2.1 settembre · 2.2 ottobre · 2.3 ottobre · 2.4 novembre (5 novembre negli Stati Uniti) · 2.5 dicembre. Il giorno esatto di uscita non è nei dati letti: si scrive il mese | App Store Connect (invio in revisione); API pubblica dell'App Store per la 2.4 |
| Note di rilascio | Il testo «What's New» in inglese di ogni versione, com'è pubblicato | App Store Connect, localizzazioni `en-US`, lette il 06-12-2026 |
| Ripristinare gli acquisti | Nell'app: Settings → “Additional features” → “Restore”. Gli acquisti tornano sullo stesso Apple Account; se non ce ne sono, l'app dice «There are no purchases to restore for this Apple Account.» | `Base.lproj/Localizable.strings` (`SETTINGS…IN_APP`, `IAP_VIEW_CONTROLLER.RESTORE_BUTTON`, `IAPHELPER.RESTORE_ALERT`), versione 2.5 |
| Segnalare un problema | Nell'app: Settings → “Bug report” apre un'email già indirizzata, con la versione di iOS e dell'app scritte in fondo | `SETTINGS…BUG_REPORT`, versione 2.5 |
| Preferenze sulla pubblicità | Nell'app: Settings → “Privacy options” riapre il modulo di consenso di Google per la pubblicità. La riga compare **solo dove la legge chiede il consenso** (`privacyOptionsRequirementStatus`), quindi non per tutti | `SETTINGS…PRIVACY_OPTIONS`, `WTConsent.m`, versione 2.5 |
| Versione dell'app | Nell'app: Settings → “Version” | `SETTINGS…ROW_TEXT_LABEL.VERSION`, versione 2.5 |
| Informativa dell'app | iubenda, `https://www.iubenda.com/privacy-policy/71611094` (è l'indirizzo privacy della scheda App Store) | `fastlane/metadata/en-US/privacy_url.txt` |
| Marchi Apple | Con il badge dell'App Store si citano Apple e il logo Apple. Per un sito fuori dagli Stati Uniti la riga è «… are trademarks of Apple Inc., registered in the U.S. and other countries.», senza simboli ™ o ®; «App Store» non si traduce | [Marketing Resources and Identity Guidelines](https://developer.apple.com/app-store/marketing/guidelines/), lette il 06-12-2026 |
| Licenza del sito | Il codice del repository del sito è MIT; testi, immagini e marchio sono «All rights reserved» | `LICENSE` del repository del sito |
| Autore | Luca Rubin, sviluppatore indipendente; supporto `whatool@lucarubin.com` | descrizione App Store |
| Dove stanno le Impostazioni | Nella 2.5, sullo store il 18-12-2026, sono la scheda “Settings” in basso; nella 3.0 saranno l'ingranaggio in “Your Chats”. Nei testi si scrive solo «open Settings» | `MainStoryboard.storyboard` della 2.5; `WTNewRootViewController.m` di `release/3.0` |
| Ricerca, nel dettaglio | Con il solo testo la chat resta intera, si parte dal risultato più recente, due frecce portano ai più vecchi e ai più recenti, “Only the results” nasconde il resto. Filters ha “People” (anche più di una) e “Period” (un pulsante per anno, oppure “From” e “To” in un calendario che segna i giorni con messaggi). Più parole: tutte, in qualunque ordine; fra virgolette la frase esatta; trova anche parti di parola; ignora maiuscole e accenti | spec `interfaccia-di-ricerca`, `ricerca-conversazioni` |
| Ricerca in tutte le chat | Il campo sopra la lista cerca in tutte le chat importate e raggruppa i risultati per chat | spec `interfaccia-di-ricerca`; cattura `cerca-tutte` |
| MERGE, i passi | Chat aperta → “…” → “Merge with Other Chats” → si toccano le chat → “Done”; l'app avvisa che può servire qualche minuto. La chat mostra “MERGE MODE”. L'unione non si salva: tornando alla lista le chat sono di nuovo separate. Ogni chat va aperta una volta prima, per dire chi si è: il lato dei messaggi dipende da quella risposta | `ConversationsSelectedTableViewController.m`, `ConversationDetailCustomSegue.m` |
| MERGE, limite gratuito | Due chat alla volta | `WhatoolIAPHelper.m`, `getMaxMergeableConversations` |
| Riconoscimento del file | Dal solo nome: `WhatsApp Chat: ….txt`, `WhatsApp Chat - ….zip`, `[LINE] ….txt`. Se il nome non dice da dove viene, la riga in “Incoming” chiede “Which app?” con “Choose” | spec `parsing-chat`, `percorso-critico-ui` |
| Dopo l'import | La chat compare in “Incoming” come “Ready” e si apre con un tocco; la prima volta l'app chiede “Who are you in …?” | `WTIncomingCell.m`, `ConversationViewController.m` |
| Ripristino, quando serve | Gli acquisti tornano da soli a ogni avvio con lo stesso Apple Account. “There are no purchases to restore…” compare anche quando gli acquisti sono già attivi | `IAPHelper.m`, `finishRestoreWithNewlyActivated:`; spec `acquisti-in-app` |
| Acquisti | Cinque, tutti non consumabili (una volta sola, nessun abbonamento): pubblicità, limite di chat, MERGE fino a 5, MERGE senza limite, tutto insieme. “Remove ads” ha anche una riga propria in Settings | `whatoolLocalStoreKit.storekit`, `SettingsViewController.m` |
| “Limit reached” | Compare alla quarta chat (la chat di prova conta). Togliendo il limite o cancellando una chat, quella in attesa si importa da sola | spec `acquisti-in-app` |
| Filtro per periodo | L'elenco si apre sull'ultimo messaggio del periodo; il calendario comincia dal primo giorno della chat | `ConversationDetailViewController.m`, `applyFilterChange`; spec `interfaccia-di-ricerca` |
| Esiti di un import | “Not imported” (nessun messaggio letto: non è un export, o il formato è sconosciuto); “Partly imported” (tiene i messaggi letti). Importa una chat alla volta | spec `percorso-critico-ui`; `Localizable.strings` |
| Rimuovere la pubblicità | Toglie il banner e gli annunci a tutto schermo; si paga una volta sola | `REMOVE_ADS_PAGE.message`, versione 2.5 |
| Concorrenti | Esistono altre app del genere sull'App Store (es. «WA Chat Export Viewer») e convertitori web in PDF | ricerca del 06-12-2026 |

### Valutazione App Store (letta il 06-12-2026)

API pubblica dell'App Store, per paese: Stati Uniti **4,3** (70 valutazioni), Messico 3,9 (196), India 4,0 (57), Arabia Saudita 4,7 (27), Spagna 3,8 (32), Italia 3,8 (24), Regno Unito 3,9 (15), Brasile 2,7 (10), altri paesi con meno di 15 valutazioni. Media ponderata su 13 paesi: **4,0 su 473 valutazioni**.

**Proposta: non mostrarla** al lancio. È reale ma non è un argomento (sotto la soglia di 4,5 a cui una valutazione convince), e varia per paese: chi arriva dal Brasile vedrebbe sullo store un numero diverso da quello del sito. Si riconsidera quando supera 4,5 in modo stabile.

### Fatti su WhatsApp usati negli articoli

| Fatto | Fonte |
|---|---|
| L'export è un `.zip` il cui nome comincia con `WhatsApp Chat - `, anche senza media | spec `parsing-chat` dell'app, misurato l'08-09-2026 |
| **Restricted chat** (sostituisce Advanced chat privacy, che resta attiva nelle chat dove era già accesa): se attiva, nessuno nella chat può esportarla; nei gruppi la attivano e la tolgono gli amministratori, nelle chat a due uno qualunque dei partecipanti («Anyone in the chat can turn this setting on or off»); si cambia solo dal telefono principale, dal nome della chat → “Restricted chat” | Help Center, [About restricted chat](https://faq.whatsapp.com/715385484388016/), letto il 06-12-2026; blog di WhatsApp, [Introducing Advanced Chat Privacy](https://blog.whatsapp.com/introducing-advanced-chat-privacy) (23-04-2025) |
| **Export su iPhone**: nome del contatto o del gruppo → “Export chat” → se ci sono media, “With all media”, “With selected media…” o “Without media” → destinazione (es. Message, Save to Files, Notes). Esce un file ZIP; i messaggi «visualizza una volta» non sono esportati; l'export non si reimporta in WhatsApp perché «it's a text file and not a backup file» | Help Center, [How to export your chat history](https://faq.whatsapp.com/en/android/23756533/?cms_platform=iphone), scheda iOS, letto il 06-12-2026 |
| L'export è un file indipendente: cancellare la chat in WhatsApp dopo l'export non lo tocca | natura del file: una copia salvata altrove |
| Il backup (iCloud o spazio cloud di WhatsApp) serve a ripristinare la cronologia dentro WhatsApp quando si perde o si cambia telefono | Help Center, [Back Up or Restore Your Chats](https://faq.whatsapp.com/1144861179456352/) e [How to back up your chat history](https://faq.whatsapp.com/481135090640375/?cms_platform=iphone), letti il 06-12-2026 |
| **Export di LINE**: icona del menu in alto nella chat → “Settings” → “Export chat history” → si sceglie come inviare il file. Stessi passi sul dispositivo principale e, come secondario, su iPad. Salva «only the messages that currently appear in the chat»; da questo file LINE non ripristina la cronologia | LINE Help Center, [Backing up chats as text files](https://help.line.me/line/smartphone/pc?lang=en&contentId=20007388), letto il 18-12-2026. Per ripristinare la cronologia in LINE, la stessa pagina rimanda al backup e al trasferimento di LINE. La pagina non dice se il file contiene foto, né se ci sono limiti: non si afferma |
| **Dentro WhatsApp su iPhone** si cerca una parola, e una funzione a parte porta la chat alla data che si sceglie. Non è una ricerca per data: non mostra i soli messaggi di un giorno o di un periodo | Verifica di Luca, 18-12-2026. Le etichette non sono verificate: si descrive la funzione senza citarle |
| Limiti sul numero di messaggi esportati (si legge 40.000 senza media, 10.000 con media) | **Non verificato** da fonte ufficiale: non si cita |

## Cosa non si afferma

- Altre piattaforme: il sito parla solo di iPhone e iPad (`docs/percorso.md`).
- Esportazione in PDF, recupero di messaggi cancellati, Viber.
- «Nessun dato raccolto»: l'app ha pubblicità e statistiche. Si dice che **le chat** restano sul dispositivo.
- Numeri di utenti, download, recensioni o citazioni.
- Prezzi degli acquisti.

## Voce

```
Registro: il prodotto come protagonista (copy-registers.md 11), con una mossa del tecnico-asciutto (2): le etichette vere dell'interfaccia sul testo, “Export chat”, “Import to Whatool”
Coppie: preciso ma non freddo; sicuro ma non gridato; caldo solo nella sezione sui ricordi
Persona: "you" per chi legge; Whatool soggetto delle frasi sulle funzioni; "we" solo nel supporto
Frasi: per lo più 8–16 parole; una lunga per sezione, dove spiega
Umorismo: nessuno
Parole di casa: "chat" (mai "conversation" nei titoli), "export", "search", "MERGE" in maiuscolo come nell'app
Mai: parole-virtù su noi stessi, giochi sul nome, file di numeri, superlativi senza prova
```
