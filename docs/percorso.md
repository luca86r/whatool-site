# Percorso del sito di Whatool

Questo file dice **come** si lavora al sito: l'approccio deciso con Luca e i principi che valgono per ogni passo. **Cosa** c'è da fare, e a che punto siamo, sta nelle issue: la traccia è la #22, fissata in cima alle issue, con i passi come sotto-issue in ordine.

Si rilegge prima di cominciare ogni passo. Quando una decisione cambia l'approccio, si aggiorna qui, con la data e l'issue in cui è stata presa.

## Lo scopo

Il sito esiste per **portare download dell'app** e, in secondo luogo, per ospitare le risorse che l'app richiede (privacy, supporto, guida, FAQ, novità). Ogni scelta di design si misura su quanto aiuta chi arriva a capire l'app e a scaricarla.

## La sequenza (decisa il 06-12-2026)

Un passo comincia solo quando Luca ha approvato il precedente.

1. **Struttura** (#19): sitemap, modelli di pagina, percorsi di conversione.
2. **Testi** (#20): in inglese, home e un articolo della guida, prima della grafica.
3. **Tre impianti grafici** (#5): home + articolo, sulla tavola; Luca sceglie.
4. **Estensione** (#21): l'impianto scelto su tutti i modelli di pagina.
5. **Implementazione** (#4 e seguenti): Astro porta un design già approvato, non lo inventa.

Le parti tecniche (DNS, Analytics, SEO) si fanno nella fase di implementazione.

## Principi di conversione

- **L'ingresso principale è la guida, non la home.** Chi cerca su Google come esportare o ritrovare una chat WhatsApp atterra su un articolo: ogni articolo è una pagina di conversione, con l'invito all'app nel testo e la barra fissa su iPhone.
- **Un percorso per dispositivo.**
  - iPhone e iPad: un tocco all'App Store (Smart App Banner, barra fissa).
  - Computer: badge + QR code.
- **La privacy è l'argomento più forte** e sta in alto: le chat restano sul dispositivo, niente server, funziona offline.
- **Si misura tutto.** Ogni link all'App Store porta un token di campagna `ct` per posizione (#9), ogni clic un evento GA4 (#7).
- **Solo iPhone e iPad.** L'app è per iOS e il sito parla di quel contesto: nessun riferimento ad Android (decisione del 06-12-2026).
- **Niente di inventato.** Nessuna recensione, cifra o testimonianza falsa. La valutazione App Store si usa solo se reale, letta con lo strumento in `whatool/pm/tools`.

## Regole dei testi (decisa il 06-12-2026)

Senza revisione i testi escono di qualità bassa. Perciò **ogni testo destinato al sito passa da una revisione di marketing prima di essere proposto a Luca**: home, guida, FAQ, novità, titoli e descrizioni per i motori di ricerca, pulsanti.

- **Il revisore è indipendente**: un agente distinto da chi ha scritto il testo, che riceve il testo, questo file (scopo, principi di conversione, regole) e la scheda dei fatti, e non la conversazione in cui il testo è nato.
- **Il suo mandato è la conversione**: chiarezza della proposta nei primi secondi, rilevanza per chi arriva da una ricerca, forza dell'invito all'app, credibilità, coerenza della voce. Segnala anche ciò che manca, non solo ciò che c'è di sbagliato.
- **Ogni correzione si verifica prima di accoglierla**: se il revisore afferma un fatto sull'app, su WhatsApp o sul mercato, si controlla alla fonte. Un revisore può avere torto, e lo si è misurato nelle traduzioni dell'app.
- **A Luca arriva il testo rivisto**, con l'elenco delle osservazioni del revisore: accolte, respinte e perché.
- Si aggiunge il controllo automatico `copy-lint` della skill taste, che non sostituisce la revisione.

## Regole del design

- **Skill taste** (`taste-skill:design-taste-frontend`), tipo di pagina *software*, con il suo gate superato a ogni larghezza.
- **Palette dell'app**, non estratta a sorte: verde brand `#46c832` (chiaro) / `#26701c` (scuro), evidenziazione `#ff8000` / `#ff9f0a`, bolle e superfici dal prototipo `whatool-swift/design/prototipo/prototipo-whatool.html`.
- **Interfaccia vera dell'app**, come HTML vivo ricavato dal prototipo, e screenshot reali da `whatool-swift/fastlane/screenshots`. Mai un'interfaccia generica.
- **Niente logo né colori di WhatsApp**: si nomina, non si imita.
- **Le scelte visive si mostrano affiancate sulla tavola**, desktop e mobile, e sceglie Luca. Non si chiedono a parole.
- I mockup sono **in inglese**; le lingue di lancio le decide #3.

## Dove stanno le cose

| Cosa | Dove |
|---|---|
| Struttura approvata | `design/struttura.md` |
| Testi approvati | `design/testi/` |
| Impianti grafici | `design/impianti/` |
| Tavola di confronto | artifact privato di Luca (indirizzo nella #5) |
| Il sito | da #4 in poi |
