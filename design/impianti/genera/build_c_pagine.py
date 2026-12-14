"""Gli altri modelli di pagina nella direzione C (#21): indice della guida, FAQ, novità (indice e una pagina per
versione), supporto, privacy, note legali, 404.

I testi sono quelli approvati in design/testi/pagine.md (PR #28); le note di rilascio sono il «What's New» pubblicato
sull'App Store (fatti.md, «Note di rilascio»). Header, footer, chiusura e catture sono quelli della home di C.

    python3 build_c_pagine.py
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ui import *; from head import *
import build_b as B
import build_c as C
import regia as R
import ui as U
import build_articolo as A

D = C.D
def nav(page, here=None):
    return C.site_links(C.nav(page), here)
def footer(page, cta=''):
    return C.site_links(C.footer(page, cta))
# on a phone a section is one screen or more and grows with its content (system.css): each section whose content
# needs more than one screen at 390x844 takes the whole number of screens, so no neighbour peeks in (--hm)
# (screens, the picture that grows to fill them, its least height)
HM = {'guida-indice.html': {'out': (2, '.panel', 300), 'read': (2, '.big-card > .panel', 300)},
      'faq.html': {'app': (2, '.n-strip', 200), 'import': (2, '.n-strip', 140), 'purchases': (2, '.price-dev', 340)},
      'novita.html': {'versions': (2, '.store-card--big', 300)},
      **{f'novita-2-{i}.html': {'notes': (2, '.store-card--big', least)} for i, least in ((4, 220), (3, 300), (2, 300), (0, 300))},  # 2.5 and 2.1 fit in under 1.5 screens
      'supporto.html': {'try': (2, '.panel', 300)}, 'privacy.html': {'app': (2, '.files-card > .panel', 340)},
      'legale.html': {'notes': (2, '.store-card--big', 300)}}
def hm_css(hm):
    """on a phone: the section's screens, and the picture that takes what its content leaves (with each box around it)"""
    r = []
    for k, (n, sel, least) in hm.items():
        r.append(f'#{k} {{ --hm: {n}; }}')
        box = f'#{k} .wrap :is(div, article):has({sel})' + (f', #{k} {sel.rsplit(" > ", 1)[0]}' if ' > ' in sel else '')
        r.append(f'{box} {{ display: flex; flex-direction: column; flex: 1 1 auto; min-height: 0; }}')
        r.append(f'#{k} .wrap .grid:has({sel}) {{ gap: var(--card-gap); }}')
        r.append(f'#{k} {sel} {{ flex: 1 1 0; height: auto !important; max-height: none !important; min-height: {least}px; }}')
        r.append(f'#{k} {sel} .device {{ --dev-w: min(80%, 290px); }}')
    return '\n<style>\n  @media (max-width: 639px) {\n    ' + '\n    '.join(r) + '\n  }\n</style>'
def page(name, *, page_type, meta, body, css='', moments=('marquee-row',), here=None, jsonld=''):
    h = head(v='c', html_attrs=C.ATTRS, font_href=C.FONT, root_block=C.root_c(), theme='#0b0d0a', moments=list(moments), **meta)
    if jsonld:
        h += f'<script type="application/ld+json">{jsonld}</script>\n'
    hm = HM.get(name, {})
    if hm:
        css += hm_css(hm)
    out = C.dev_head(h) + C.CSS + '\n' + C.LINK_CSS + '\n' + PCSS + ('\n' + css if css else '') + '\n' + body.replace(SCRIPTS, SCRIPTS + C.VIDEO_JS)
    out = out.replace('</body>', R.REGIA_CSS + '\n' + R.ALTERNATE_CSS + '\n</body>', 1)
    open(D + name, 'w').write(out)

def meta(title, desc, canonical, og_type='website'):
    return dict(title=title, desc=desc, og_title=title.split(' | ')[0], og_desc=desc, og_type=og_type, canonical=canonical)

cap = C.cap
def close_langs(h2, line, ct):
    return C.close(h2, line, ct)

PCSS = '''<style>
  /* the pages of #21: one hero with a capture, sections of cards that carry a capture each */
  .crumbs { color: var(--muted); margin-bottom: var(--s-5); } .crumbs a { color: var(--ink); text-decoration: underline; text-decoration-color: var(--line-strong); text-underline-offset: 3px; }
  @media (max-width: 639px) { .crumbs { margin-bottom: var(--s-2); } }
  .art-solo > .ly-piece--main.phone-piece { left: 50%; transform: translateX(-50%); }
  .page-cards { margin-top: var(--s-7); row-gap: var(--s-7); }
  .page-card { align-content: start; grid-template-rows: auto; }
  .page-card .panel, .card.card--open.page-card > .panel { --p-h: 300px; position: relative; overflow: hidden; height: var(--p-h); max-height: var(--p-h); min-height: 0; margin-top: 0; }
  .page-card .stage-device { --stage-top: 28px; position: absolute; inset: 0; } .page-card .device { --dev-w: min(62%, 230px); }
  .page-card h3 { margin-top: var(--s-4); font-size: var(--t-card); } .page-card p { margin-top: var(--s-2); color: var(--muted); }
  .page-card h3 a { color: inherit; text-decoration: none; } .page-card h3 a::after { content: ""; position: absolute; inset: 0; }
  .page-card, .big-card { position: relative; }
  .big-card .panel, .card.card--open.big-card > .panel { position: relative; overflow: hidden; height: 400px; margin-top: 0; } .big-card { align-self: start; margin-top: 0; padding-top: 0; } .rows { align-self: start; } .big-card .stage-device { --stage-top: 40px; position: absolute; inset: 0; } .big-card .device { --dev-w: 280px; }
  .big-card h3 { margin-top: var(--s-4); font-size: var(--t-card); } .big-card p { margin-top: var(--s-2); color: var(--muted); }
  .out-cards .card.card--open.page-card > .panel { --p-h: 400px; }
  @media (min-width: 640px) and (max-width: 1023px) { .out-cards .card.card--open.page-card > .panel { --p-h: calc(100svh - 500px); } }
  .rows { display: grid; gap: var(--s-5); }
  .row-card { padding: var(--s-5) 0; border-top: 1px solid var(--line); } .row-card:first-child { border-top: 0; padding-top: 0; }
  .row-card__pic { height: 104px; overflow: hidden; display: flex; justify-content: center; padding-top: 12px; border-radius: var(--r-md); background: color-mix(in oklab, var(--accent) 14%, var(--surface)); }
  .row-card__pic .device { --dev-w: 72px; }
  .row-card h3 { font-size: var(--t-card); } .row-card p { margin-top: var(--s-2); color: var(--muted); }
  @media (max-width: 1023px) { .rows { margin-top: var(--s-6); } .big-card .panel { height: 440px; } }
  @media (max-width: 639px) { .big-card .panel { height: 360px; } .big-card .device { --dev-w: 220px; } }
  @media (max-width: 639px) { .page-card .panel { --p-h: 240px; } }
  .faq .more { display: inline-block; margin-top: var(--s-2); font-size: var(--t-small); }
  .faq-short { margin-top: var(--s-6); }
  .faq-wide { margin-top: var(--s-6); align-items: stretch; }
  /* an inner page's headline a tenth smaller than the home's: its h1 runs longer (the category beside the topic) */
  .hero--collage h1 { font-size: calc(var(--ly-h1-col) * .9); }
  .faq-flow { margin-top: var(--s-6); height: 340px; border-radius: var(--r-lg); background: var(--surface); } .faq-flow .device { --dev-w: 220px; }
  @media (max-width: 1023px) { .faq-wide > .faq { grid-column: 1 / -1; } .faq-flow { height: 320px; } }
  @media (max-width: 639px) { .faq-flow { height: 260px; } .faq-flow .device { --dev-w: 180px; } }
  .faq details > summary { font-weight: 600; }
  .faq-list { display: grid; gap: var(--s-6); }
  .faq-list h3 { font-size: var(--t-card); font-weight: 600; } .faq-list p { margin-top: var(--s-2); font-size: var(--t-lead); line-height: 1.5; }
  .faq-list .more { display: block; margin-top: var(--s-2); font-size: var(--t-small); }
  .text-cols { margin-top: var(--s-7); row-gap: var(--s-7); }
  .text-cols h3 { font-size: var(--t-card); font-weight: 600; } .text-cols p, .text-cols ul { margin-top: var(--s-3); }
  .text-cols ul { padding-left: 1.1em; display: grid; gap: var(--s-2); }
  .page-lead { margin-top: var(--s-5); max-width: 56ch; }
  .versions { list-style: none; margin: var(--s-6) 0 0; padding: 0; display: grid; gap: var(--s-3); }
  .versions li { }
  .versions a { display: grid; grid-template-columns: 5ch 14ch 1fr auto; gap: var(--s-4); align-items: baseline; padding: var(--s-3) 0; color: inherit; text-decoration: none; }
  .versions img { width: 40px; height: 40px; border-radius: 9px; }
  .versions b { font: 500 var(--t-card)/1 var(--font-mono); color: var(--accent); }
  .versions time { color: var(--muted); font-size: var(--t-small); }
  .versions span { font-size: var(--t-lead); }
  .versions a:hover span { text-decoration: underline; text-underline-offset: 4px; }
  @media (max-width: 767px) { .versions a { grid-template-columns: auto 1fr; row-gap: var(--s-2); } .versions span { grid-column: 1 / -1; } .versions .m-arrow { display: none; } }
  .notes { margin-top: var(--s-6); padding-left: 0; list-style: none; display: grid; gap: var(--s-4); font-size: var(--t-lead); line-height: 1.5; max-width: 62ch; }
  .notes li { position: relative; } .notes li::before { content: ""; position: absolute; left: -1.1em; top: .62em; width: 6px; height: 6px; border-radius: 50%; background: var(--accent); }
  .hero__art > .version-card { inset: var(--s-7); position: absolute; }
  .version-date { margin-top: var(--s-3); color: var(--muted); }
  .version-card { display: grid; justify-items: center; align-content: center; gap: var(--s-4); text-align: center; padding: var(--s-8) var(--s-6); border-radius: var(--r-lg);
    background: radial-gradient(70% 60% at 30% 20%, color-mix(in oklab, var(--accent) 30%, var(--bg)), transparent 70%), var(--surface); }
  .version-card img { width: 128px; height: 128px; border-radius: 29px; }
  .version-card b { font: 500 clamp(40px, 4vw, 64px)/1 var(--font-mono); color: var(--ink); }
  .version-card span { color: var(--muted); }
  .store-card--big { flex-direction: column; align-items: flex-start; margin-top: 0; padding: var(--s-6); min-height: 360px; justify-content: flex-end;
    background: radial-gradient(70% 60% at 30% 20%, color-mix(in oklab, var(--accent) 30%, var(--bg)), transparent 70%), var(--surface); }
  @media (max-width: 639px) { .store-card--big { justify-content: center; align-items: center; text-align: center; } }
  .store-card--big img { width: 128px; height: 128px; border-radius: 29px; }
  .notes { font-size: var(--t-lead); }
  /* a version of one screen: the app's card beside the notes runs down to the section's foot */
  @media (min-width: 640px) { #notes:not(.notes-long) > .wrap > .grid--top { flex: 1 1 auto; } } .notes--many { font-size: var(--t-body); gap: var(--s-3); }
  /* a long version: two screens on a computer; from 640 to 1279 one screen that grows (system.css) */
  @media (min-width: 640px) and (max-width: 1279px) { .notes-long { --h: 1 !important; } }
  /* a phone: the notes at body size; a long version drops the update box, the closing call carries the button */
  @media (max-width: 639px) { .notes { font-size: var(--t-body); } .notes-long .inline-cta { display: none; } }
  .store-col, .update-col { align-self: stretch; display: flex; flex-direction: column; gap: var(--s-5); } .store-col .store-card--big, .update-col .store-card--big { flex: 1; }
  .update-col .inline-cta { margin-top: 0; }
  @media (max-width: 1023px) { .store-card--big { margin-top: var(--s-6); min-height: 420px; } }
  @media (max-width: 639px) { .store-card--big { min-height: 300px; background: var(--surface); } .back { display: none; } }
  @media (max-width: 639px) { .hero__art > .version-card { inset: var(--s-4); padding: var(--s-5); gap: var(--s-2); } .version-card img { width: 88px; height: 88px; border-radius: 20px; } }
  .inline-cta { margin-top: var(--s-6); padding: var(--s-6); border-radius: var(--r-lg); background: var(--surface); display: grid; gap: var(--s-4); justify-items: start; }
  .inline-cta p { font-size: var(--t-lead); max-width: 52ch; }
  .back { display: inline-block; margin-top: var(--s-6); }
  .more::after, .back::after { margin-left: var(--s-2); }
  .mail { font-size: var(--t-lead); font-weight: 600; }
  .links-404 { list-style: none; padding: 0; margin: var(--s-5) 0 0; display: flex; flex-wrap: wrap; gap: var(--s-2) var(--s-5); }
  .legal-list { margin-top: var(--s-5); gap: var(--s-4); } .legal-list p + p { margin-top: var(--s-2); }
  @media (min-width: 640px) and (max-width: 1023px) { #restore .price-card > .panel { --p-h: max(560px, calc(100svh - 470px)); } }
  /* from 640 to 1023 the screens are tall: the pictures beside the words take what the screen leaves */
  @media (min-width: 640px) and (max-width: 1023px) {
    .frame.stage-device.frame--split { height: max(560px, calc(100svh - 560px)); }
    .files-card > .panel, .price-card .panel { --p-h: max(520px, calc(100svh - 600px)); } }
  .legal-art { inset: var(--s-7); position: absolute; display: flex; } .legal-art .store-card--big { flex: 1; }
  .page-card h3 a { display: inline-flex; align-items: center; min-height: 44px; }
  .site-box { margin-top: var(--s-5); padding: var(--s-6); border-radius: var(--r-lg); border: 1px dashed var(--line-strong); }
  .site-box .t-small { color: var(--muted); }
  .btn-cookie { margin-top: var(--s-5); }
</style>'''

PROOF = '\n        <p class="hero__proof">Free on the App Store · iPhone and iPad · Chats stay on your device</p>'
def hero(h1, lead, *, main=None, note=None, crumbs='', buttons='', qr=True, label='', extra='', art=None, proof=True):
    note_html = f'''
        <div class="ly-piece ly-piece--note" aria-hidden="true">
          {cap(note)}
        </div>''' if note else ''
    qr_html = '''
        <div class="hero__qr"><p class="t-small">Scan with your iPhone or iPad camera</p><img src="../comune/qr-app-store-guide.svg" alt="QR code for Whatool on the App Store" width="80" height="80"></div>''' if qr else ''
    return f'''  <section class="hero hero--collage" data-enter aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text grid hero__grid">
      <div class="hero__text span-5">
        {crumbs}<h1 id="hero-h">{h1}</h1>
        <p class="hero__lead">{lead}</p>{extra}{PROOF if proof else ''}
        <div class="btn-row">{buttons}</div>{qr_html}
      </div>
      <div class="hero__art span-6 start-7{'' if note else ' art-solo'}" role="img" aria-label="{label}">
        {art if art else f'<div class="ly-piece ly-piece--main phone-piece" aria-hidden="true">{cap(main, eager=True)}</div>'}{note_html}
      </div>
    </div></div>
  </section>'''

def card(title, line, capture, href=None, span='span-6', cid=None):
    # an article not written yet (#10-#14) is shown without a link: no link to a page that does not exist
    t = f'<a href="{href}">{title}</a>' if href else title
    i = f' id="{cid}"' if cid else ''
    return f'''        <article class="card card--open page-card {span}"{i}>
          <div class="panel" aria-hidden="true"><div class="stage-device">{cap(capture)}</div></div>
          <h3>{t}</h3>
          <p>{line}</p>
        </article>
'''

def section(sid, h2, inner, cls='section', extra=''):
    return f'''  <section class="{cls}" id="{sid}" aria-labelledby="{sid}-h"{extra}>
    <div class="wrap">
{inner}
    </div>
  </section>'''

# ---------------------------------------------------------------------------- the guide index
GUIDE = [
    ('out', 'Get your chats out of WhatsApp', [
        ('export', 'How to export a WhatsApp chat on iPhone', 'Tap the chat’s name, then “Export chat”, and choose where the file goes.', 'condividi', 'guida.html'),
        ('line', 'How to export a LINE chat', 'Save a LINE chat as a file that Whatool opens.', 'file', None)]),
    ('read', 'Read and search your chats', [
        ('open', 'How to open an exported WhatsApp chat', 'From the share sheet, or from a file you saved in Files.', 'lista', None),
        ('search', 'How to search a WhatsApp chat', 'By word, sender or date, in one chat or in all of them.', 'filtri', None),
        ('old', 'How to find old WhatsApp messages', 'In a chat you’ve exported, jump to a day instead of scrolling back through years.', 'cerca-tutte', None),
        ('merge', 'How to merge WhatsApp chats', 'Several chats on one timeline, in order.', 'merge-scelta', None)]),
    ('help', 'Help and troubleshooting', [
        ('purchases', 'How to restore your Whatool purchases', 'Get your purchases back on a new iPhone or iPad.', 'lista', None),
        ('troubleshooting', 'When an exported chat won’t open', 'What to check, from the missing “Export chat” to a file Whatool can’t read.', 'importa', None)]),
]
def row(cid, title, line, capture, href=None):
    t = f'<a href="{href}">{title}</a>' if href else title
    return f'''          <article class="row-card" id="a-{cid}">
            <div><h3>{t}</h3><p>{line}</p></div>
          </article>
'''
def build_guide_index():
    (s1, h1_, out), (s2, h2_, read), (s3, h3_, helpi) = GUIDE
    cards = ''.join(card(t, l, c, href, 'span-6', f'a-{cid}') for cid, t, l, c, href in out)
    sec_out = section(s1, h1_, f'''      <div class="section-head"><h2 id="{s1}-h">{h1_}</h2></div>
      <div class="grid page-cards out-cards">
{cards}      </div>''')
    big = next(x for x in read if x[0] == 'search'); rest = [x for x in read if x[0] != 'search']
    sec_read = section(s2, h2_, f'''      <div class="section-head"><h2 id="{s2}-h">{h2_}</h2></div>
      <div class="grid grid--top page-cards">
        <article class="card card--open span-6 big-card" id="a-{big[0]}">
          <div class="panel" aria-hidden="true"><div class="stage-device">{C.rec('video-cerca', 'Recording on iPhone: a search in the Family chat, the matches highlighted')}</div></div>
          <h3>{big[1]}</h3><p>{big[2]}</p>
        </article>
        <div class="span-6 rows">
{''.join(row(*x[:4], x[4]) for x in rest)}        </div>
      </div>''')
    items = ''.join(f'<div id="a-{cid}"><h3>{t}</h3><p>{l}</p></div>' for cid, t, l, c, href in helpi)
    sec_help = section(s3, h3_, f'''      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="{s3}-h">{h3_}</h2>
          <div class="faq-list page-cards">{items}</div>
        </div>
        <div class="frame frame--lit frame--split stage-device span-6 start-7">
          {cap('importa', C.ALT['importa'])}
        </div>
      </div>''')
    secs = [sec_out, sec_read, sec_help]
    body = f'''<body>
<!-- the guide index of direction C (#21): the hero of the article, then the three groups of struttura.md §2, each article a card
     that carries the capture of what it explains. Only «Export on iPhone» is written: the other cards have no link yet (#10-#14).
     moment: marquee-row in the close, as on the home. plan, at 1440x900: hero 1 · out 1 · read 1 · help 1 · footer 1 -->
{nav('guide', 'guida-indice.html')}
<main id="top">
{hero('Guide to exported WhatsApp chats on iPhone', 'How to get a chat out of WhatsApp, open it on your iPhone or iPad and find the message you need.',
      main='guida-export', note='condividi', label="Whatool’s own Help page in dark mode on iPhone, the export in five steps; beside it, the share sheet with Import to Whatool",
      buttons=btn('Download on the App Store', 'en-guide-hero') + '<a class="btn btn--secondary" href="guida.html">Start with the export</a>')}
{chr(10).join(secs)}
</main>
{footer('guide', close_langs('Your old chats, searchable on iPhone', 'Free for iPhone and iPad, in 10 languages. Made by Luca Rubin, an independent developer, and on the App Store since 2014.', 'en-guide-close'))}
{SCRIPTS}</body>
</html>
'''
    page('guida-indice.html', page_type='guide', body=body,
         meta=meta('Guide to exported WhatsApp chats on iPhone | Whatool', 'How to export a WhatsApp or LINE chat on iPhone, open it in Whatool and search it by word, sender or date. Step by step, with the labels WhatsApp shows.', '/en/guide/'))

# ---------------------------------------------------------------------------- the FAQ
def more(label, href):
    return f'<a class="link more" href="{href}">{label}</a>'
G = 'guida-indice.html#a-'
FAQ = [
    ('app', 'The app', 'cerca-tutte', [
        ('What does Whatool do?', 'It opens the chats you export from WhatsApp or LINE and lets you read and search them on your iPhone or iPad.', ('How to open an exported WhatsApp chat', G + 'open')),
        ('Can I search all my chats at once?', 'Yes. Search one chat or all of them, by word, sender or range of dates, and combine the filters. Jump straight to a day instead of scrolling.', ('How to search a WhatsApp chat', G + 'search')),
        ('What does MERGE do?', 'It puts several chats on one timeline, in order. Every message keeps the sender and the time written in the export.', ('How to merge WhatsApp chats', G + 'merge')),
        ('Is Whatool made by WhatsApp?', 'No. Whatool is an independent app by Luca Rubin. It opens WhatsApp and LINE exports, and is not affiliated with either.', None),
        ('Which devices does it run on?', 'iPhone and iPad with iOS 16 or later.', None),
        ('Which languages does it speak?', 'English, Italian, Spanish, German, French, Portuguese, Turkish, Indonesian, Vietnamese and Arabic.', None)]),
    ('privacy', 'Privacy', 'senza-rete', [
        ('Do my chats leave my phone?', 'No. Whatool imports, reads and stores them on your iPhone or iPad, and sends none of them to a server.', ('Privacy', 'privacy.html')),
        ('Do I need an account?', 'No. Whatool asks for no account and no sign-in, and opens your chats with no connection.', None),
        ('Does the free version show ads?', 'Yes, through Google AdMob. They never see your chats, which stay on your device. An in-app purchase removes them, and where your region asks for consent to ads, you can change it in Settings → “Privacy options”.', None)]),
    ('import', 'Importing a WhatsApp chat', 'condividi', [
        ('How do I get a chat into Whatool?', 'Install Whatool first. In WhatsApp, tap the chat’s name, then “Export chat”, and “Without media” if asked. In the share sheet, tap “Import to Whatool”; if it isn’t listed, tap “Edit Actions…” and add it. Whatool imports the chat by itself.', ('How to export a WhatsApp chat on iPhone', 'guida.html')),
        ('Can I open an export I saved earlier?', 'Yes. A file already in Files or iCloud Drive opens the same way as one you share straight from WhatsApp.', ('How to open an exported WhatsApp chat', G + 'open')),
        ('Can I keep a chat after I delete it in WhatsApp?', 'Yes. The export is a separate copy: deleting the chat in WhatsApp leaves it as it is. Keep it in Files or iCloud Drive, and Whatool opens it on any iPhone or iPad.', None),
        ('Why is “Export chat” missing?', 'Most likely the chat has Restricted chat turned on, or Advanced chat privacy, the setting it replaced. While it is on, nobody in the chat can export it. In a group, an admin can turn it off from their main phone; in a chat between two people, either of you can.', ('How to export a WhatsApp chat on iPhone', 'guida.html#missing')),
        ('Can I see photos and voice notes?', 'No. Whatool reads the text of your messages, which is why “Without media” is the export to choose.', None),
        ('Can Whatool open my WhatsApp backup on iCloud?', 'No. It opens chats you export from WhatsApp, one chat at a time. Your iCloud backup stays as it is.', None)]),
    ('purchases', 'The free version and purchases', 'lista', [
        ('Is Whatool free?', 'Yes. Whatool is free to download and keeps up to 3 chats for free. Optional in-app purchases remove the ads, make room for more chats and lift the MERGE limit.', ('How to restore your purchases', G + 'purchases')),
        ('Can I try it before I export anything?', 'Yes. Tap “Try the sample chat” in the app and search it right away. You can delete it whenever you like.', None),
        ('How do I restore my purchases on a new iPhone?', 'Open Whatool, tap Settings (the gear in “Your Chats”), then “Additional features”, then “Restore”. Purchases come back on the Apple Account you bought them with; if Whatool says there are no purchases to restore, check which Apple Account you’re signed in with.', ('How to remove ads and restore purchases', G + 'purchases'))]),
]
FAQ_ALT = {'cerca-tutte': 'Whatool on iPhone searching all chats at once, the matches grouped by chat',
           'senza-rete': 'Whatool on iPhone, a chat open and searched for “beach”',
           'lista': C.ALT['lista'],
           'condividi': 'The share sheet on iPhone, with Import to Whatool among the actions',
           'gratis': 'The chat list of the free version on iPhone: three chats ready, the others waiting at the limit'}
def build_faq():
    secs = []
    def items(qs):
        # the kit's <details> form of a question: every answer stays open (system.js, ST-47)
        return ''.join(f'<details open><summary>{q}</summary><p>{a}</p>{more(*m) if m else ""}</details>' for q, a, m in qs)
    for n, (sid, h2, capture, qs) in enumerate(FAQ):
        if len(qs) > 3:
            # six questions: a band of three captures over three columns of two
            shots = {'app': ('tutte', 'merge', 'cerca'), 'import': ('condividi', 'importa', 'file')}[sid]
            third = len(qs) // 3
            cols = ''.join(f'<div class="faq span-4">{items(qs[i*third:(i+1)*third])}</div>' for i in range(3))
            inner = f'''      <div class="section-head"><h2 id="{sid}-h">{h2}</h2></div>
      <div class="n-strip" aria-hidden="true">{''.join(f'<figure class="n-crop"><img src="../catture/ritaglio-{s}.jpg" alt="" loading="lazy" decoding="async"></figure>' for s in shots)}</div>
      <div class="grid grid--top faq-wide">{cols}</div>'''
        else:
            vis = (f'<div class="card card--open span-6 start-7 price-card"><div class="panel stage-device price-dev">{cap(capture, FAQ_ALT[capture])}</div></div>'
                   if sid == 'purchases' else f'<div class="frame frame--lit frame--split stage-device span-6 start-7">{cap(capture, FAQ_ALT[capture])}</div>')
            inner = f'''      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="{sid}-h">{h2}</h2>
          <div class="faq faq-short">{items(qs)}</div>
        </div>
        {vis}
      </div>'''
        secs.append(section(sid, h2, inner))
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for _, _, _, qs in FAQ for q, a, _ in qs]}, ensure_ascii=False)
    body = f'''<body>
<!-- the FAQ of direction C (#21): the four groups of struttura.md §4, each a section beside the capture it talks about.
     FAQPage structured data in the head. moment: marquee-row in the close. plan: hero 1 · app 1-2 · privacy 1 · import 1-2 · purchases 1 · footer 1 -->
{nav('faq', 'faq.html')}
<main id="top">
{hero('Questions about exported WhatsApp chats on iPhone', 'Whatool opens the chats you export from WhatsApp and lets you search them on iPhone and iPad. Short answers below, with a link to the guide where there’s more to say.',
      main='chat', label='Whatool on iPhone in dark mode: the Family chat open, read on the phone',
      buttons=btn('Download on the App Store', 'en-faq-hero'))}
{chr(10).join(secs)}
</main>
{footer('faq', close_langs('Your old chats, searchable on iPhone', 'Free for iPhone and iPad, in 10 languages. Made by Luca Rubin, an independent developer, and on the App Store since 2014.', 'en-faq-close'))}
{SCRIPTS}</body>
</html>
'''
    page('faq.html', page_type='faq', body=body, here='faq.html', jsonld=ld,
         meta=meta('Whatool FAQ: exported WhatsApp chats on iPhone and iPad', 'Short answers about Whatool on iPhone and iPad: where your chats are kept, how to import a WhatsApp export, how search works, and how to restore purchases.', '/en/faq/'))

# ---------------------------------------------------------------------------- news
# the «What's New» published on the App Store, en-US (fatti.md, «Note di rilascio»); the month only (fatti.md, «Versioni dalla 2.0»)
VERSIONS = [
    ('2.5', 'December 2026', '2026-12', 'Getting started is easier, and every file you receive sits in one list.',
     'Getting started is easier, and every file you receive sits in one list.',
     ['Refreshed Help: the steps to export a chat from WhatsApp, plus short videos on searching and merging chats.',
      'Received, now tidy: all your files in a single list, where you can import them again or delete them.',
      'More reliable imports and clearer buttons.'],
     ('Whatool 2.5: easier to start, received files in order', 'What’s new in Whatool 2.5 for iPhone and iPad: refreshed Help with short videos, all received files in one list, more reliable imports.')),
    ('2.4', 'November 2026', '2026-11', 'Chats arrive without interrupting you, and are easier to read.',
     'Chats arrive without interrupting you and are easier to read: here’s what’s new.',
     ['Chats you share from WhatsApp appear in the new “Incoming” section at the top of the list until you open them. You can see how far along each one is, and when it shows “Ready” you open it with a tap.',
      'Importing no longer interrupts you. If you’re reading another chat, a small notice lets you know. If a choice is needed from you, such as which app the file comes from, the chat’s row says so, and you can tap it whenever you like.',
      'Reading is more comfortable: the time is always visible inside the bubble, each day starts with its date, and when you scroll back through a long chat, you no longer lose your place.',
      'Touch and hold a message, or double-tap it, for Copy, Share, Info, Select, and Delete. “Info” shows who wrote it, the date and time exactly as in the exported file, the chat, the app, and the source file.',
      'The new “…” button gathers the chat’s actions: Select Messages, Merge with Other Chats, My Name, and Source File.',
      'Deleting several messages at once, or several chats from the list, now asks you to confirm first.',
      'The first time you open a chat, you choose who you are from a full-screen list showing each person’s initial.',
      'Each row in the list tells you how many messages and people the chat has, and when you imported it.',
      'If you’re new to Whatool, the empty list explains how to export a chat from WhatsApp with a one-minute video, and lets you try the sample chat right away.',
      'Fixed an issue where tapping “Stop” just as an import started could have no effect.'], None),
    ('2.3', 'October 2026', '2026-10', 'Search, rebuilt from the ground up.',
     'Find the message you’re looking for, fast: we’ve rebuilt search from the ground up.',
     ['Search a chat from the field at the top: you see the whole chat with each match highlighted, and the arrows take you from one match to the next. Tap “Only the results” to see just the matching messages.',
      'Search all your chats at once from the chat list: matching messages are grouped by chat, and tapping one opens the chat right at that message.',
      'Search for several words and Whatool matches them in any order. Put a phrase in quotes to match it exactly.',
      'Tap “Filters” to narrow your search to the people you choose or to a period picked on the calendar. There you can also choose “Any of the words” to find messages that contain at least one of them.',
      'Dark Mode now also covers the screen for sharing from WhatsApp, the progress screen while merging chats, and the chats themselves, with a uniform background and times that are always readable.',
      'Fixed an issue where merging two chats could drop one of two identical messages.'], None),
    ('2.2', 'October 2026', '2026-10', 'Seven new languages, and Dark Mode.',
     'Whatool now speaks your language and adapts to your iPhone.',
     ['New languages: German, French, Portuguese, Turkish, Indonesian, Vietnamese, and Arabic.',
      'Dark Mode: Whatool follows the light or dark appearance you’ve chosen on your iPhone.',
      'In chats you import from now on, message times appear exactly as they do in the chat, whatever time zone you’re in.',
      'A new step-by-step guide shows how to export a chat from WhatsApp, and the Help videos start right away, no download needed.',
      'Merging, importing, and deleting conversations is more reliable.',
      'Text revised throughout the app.'], None),
    ('2.1', 'September 2026', '2026-09', 'Share a chat from WhatsApp and Whatool opens it right away.',
     'Share a chat from WhatsApp and Whatool opens it right away.',
     ['Choose Whatool when you share a chat from WhatsApp and the conversation opens right away, on the latest versions of iOS too.',
      'See the full file name before you load it, so you always know which chat you’re opening.',
      'If a file can’t be read, Whatool tells you straight away instead of leaving you with half a conversation.',
      'Want to recommend Whatool to a friend? From Settings you can share it with any app you like.',
      'More stable on today’s iPhones and iPads.'], None),
    ('2.0', 'September 2026', '2026-09', 'Whatool is back, rebuilt for current iPhones and iPads.',
     'Whatool is back, rebuilt for current iPhones and iPads.',
     ['Reads the export WhatsApp produces today, .zip included.',
      'Dates are read correctly whatever your language, region and time zone.',
      'Search filters apply the moment you set them, from a conversation as well as from the list.',
      'No characters lost from the last line of a file, and attachments keep their sender.',
      'Re-importing a conversation you already have is dramatically faster.',
      'Purchases and restore work again.',
      'The Help videos play again.',
      'In a conversation, the last message is fully visible on every screen size, and renaming yourself updates the screen straight away.',
      'Viber no longer offers a way to export a conversation, so the instructions for it are gone. Viber files you already have still open as before.'], None),
]
STORE_CARD = ('<div class="store-card store-card--big" role="img" aria-label="Whatool on the App Store: Whatool: Saved Chat Search, by Luca Rubin, free on the App Store">'
              '<img src="../comune/icona-whatool.png" alt="" width="128" height="128">'
              '<div><b>Whatool: Saved Chat Search</b><span>Luca Rubin</span><span>Free on the App Store</span><span>iPhone and iPad · 10 languages</span></div></div>')
# two screens when the notes do not fit one (708px of content at 1440x900): about 55 characters a line of 30px, 24px between notes
long_notes = lambda notes: sum(-(-len(n) // 70) * 26 + 16 for n in notes) + 150 > 708
ALT_FILE = C.ALT['file']
vfile = lambda v: f'novita-{v.replace(".", "-")}.html'
NEW_TO = ('New to Whatool?', 'It opens the chats you export from WhatsApp and searches them by word, sender or date. Free for iPhone and iPad.')
def build_news():
    rows = ''.join(f'<li><a href="{vfile(v)}"><b>{v}</b><time datetime="{dt}">{m}</time><span>{line}</span>{ARROW}</a></li>' for v, m, dt, line, *_ in VERSIONS)
    body = f'''<body>
<!-- the news index of direction C (#21): the hero with the app, then the versions since 2.0 as rows, newest first;
     the card of the app in the close. moment: marquee-row in the close. plan: hero 1 · versions 1 · footer 1 -->
{nav('news')}
<main id="top">
{hero('What’s new in Whatool, the chat search app', 'On the App Store since 2014 and rebuilt in 2026. Every version since then, newest first.',
      main='merge', label='Whatool on iPhone: two chats read as one timeline with MERGE', buttons=btn('Download on the App Store', 'en-news-hero') + f'<a class="btn btn--secondary" href="{vfile(VERSIONS[0][0])}">What’s new in {VERSIONS[0][0]}</a>')}
{section('versions', 'Versions', f"""      <div class="grid grid--top">
        <div class="span-6">
          <h2 id="versions-h">Versions since 2.0</h2>
          <ol class="versions" reversed>{rows}</ol>
        </div>
        <div class="span-6 start-7 store-col">{STORE_CARD}</div>
      </div>""")}
</main>
{footer('news', close_langs(*NEW_TO, 'en-news-close'))}
{SCRIPTS}</body>
</html>
'''
    page('novita.html', page_type='news', body=body,
         meta=meta('What’s new in Whatool | Release notes', 'Every version of Whatool since its return in 2026, newest first: search rebuilt, Dark Mode, seven new languages, faster imports.', '/en/news/'))
    for v, m, dt, line, intro, notes, mt in VERSIONS:
        title, desc = mt or (f'Whatool {v}: {line.rstrip(".")}', f'What’s new in Whatool {v} for iPhone and iPad. {line}')
        lis = ''.join(f'<li>{n}</li>' for n in notes)
        body = f'''<body>
<!-- a version page of direction C (#21): the What's New published on the App Store, unchanged but for its last line (the invitation
     to review stays in the app). It reads as an article (the model of the guide, Luca 14-12-2026): one reading column with the
     notes under the title, the app's card held at the side. No capture: the site's captures come from 3.0 (#5). -->
{nav('news')}
<main id="top">
  <section class="hero n-article n-version" data-enter aria-labelledby="hero-h">
    <div class="wrap">
      <div class="grid n-article__grid">
        <article class="n-read span-7">
          <nav class="crumbs t-small" aria-label="Breadcrumb"><a href="novita.html">News</a> › <span>Whatool {v}</span></nav>
          <h1 id="hero-h">What’s new in Whatool {v} for iPhone and iPad</h1>
          <p class="t-small version-date"><time datetime="{dt}">{m}</time></p>
          <p class="hero__lead">{intro}</p>
          <div class="btn-row n-version__btns">{btn('Download on the App Store', 'en-news-hero')}</div>
          <h2 id="notes-h">In this version</h2>
          <ul class="notes">{lis}</ul>
          <p class="n-version__update"><b>Already have Whatool?</b> <a class="link" href="{AS.format('en-news-update')}">Update it from the App Store</a>.</p>
          <p><a class="link back" href="novita.html">All versions</a></p>
        </article>
        <aside class="n-aside span-4 start-9" aria-label="Get Whatool">
          <div class="n-aside__card">
            {U.STORE_CARD}
            {btn('Download on the App Store', 'en-news-aside')}
            <div class="hero__qr"><img src="../comune/qr-app-store-guide.svg" alt="QR code for Whatool on the App Store" width="96" height="96"><p class="t-small">Scan with your iPhone or iPad camera</p></div>
          </div>
        </aside>
      </div>
    </div>
  </section>
</main>
{footer('news', close_langs(NEW_TO[0], 'It opens the chats you export from WhatsApp and searches them on iPhone and iPad. Free, and your chats stay on your device.', 'en-news-close'))}
{SCRIPTS}</body>
</html>
'''
        page(vfile(v), page_type='news', body=body, css=A.ACSS + VCSS, meta=meta(title, desc, f'/en/news/whatool-{v.replace(".", "-")}/', 'article'))

VCSS = '''<style>
  /* the version page read as an article: the hero is the reading column, from the title down to the last note */
  main > section.hero.n-version { height: auto !important; min-height: 0 !important; max-height: none !important; overflow: visible; --h: auto; padding-block: var(--s-9) var(--s-10); }
  main > section.hero.n-version > .wrap { height: auto; display: block; }
  .n-version .n-read h1 { margin-top: var(--s-3); }
  .n-version .version-date { margin-top: var(--s-4); }
  .n-version .hero__lead { margin-top: var(--s-5); }
  .n-version__btns { margin-top: var(--s-6); }
  .n-version .n-read > h2 { margin-top: var(--s-9); }
  .n-version .notes { padding-left: 0; max-width: none; }
  .n-version__update { margin-top: var(--s-7); color: var(--muted); }
  .n-version__update b { color: var(--ink); font-weight: 500; }
  .n-version .back { margin-top: var(--s-5); }
  @media (min-width: 1024px) { .n-version__btns { display: none; } }
</style>'''

# ---------------------------------------------------------------------------- support
def build_support():
    tries = card('How to export a WhatsApp chat on iPhone', 'Tap the chat’s name, then “Export chat”.', 'condividi', 'guida.html', 'span-4') + \
            card('When an exported chat won’t open', 'From the missing “Export chat” to a file Whatool can’t read.', 'importa', G + 'troubleshooting', 'span-4') + \
            card('Whatool FAQ', 'Privacy, importing, the free version and purchases.', 'lista', 'faq.html', 'span-4')
    body = f'''<body>
<!-- support in direction C (#21): «we» is allowed here (fatti.md, «Voce»). No response time is promised.
     The email beside «Report a problem» is the one the app writes. plan: hero 1 · try 1 · report 1 · restore 1 · footer 1 -->
{nav('support', 'supporto.html')}
<main id="top">
{hero('Whatool support for exported WhatsApp chats', 'Most questions already have an answer in the guide or the FAQ. If yours doesn’t, write to us.',
      main='guida-export', label="Whatool’s own Help page in dark mode on iPhone", qr=False,
      buttons='<a class="btn btn--primary" href="#report">Report a problem</a><a class="btn btn--secondary" href="#restore">Restore purchases</a>', proof=False)}
{section('try', 'Start with the guide and FAQ', f"""      <div class="section-head"><h2 id="try-h">Start with the guide and FAQ</h2></div>
      <div class="grid page-cards">
{tries}      </div>""")}
{section('report', 'Report a problem', f"""      <div class="grid grid--top">
        <div class="span-6">
          <h2 id="report-h">Report a problem</h2>
          <p class="t-lead section-lead">The quickest way is from the app: tap Settings, then “Bug report”. The email it opens already includes your iOS and app version.</p>
          <p class="section-lead">You can also write to <a class="link mail" href="mailto:whatool@lucarubin.com">whatool@lucarubin.com</a>. Tell us:</p>
          <ul class="notes"><li>the app version, in Settings → “Version”</li><li>your iPhone or iPad model and its iOS version</li><li>what you did, and what happened instead</li></ul>
        </div>
        <div class="span-6 start-7 n-crops" role="img" aria-label="Whatool’s Settings on iPhone, the end of the list: Recommend Whatool, then Official web site, Bug report and Version"><figure class="n-crop"><img src="../catture/ritaglio-bug.jpg" alt="" loading="lazy" decoding="async"></figure></div>
      </div>""")}
{section('restore', 'Restore your purchases', f"""      <div class="grid grid--top">
        <div class="span-6">
          <h2 id="restore-h">Restore your purchases</h2>
          <p class="t-lead section-lead">On a new iPhone or iPad, or after reinstalling Whatool, open the app and tap Settings (the gear in “Your Chats”), then “Additional features”, then “Restore”. Your purchases come back on the Apple Account you bought them with. If Whatool says there are no purchases to restore, check which Apple Account you’re signed in with.</p>
        </div>
        <div class="span-6 start-7 n-crops" role="img" aria-label="Whatool’s Settings on iPhone with Additional features at the top, and in Additional features the Restore purchases button"><figure class="n-crop"><img src="../catture/ritaglio-impostazioni.jpg" alt="" loading="lazy" decoding="async"></figure><figure class="n-crop"><img src="../catture/ritaglio-ripristina.jpg" alt="" loading="lazy" decoding="async"></figure></div>
      </div>""")}
</main>
{footer('support', close_langs('Your old chats, searchable on iPhone', 'Free for iPhone and iPad, in 10 languages. Made by Luca Rubin, an independent developer, and on the App Store since 2014.', 'en-support-close'))}
{SCRIPTS}</body>
</html>
'''
    page('supporto.html', page_type='support', body=body,
         meta=meta('Whatool support | Help with exported WhatsApp chats', 'Get help with Whatool on iPhone and iPad: guides to try first, how to report a problem, and how to restore your purchases.', '/en/support/'))

# ---------------------------------------------------------------------------- privacy
def build_privacy():
    site_dev = f'<figure class="device device--iphone"><img src="../comune/sito-iphone.jpg" width="390" height="825" alt="" loading="lazy" decoding="async"></figure>'
    body = f'''<body>
<!-- privacy in direction C (#21): the app, then the site, then the invitation as the close (struttura.md §4 and §6).
     «This site» is PROVISIONAL: it depends on #7 and #8. Beside it, this site's own first screen on iPhone. plan: hero 1 · app 1 · site 1 · footer 1 -->
{nav('privacy')}
<main id="top">
{hero('Your chats stay on your device', 'Whatool reads and stores your messages on your iPhone or iPad and sends none of them to a server. No account is needed.',
      main='senza-rete', label='Whatool on iPhone, a chat open and searched for “beach”', qr=False,
      buttons=btn('Download on the App Store', 'en-privacy-hero') + '<a class="btn btn--secondary" href="https://www.iubenda.com/privacy-policy/71611094">Full privacy policy</a>')}
{section('app', 'The app', f"""      <div class="grid grid--top">
        <div class="span-6">
          <h2 id="app-h">The app</h2>
          <div class="faq-list page-cards">
            <div><h3>Your exported chats</h3><p>Whatool imports, reads and searches your exports on your device, and works with no connection. Your messages go to no one, not even the developer.</p></div>
            <div><h3>Ads and statistics in Whatool</h3><p>The free version shows ads through Google AdMob, and the app counts how it is used with Google Firebase. The App Store privacy label lists what they collect: identifiers, approximate location and advertising data. Your chats are not part of it.</p></div>
            <div><h3>Your choices about ads</h3><p>An in-app purchase removes the ads. Where your region asks for consent to ads, you can change it in Settings → “Privacy options”.</p></div>
          </div>
          <p class="section-lead"><a class="link alone" href="https://www.iubenda.com/privacy-policy/71611094">Read the app’s full privacy policy</a></p>
        </div>
        <div class="card card--open span-6 start-7 files-card"><div class="panel stage-device">{cap('file', ALT_FILE)}</div></div>
      </div>""")}
{section('site', 'The Whatool website', f"""      <div class="grid grid--top">
        <div class="span-6">
          <h2 id="site-h">The Whatool website</h2>
          <!-- PROVISIONAL: depends on #7 (Analytics) and #8 (the site's notice) -->
          <p class="t-lead section-lead">This site counts visits and clicks on the App Store button with Google Analytics, only if you agree in the cookie banner. You can change your choice at any time.</p>
          <button type="button" class="btn btn--secondary btn-cookie" data-cookie-settings>Cookie settings</button>
        </div>
        <div class="frame frame--lit frame--split stage-device span-6 start-7" role="img" aria-label="This website on iPhone, its first screen">{site_dev}</div>
      </div>""")}
</main>
{footer('privacy', close_langs('Read and search your exported chats on iPhone and iPad', 'Your chats are never sent to a server.', 'en-privacy-close'))}
{SCRIPTS}</body>
</html>
'''
    page('privacy.html', page_type='privacy', body=body,
         meta=meta('Whatool privacy: your chats stay on your device', 'Whatool reads and stores your WhatsApp chats on your iPhone or iPad and sends none of them to a server. What the app and this site collect, and your choices.', '/en/privacy/'))

# ---------------------------------------------------------------------------- legal
def build_legal():
    body = f'''<body>
<!-- legal notes in direction C (#21). plan: hero 1 · notes 1 · footer 1 -->
{nav('legal')}
<main id="top">
{hero('Legal notes for the Whatool chat app', 'Trademarks, license and credits for the Whatool website.',
      main='lista', label='The chat list of Whatool on iPhone, in dark mode', qr=False,
      buttons=btn('Download on the App Store', 'en-legal-hero'))}
{section('notes', 'Trademarks, license and credits', f"""      <div class="grid grid--top">
        <div class="span-6">
          <h2 id="notes-h">Trademarks, license and credits</h2>
          <div class="faq-list page-cards legal-list">
            <div><h3>WhatsApp, LINE and Apple trademarks</h3><p>WhatsApp and LINE are trademarks of their respective owners. Whatool is an independent app: it is not affiliated with, endorsed or sponsored by WhatsApp or LINE.</p>
          <p>Apple, the Apple logo, App Store, iPhone and iPad are trademarks of Apple Inc., registered in the U.S. and other countries.</p>
          <p>Own a trademark named on this website and see a problem? Write to <a class="link" href="mailto:whatool@lucarubin.com">whatool@lucarubin.com</a> and we’ll look at it.</p></div>
            <div><h3>Whatool website license</h3><p>The code of this website is released under the MIT License. The texts, pictures and the Whatool brand are not: all rights reserved. <a class="link" href="https://github.com/luca86r/whatool-site">The source is on GitHub.</a></p></div>
            <div><h3>Who makes Whatool</h3><p>Whatool and this website are made by Luca Rubin, an independent developer. Contact: <a class="link" href="mailto:whatool@lucarubin.com">whatool@lucarubin.com</a>.</p></div>
          </div>
        </div>
        <div class="span-6 start-7 store-col">{STORE_CARD}
          <div class="faq-list page-cards legal-list">
            <div><h3>Fonts on the Whatool website</h3><p>Type: Manrope and JetBrains Mono, under the SIL Open Font License.</p></div>
          </div>
        </div>
      </div>""")}
</main>
{footer('legal', close_langs('Your old chats, searchable on iPhone', 'Free for iPhone and iPad, in 10 languages. Made by Luca Rubin, an independent developer, and on the App Store since 2014.', 'en-legal-close'))}
{SCRIPTS}</body>
</html>
'''
    page('legale.html', page_type='legal', body=body,
         meta=meta('Legal notes | Whatool', 'Trademarks, license and credits for the Whatool website.', '/en/legal/'))

# ---------------------------------------------------------------------------- 404
EXTRA404 = '''
        <ul class="links-404"><li><a class="link" href="guida.html">How to export a WhatsApp chat on iPhone</a></li><li><a class="link" href="guida-indice.html">Guide</a></li><li><a class="link" href="faq.html">Whatool FAQ</a></li><li><a class="link" href="index.html">Home</a></li></ul>'''
def build_404():
    body = f'''<body>
<!-- the 404 of direction C (#21). plan: hero 1 · footer 1 -->
{nav('404')}
<main id="top">
{hero('This page isn’t here, but the Whatool chat guide is', 'The address may be old or mistyped. Try one of these:',
      main='cerca-chat', label='Whatool on iPhone, a chat searched for “beach”', qr=False,
      extra=EXTRA404, proof=False,
      buttons=btn('Download on the App Store', 'en-404-hero'))}
</main>
{footer('404', close_langs('Looking for a way to read an exported chat?', 'Whatool opens it on your iPhone or iPad, free.', 'en-404-close'))}
{SCRIPTS}</body>
</html>
'''
    page('404.html', page_type='404', body=body, moments=(),
         meta=meta('Page not found | Whatool', 'This page isn’t here. Try the guide, the Whatool FAQ or the home.', '/404'))

if __name__ == '__main__':
    build_guide_index(); build_faq(); build_news(); build_support(); build_privacy(); build_legal(); build_404()
    print('c pagine ok')
