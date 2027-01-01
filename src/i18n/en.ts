// L'originale: i testi inglesi del sito, approvati da Luca (design/testi/). Gli articoli della guida stanno in src/content/guida/en/.
// Un pezzo fra [parentesi quadre] diventa un link o un'evidenziazione: si traduce, e le parentesi restano.
import type { GuideKey, Section } from '../lib/site';

/** Un link dentro una risposta: l'etichetta, e la pagina o l'articolo («guide:export#ancora», «privacy»). */
export type To = `guide:${GuideKey}` | `guide:${GuideKey}#${string}` | Section;
export interface Question { q: string; a: string; link?: [string, To] }
export interface Seo { title: string; desc: string; ogTitle?: string; ogDesc?: string }
export interface Close { title: string; line: string }

const close: Close = { title: 'Your old chats, searchable on iPhone', line: 'Free for iPhone and iPad, in 10 languages. Made by Luca Rubin, an independent developer, and on the App Store since 2014.' };

export const en = {
  /** Ciò che torna in più pagine. */
  common: {
    download: 'Download on the App Store',
    get: 'Get Whatool free',
    getApp: 'Get Whatool',
    proof: 'Free on the App Store · iPhone and iPad · Chats stay on your device',
    scan: 'Scan with your iPhone or iPad camera',
    qrAlt: 'QR code for Whatool on the App Store',
    skip: 'Skip to content',
    quick: 'Quick actions',
    breadcrumb: 'Breadcrumb',
    /** La scheda dell'app, com'è sull'App Store in questa lingua. */
    store: { label: 'Whatool on the App Store: Whatool: Saved Chat Search, by Luca Rubin, free on the App Store', name: 'Whatool: Saved Chat Search', free: 'Free on the App Store', devices: 'iPhone and iPad · 10 languages' },
  },
  nav: {
    label: 'Main', menu: 'Menu', guide: 'Guide', faq: 'FAQ', support: 'Support',
    cards: [
      { to: 'export', cap: 'importa', title: 'Export a chat on iPhone', line: 'Tap the name, then “Export chat”' },
      { to: 'open', cap: 'condividi', title: 'Open an exported chat', line: 'From the share sheet or Files' },
      { to: 'search', cap: 'filtri', title: 'Search a chat', line: 'By word, sender or date' },
    ] as { to: GuideKey; cap: string; title: string; line: string }[],
  },
  footer: {
    langs: 'The ten languages of Whatool',
    /** Sopra la riga che scorre con le lingue dell'app, e il nome del selettore di lingua del sito. */
    speaks: 'The app speaks', choose: 'Website language',
    lede: 'Read and search exported WhatsApp and LINE chats on iPhone and iPad.',
    guide: 'Guide',
    links: [['export', 'Export on iPhone'], ['open', 'Open an export'], ['search', 'Search a chat'], ['merge', 'MERGE chats']] as [GuideKey, string][],
    help: 'Help', faq: 'FAQ', support: 'Support', news: 'News', legalTitle: 'Legal', privacy: 'Privacy', legal: 'Legal',
    trademarks: 'WhatsApp and LINE are trademarks of their owners; Whatool is not affiliated with them.',
  },
  home: {
    seo: { title: 'Whatool | Exported WhatsApp chat viewer for iPhone and iPad', desc: 'Open WhatsApp chat exports on iPhone and iPad and search them by word, sender or date. Free, no account, works offline, and your chats stay on your device.', ogDesc: 'Open the chats you export from WhatsApp and search them by word, sender or date.' } as Seo,
    close: { title: 'Your old chats, searchable on iPhone', line: 'Free on the App Store for iPhone and iPad. Try the sample chat first, then bring in your own. Made by Luca Rubin, an independent developer, on the App Store since 2014.' } as Close,
    os: 'iOS 16.0 or later',
    h1: 'Search your exported WhatsApp chats on iPhone',
    lead: 'Open the file WhatsApp makes when you export a chat, and search years of messages by word, sender or date. No account, no upload, and it works offline.',
    how: 'See how to export a chat',
    art: 'Whatool in dark mode on three iPhones: in front a search for “beach” across all chats with the matches in orange, beside it the chat list with Family just imported and the Family chat open',
    steps: {
      h2: 'From WhatsApp to Whatool in three steps',
      label: 'The three steps, each with the part of the iPhone screen it happens on',
      list: [
        { crop: 'condividi', alt: 'The iPhone share sheet for WhatsApp Chat - Family.zip, with Whatool and Import to Whatool among the actions', h3: 'Export the chat', p: 'In WhatsApp, open the chat, tap its name, then “Export chat”. Pick “Without media” for a small file with just the messages.' },
        { crop: 'lista', alt: 'Your Chats in Whatool: Family under Incoming, ready to open, above the chats already imported', h3: 'Send it to Whatool', p: 'With Whatool installed, tap “Import to Whatool” in the share sheet. Whatool imports the chat by itself.' },
        { crop: 'cerca', alt: 'The Family chat in Whatool searched for “beach”: four messages found, each match highlighted in orange', h3: 'Search it', p: 'Type a word, pick a sender or set a range of dates. Whatool highlights every match in the chat.' },
      ],
    },
    privacy: {
      h2: 'Your chats stay on your iPhone',
      p: 'Whatool reads and stores your messages on your iPhone or iPad and sends none of them to a server. It needs no account, and your chats open even with no connection, on a plane or abroad.',
      link: 'Read the privacy details',
      art: 'Whatool on iPhone: the Family chat open, the messages of the export read on the phone',
    },
    search: {
      h2: 'Search by word, sender and date',
      p: 'Combine filters to find every message Mom sent in 2024 that mentions [beach]. Jump straight to a day instead of scrolling back through years.',
      more: 'Search one chat, or all of them at once.',
      art: 'Whatool searching the Family chat for “beach” with the Filters sheet open: Mom picked under People, and the years to pick under Period',
    },
    keep: {
      h2: 'A copy that outlives the phone',
      p: 'The chat with someone you miss, the group from a trip. Export them before you change phone, keep the files in Files or iCloud Drive, and Whatool opens them on any iPhone or iPad, years later.',
      alt: 'Four WhatsApp chat exports kept in the Files app on iPhone: Family, Lisbon 2026, Mom and Thursday soccer, each a zip file with its date and size',
    },
    merge: {
      h2: 'MERGE puts several chats on one timeline',
      p: 'A trip planned in the group chat, in a side chat and with your sister reads as one conversation, in order. Every message keeps the sender and the time written in the export.',
      art: 'MERGE on iPhone: Family and Lisbon 2026 ticked in the list of chats, beside a recording of the two read as one timeline',
      video: 'Recording of Whatool on iPhone: two chats chosen with MERGE, then read as one timeline',
    },
    faq: {
      h2: 'Questions about Whatool',
      all: 'See all questions',
      list: [
        { q: 'Is my chat private?', a: 'Yes. Whatool reads and stores it on your iPhone or iPad and sends none of it to a server.' },
        { q: 'Can I try it before exporting anything?', a: 'Yes. Open the sample chat in the app and search it right away.' },
        { q: 'Can I open a chat I exported years ago?', a: 'Yes. Whatool opens today’s .zip exports and older .txt files, from the share sheet, Files or iCloud Drive.' },
        { q: 'Is Whatool made by WhatsApp?', a: 'No. Whatool is an independent app by Luca Rubin, on the App Store since 2014, and is not affiliated with WhatsApp.' },
      ] as Question[],
    },
  },
  faq: {
    seo: { title: 'Whatool | FAQ: exported WhatsApp chats on iPhone and iPad', desc: 'Short answers about Whatool on iPhone and iPad: where your chats are kept, how to import a WhatsApp export, how search works, and how to restore purchases.' } as Seo,
    close,
    h1: 'Questions about exported WhatsApp chats on iPhone',
    lead: 'Whatool opens the chats you export from WhatsApp and lets you search them on iPhone and iPad. Short answers below, with a link to the guide where there’s more to say.',
    art: 'Whatool on iPhone in dark mode: the Family chat open, read on the phone',
    app: {
      h2: 'The app',
      /** Tre colonne di due domande. */
      list: [
        { q: 'What does Whatool do?', a: 'It opens the chats you export from WhatsApp or LINE and lets you read and search them on your iPhone or iPad.', link: ['How to open an exported WhatsApp chat', 'guide:open'] },
        { q: 'Can I search all my chats at once?', a: 'Yes. Search one chat or all of them, by word, sender or range of dates, and combine the filters. Jump straight to a day instead of scrolling.', link: ['How to search a WhatsApp chat', 'guide:search'] },
        { q: 'What does MERGE do?', a: 'It puts several chats on one timeline, in order. Every message keeps the sender and the time written in the export.', link: ['How to merge WhatsApp chats', 'guide:merge'] },
        { q: 'Is Whatool made by WhatsApp?', a: 'No. Whatool is an independent app by Luca Rubin. It opens WhatsApp and LINE exports, and is not affiliated with either.' },
        { q: 'Which devices does it run on?', a: 'iPhone and iPad with iOS 16 or later.' },
        { q: 'Which languages does it speak?', a: 'English, Italian, Spanish, German, French, Portuguese, Turkish, Indonesian, Vietnamese and Arabic.' },
      ] as Question[],
    },
    privacy: {
      h2: 'Privacy',
      alt: 'Whatool on iPhone, a chat open and searched for “beach”',
      list: [
        { q: 'Do my chats leave my phone?', a: 'No. Whatool imports, reads and stores them on your iPhone or iPad, and sends none of them to a server.', link: ['Privacy', 'privacy'] },
        { q: 'Do I need an account?', a: 'No. Whatool asks for no account and no sign-in, and opens your chats with no connection.' },
        { q: 'Does the free version show ads?', a: 'Yes, through Google AdMob. They never see your chats, which stay on your device. An in-app purchase removes them, and where your region asks for consent to ads, you can change it in Settings → “Privacy options”.' },
      ] as Question[],
    },
    import: {
      h2: 'Importing a WhatsApp chat',
      /** Tre colonne di due domande. */
      list: [
        { q: 'How do I get a chat into Whatool?', a: 'Install Whatool first. In WhatsApp, tap the chat’s name, then “Export chat”, and “Without media” if asked. In the share sheet, tap “Import to Whatool”; if it isn’t listed, tap “Edit Actions…” and add it. Whatool imports the chat by itself.', link: ['How to export a WhatsApp chat on iPhone', 'guide:export'] },
        { q: 'Can I open an export I saved earlier?', a: 'Yes. A file already in Files or iCloud Drive opens the same way as one you share straight from WhatsApp.', link: ['How to open an exported WhatsApp chat', 'guide:open'] },
        { q: 'Can I keep a chat after I delete it in WhatsApp?', a: 'Yes. The export is a separate copy: deleting the chat in WhatsApp leaves it as it is. Keep it in Files or iCloud Drive, and Whatool opens it on any iPhone or iPad.' },
        { q: 'Why is “Export chat” missing?', a: 'Most likely the chat has Restricted chat turned on, or Advanced chat privacy, the setting it replaced. While it is on, nobody in the chat can export it. In a group, an admin can turn it off from their main phone; in a chat between two people, either of you can.', link: ['How to export a WhatsApp chat on iPhone', 'guide:export#when-export-chat-is-missing'] },
        { q: 'Can I see photos and voice notes?', a: 'No. Whatool reads the text of your messages, which is why “Without media” is the export to choose.' },
        { q: 'Can Whatool open my WhatsApp backup on iCloud?', a: 'No. It opens chats you export from WhatsApp, one chat at a time. Your iCloud backup stays as it is.' },
      ] as Question[],
    },
    purchases: {
      h2: 'The free version and purchases',
      alt: 'Your Chats in Whatool: the Family chat just imported at the top, ready to open',
      list: [
        { q: 'Is Whatool free?', a: 'Yes. Whatool is free to download and keeps up to 3 chats for free. Optional in-app purchases remove the ads, make room for more chats and lift the MERGE limit.', link: ['How to restore your purchases', 'guide:purchases'] },
        { q: 'Can I try it before I export anything?', a: 'Yes. Tap “Try the sample chat” in the app and search it right away. You can delete it whenever you like.' },
        { q: 'How do I restore my purchases on a new iPhone?', a: 'In Whatool, open Settings, then “Additional features”, then “Restore”. Purchases come back on the Apple Account you bought them with; if something is still missing, check which Apple Account you’re signed in with.', link: ['How to remove ads and restore purchases', 'guide:purchases'] },
      ] as Question[],
    },
  },
  support: {
    seo: { title: 'Whatool | Support: help with exported WhatsApp chats', desc: 'Get help with Whatool on iPhone and iPad: guides to try first, how to report a problem, and how to restore your purchases.', ogTitle: 'Whatool support' } as Seo,
    close,
    h1: 'Whatool support for exported WhatsApp chats',
    lead: 'Most questions already have an answer in the guide or the FAQ. If yours doesn’t, write to us.',
    toReport: 'Report a problem', toRestore: 'Restore purchases',
    art: 'Whatool’s own Help page in dark mode on iPhone',
    try: {
      h2: 'Start with the guide and FAQ',
      export: { h3: 'How to export a WhatsApp chat on iPhone', p: 'Tap the chat’s name, then “Export chat”.' },
      help: { h3: 'When an exported chat won’t open', p: 'From the missing “Export chat” to a file Whatool can’t read.' },
      faq: { h3: 'Whatool FAQ', p: 'Privacy, importing, the free version and purchases.' },
    },
    report: {
      h2: 'Report a problem',
      lead: 'The quickest way is from the app: tap Settings, then “Bug report”. The email it opens already includes your iOS and app version.',
      write: 'You can also write to [whatool@lucarubin.com]. Tell us:',
      list: ['the app version, in Settings → “Version”', 'your iPhone or iPad model and its iOS version', 'what you did, and what happened instead'],
      art: 'Whatool’s Settings on iPhone, the end of the list: Recommend Whatool, then Official web site, Bug report and Version',
    },
    restore: {
      h2: 'Restore your purchases',
      p: 'On a new iPhone or iPad, or after reinstalling Whatool, go to Settings in the app, then “Additional features”, then “Restore”. Your purchases come back on the Apple Account you bought them with. If something is still missing, check which Apple Account you’re signed in with.',
      art: 'Whatool’s Settings on iPhone with Additional features at the top, and in Additional features the Restore purchases button',
    },
  },
  privacy: {
    seo: { title: 'Whatool | Privacy: your chats stay on your device', desc: 'Whatool reads and stores your WhatsApp chats on your iPhone or iPad and sends none of them to a server. What the app collects, and your choices.' } as Seo,
    close: { title: 'Read and search your exported chats on iPhone and iPad', line: 'Your chats are never sent to a server.' } as Close,
    h1: 'Your chats stay on your device',
    lead: 'Whatool reads and stores your messages on your iPhone or iPad and sends none of them to a server. No account is needed.',
    policy: 'Full privacy policy',
    art: 'Whatool on iPhone, a chat open and searched for “beach”',
    app: {
      h2: 'The app',
      list: [
        { h3: 'Your exported chats', p: 'Whatool imports, reads and searches your exports on your device, and works with no connection. Your messages go to no one, not even the developer.' },
        { h3: 'Ads and statistics in Whatool', p: 'The free version shows ads through Google AdMob, and the app counts how it is used with Google Firebase. The App Store privacy label lists what they collect: identifiers, approximate location and advertising data. Your chats are not part of it.' },
        { h3: 'Your choices about ads', p: 'An in-app purchase removes the ads. Where your region asks for consent to ads, you can change it in Settings → “Privacy options”.' },
      ],
      link: 'Read the app’s full privacy policy',
      alt: 'Four WhatsApp chat exports kept in the Files app: Family, Lisbon 2026, Mom and Thursday soccer',
    },
    site: {
      h2: 'The Whatool website',
      lead: 'This website sets no cookies and runs no analytics, so there is no cookie banner.',
      p: 'GitHub hosts it, and logs and stores visitors’ IP addresses for security. App Store buttons carry the name of their page and position, so Apple can show the developer how many downloads each one brings. The link carries nothing about you.',
      art: 'This website on iPhone, its first screen',
    },
  },
  legal: {
    seo: { title: 'Whatool | Legal notes', desc: 'Trademarks, license and credits for the Whatool website.', ogTitle: 'Legal notes' } as Seo,
    close,
    h1: 'Legal notes for the Whatool chat app',
    lead: 'Trademarks, license and credits for the Whatool website.',
    art: 'The chat list of Whatool on iPhone, in dark mode',
    h2: 'Trademarks, license and credits',
    trademarks: {
      h3: 'WhatsApp, LINE and Apple trademarks',
      p: 'WhatsApp and LINE are trademarks of their respective owners. Whatool is an independent app: it is not affiliated with, endorsed or sponsored by WhatsApp or LINE.',
      apple: 'Apple, the Apple logo, App Store, iPhone and iPad are trademarks of Apple Inc., registered in the U.S. and other countries.',
      own: 'Own a trademark named on this website and see a problem? Write to [whatool@lucarubin.com] and we’ll look at it.',
    },
    license: { h3: 'Whatool website license', p: 'The code of this website is released under the MIT License. The texts, pictures and the Whatool brand are not: all rights reserved. [The source is on GitHub.]' },
    maker: { h3: 'Who makes Whatool', p: 'Whatool and this website are made by Luca Rubin, an independent developer. Contact: [whatool@lucarubin.com].', address: 'Address: [Via del Donatore 12, 36050 Pozzoleone (Vicenza)], Italy.' },
    fonts: { h3: 'Fonts on the Whatool website', p: 'Type: Manrope and JetBrains Mono, under the SIL Open Font License.' },
  },
  guide: {
    seo: { title: 'Whatool | Guide to exported WhatsApp chats on iPhone', desc: 'How to export a WhatsApp or LINE chat on iPhone, open it in Whatool and search it by word, sender or date. Step by step, with the labels WhatsApp shows.', ogTitle: 'Guide to exported WhatsApp chats on iPhone' } as Seo,
    close,
    h1: 'Guide to exported WhatsApp chats on iPhone',
    lead: 'How to get a chat out of WhatsApp, open it on your iPhone or iPad and find the message you need.',
    start: 'Start with the export',
    art: 'Whatool’s own Help page in dark mode on iPhone, the export in five steps; beside it, the share sheet with Import to Whatool',
    /** I titoli dei gruppi: sono anche le briciole degli articoli (il campo group in src/content/guida/). */
    out: 'Export your WhatsApp and LINE chats',
    read: 'Read and search your chats',
    help: 'Help and troubleshooting',
    cards: {
      export: ['How to export a WhatsApp chat on iPhone', 'Tap the chat’s name, then “Export chat”, and choose where the file goes.'],
      line: ['How to export a LINE chat', 'Save a LINE chat as a file that Whatool opens.'],
      open: ['How to open an exported WhatsApp chat', 'From the share sheet, or from a file you saved in Files.'],
      search: ['How to search a WhatsApp chat', 'By word, sender or date, in one chat or in all of them.'],
      old: ['How to find old WhatsApp messages', 'In a chat you’ve exported, jump to a day instead of scrolling back through years.'],
      merge: ['How to merge WhatsApp chats', 'Several chats on one timeline, in order.'],
      purchases: ['How to restore your Whatool purchases', 'Get your purchases back on a new iPhone or iPad.'],
      help: ['When an exported chat won’t open', 'What to check, from the missing “Export chat” to a file Whatool can’t read.'],
    } as Record<GuideKey, [string, string]>,
    video: 'Recording on iPhone: a search in the Family chat, the matches highlighted',
    importAlt: 'Import to Whatool: the file WhatsApp Chat - Family.zip, 17 KB, and the arrow button',
  },
  /** Le parti fisse di un articolo della guida. */
  article: {
    onPage: 'On this page',
    related: 'Related guides',
    proof: 'Free on the App Store · the chat stays on your device',
    who: {
      label: 'Who can turn Restricted chat on or off: in a group, an admin; in a chat between two people, either of you',
      group: ['In a group', 'Ask an admin to turn off Restricted chat, then export again'],
      two: ['In a chat between two people', 'Tap the name, then Restricted chat, and turn it off'],
    },
    /** L'export aperto come testo: il nome del file resta quello che WhatsApp scrive. */
    file: {
      label: 'The Family export opened as plain text: one line per message, with the date, the time, the sender and the words',
      name: 'WhatsApp Chat - Family.zip',
      kind: 'ZIP archive',
      lines: [
        ['12/07/24, 18:20:31', 'Mom: Who’s coming to the beach on Sunday? I’ll make sandwiches'],
        ['12/07/24, 18:24:02', 'Dad: Count me in, I’ll bring the chairs'],
        ['12/07/24, 18:31:47', 'Mom: Bring the big umbrella'],
        ['13/07/24, 09:02:15', 'Leo: I’ll bring the football'],
        ['13/07/24, 09:05:40', 'Anna: Leaving at 10, the car is full'],
      ],
    },
  },
};
export type Strings = typeof en;
