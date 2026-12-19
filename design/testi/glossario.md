# Glossario delle traduzioni (#3)

Le parole che il sito usa in ogni lingua, con la fonte. Regola (`docs/percorso.md`, «Lingue e traduzioni»): **un'etichetta senza fonte non si cita, si descrive l'azione**.

Fonti, lette il 19-12-2026:
- **WhatsApp**: la sua guida ufficiale per iPhone, `faq.whatsapp.com/1180414079177245` (export) e `/715385484388016` (chat con restrizioni), con `?cms_platform=iphone&locale=es_ES|es_LA|it_IT|pt_BR`.
- **iOS**: le tabelle dei testi di iOS 26.5 (foglio di condivisione, File, Impostazioni, Apple Account).
- **App**: i testi della versione 2.5 sull'App Store e la sua scheda.
- **LINE**: la sua guida esiste solo in inglese, giapponese, coreano, tailandese e cinese. Nelle nostre lingue le sue voci **si descrivono**, senza virgolette.

## Registro e forma

| | Spagnolo | Italiano | Portoghese (Brasile) |
|---|---|---|---|
| forma | «tú», neutro: uno solo per Spagna e America Latina | «tu» | «você» |
| virgolette | «» | «» | “” |
| la chat | chat (e conversación) | chat, femminile | conversa |
| il nome dell'app | Whatool, senza articolo | Whatool, senza articolo | o Whatool, no Whatool |
| indirizzi | `/es/` | `/it/` | `/pt/`, dichiarata `pt-BR` |

## WhatsApp

| Inglese | Spagnolo | Italiano | Portoghese |
|---|---|---|---|
| Export chat | Exportar chat | Esporta chat | Exportar conversa |
| With all media | Con todo el contenido multimedia | Con tutti i media | Com todas as mídias |
| With selected media… | Con el contenido multimedia seleccionado… | Con i media selezionati… | Com as mídias selecionadas… |
| Without media | Sin archivos multimedia | Senza media | Sem mídia |
| Restricted chat | Chat limitado | Chat con restrizioni | Conversa restrita |
| Advanced chat privacy | Privacidad avanzada del chat | Privacy avanzata della chat | Privacidade avançada da conversa |
| View once messages | mensajes de visualización única | messaggi «visualizza una volta» | mensagens de visualização única |
| group admin | administrador del grupo | amministratore del gruppo | admin do grupo |
| backup | copia de seguridad | backup | backup |

Il file esportato si chiama «WhatsApp Chat - <nome>.zip» in ogni lingua (misurato dall'app).

## iOS

| Inglese | Spagnolo | Italiano | Portoghese |
|---|---|---|---|
| share sheet | hoja de compartir (iOS in spagnolo latinoamericano; in Spagna «panel de compartir») | pannello di condivisione | tela de compartilhamento |
| Share | Compartir | Condividi | Compartilhar |
| Edit Actions… | Editar acciones… | Modifica azioni… | Editar Ações… |
| Files (l'app) | Archivos | File | Arquivos |
| Save to Files | Guardar en Archivos | Salva su File | Salvar em Arquivos |
| Messages, Notes, Mail | Mensajes, Notas, Mail | Messaggi, Note, Mail | Mensagens, Notas, Mail |
| Apple Account | cuenta de Apple | Apple Account | Conta Apple |
| touch and hold | mantén presionado (America Latina; in Spagna «pulsado») | tieni premuto | mantenha pressionado |
| tap | toca | tocca | toque em |
| iCloud Drive | iCloud Drive | iCloud Drive | iCloud Drive |

## Whatool

| Inglese | Spagnolo | Italiano | Portoghese |
|---|---|---|---|
| nome nello store | Whatool: búsqueda en chats | Whatool: ricerca nelle chat | Whatool: busca nas conversas |
| Import to Whatool | Importar en Whatool | Importa in Whatool | Importar no Whatool |
| Settings | Ajustes | Impostazioni | Ajustes |
| Additional features | Características adicionales | Funzioni aggiuntive | Recursos adicionais |
| Remove ads | Eliminar publicidad | Rimuovi pubblicità | Remover anúncios |
| Restore | Restaurar | Ripristina | Restaurar |
| Bug report | Informe de error | Segnala un problema | Relatar um problema |
| Version | Versión | Versione | Versão |
| Privacy options | Opciones de privacidad | Opzioni sulla privacy | Opções de privacidade |
| Filters, People, Period, From, To | Filtros, Personas, Periodo, Desde, Hasta | Filtri, Persone, Periodo, Dal, Al | Filtros, Pessoas, Período, De, Até |
| Only the results | Solo los resultados | Solo i risultati | Apenas os resultados |
| Incoming, Ready | Entrantes, Listo | In arrivo, Pronta | Chegando, Pronta |
| Which app?, Choose | ¿De qué app?, Elegir | Da quale app?, Scegli | De qual app?, Escolher |
| Limit reached | Límite alcanzado (importando); l'avviso di MERGE dice «Se ha alcanzado el límite» | Limite raggiunto | Limite atingido |
| Not imported, Partly imported | No importado, Importado en parte | Non importata, Importata in parte | Não importada, Importada em parte |
| Merge with Other Chats | Combinar con otras conversaciones | Unisci con altre chat | Juntar com Outras Conversas |
| MERGE MODE | MODO MERGE | MODALITÀ MERGE | MODO MERGE |
| Done (in MERGE) | OK | Fine | OK |
| Try the sample chat | Prueba con el chat de ejemplo | Prova con la chat d'esempio | Experimente a conversa de exemplo |

Ogni altra etichetta dell'app si prende dai suoi testi, non si traduce a mano.

## Le chat degli esempi

Sono le chat vetrina dell'app in ogni lingua (`whatool-swift`, `whatoolUITests/StoreChats`): così i testi dicono ciò che mostreranno le catture in quella lingua. Per lo spagnolo valgono quelle messicane (`es-MX`): in America Latina «pachanga», usata nella versione di Spagna, vuol dire festa.

| Inglese | Spagnolo | Italiano | Portoghese |
|---|---|---|---|
| Family | Familia | Famiglia | Família |
| Mom, Dad | Mamá, Papá | Mamma, Papà | Mãe, Pai |
| Emma (chi usa il telefono), Jack | Valeria, Diego | Giulia, Marco | Ana, Lucas |
| la parola cercata: beach | playa | mare | praia |
| Lisbon 2026 | Lisboa 2026 | Lisbona 2026 | Lisboa 2026 |
| Thursday soccer | Fut del jueves | Calcetto del giovedì | Pelada de quinta |

## Da sapere
- La scheda dell'App Store scrive «foglio di condivisione» e «menu de compartilhamento»; iOS dice «pannello di condivisione» e «tela de compartilhamento», e il sito segue iOS.
- L'app in spagnolo scrive «Sin archivos»; la guida di WhatsApp oggi dice «Sin archivos multimedia». Il sito segue WhatsApp.
