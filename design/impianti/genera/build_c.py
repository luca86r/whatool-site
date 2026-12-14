import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ui import *; from head import *
import build_b as B
IMP = B.IMP; D = IMP + 'c/'
FONT = 'https://fonts.googleapis.com/css2?family=Manrope:wght@400..700&family=JetBrains+Mono:wght@400..500&display=swap'
ATTRS = 'data-type="software" data-radius="round" data-ground="sage" data-buttons="pill" data-motion'
def root_c():
    t = open(IMP + '.taste-skill/c.root.txt').read()
    return t[t.index(':root'):t.index('</style>')].rstrip()
import re
nav = lambda page: nav_menu(B.nav(page).replace('<header class="nav">', '<header class="nav nav--centre">', 1))
def footer(page, cta):
    return B.footer(page, cta).replace('class="footer closing footer--dark ground-inverse"', 'class="footer closing footer--statement"', 1)
LANGS = ['English', 'Italiano', 'Deutsch', 'Español', 'Français', 'Português', 'Türkçe', 'Tiếng Việt', 'Bahasa Indonesia', '<span lang="ar">العربية</span>']
def close(h2, line, ct):
    items = ''.join(f'<li>{l}</li>' for l in LANGS)
    return f'''    <div class="closing__cta close--type">
      <div class="section-head">
        <h2 id="close-h">{h2}</h2>
        <p>{line}</p>
      </div>
      <div class="close__row"><a class="btn btn--primary" href="{AS.format(ct)}">Download on the App Store{ARROW}</a>
        <div class="hero__qr close__qr"><img src="../comune/qr-app-store.svg" alt="QR code for Whatool on the App Store" width="96" height="96"><p class="t-small">Scan with your iPhone or iPad camera</p></div></div>
      <div class="close__langs" data-moment="marquee-row" data-moment-opts='{{"speed": 30}}' aria-label="The ten languages of Whatool">
        <ul class="mo-mq__track">{items}</ul>
      </div>
    </div>'''

# The app's own captures (whatool-swift#537), taken by its capture plan and fetched by catture.py: dark, English,
# the showcase chats. Each is named by what it shows; a new capture with the same name goes in without touching the page.
CAT = '../catture/'
REL_CAP = {'open': 'lista', 'search': 'filtri', 'old': 'cerca-tutte'}
DEV = {'iPhone18ProMax': ('iphone', 780, 1694), 'iPadPro13M5': ('ipad', 1200, 1600)}
def cap(name, alt='', d='iPhone18ProMax', cls='', eager=False):
    kind, w, h = DEV[d]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<figure class="device device--{kind}{" " + cls if cls else ""}"><img src="{CAT}{name}__{d}.jpg" width="{w}" height="{h}" alt="{alt}" {load} decoding="async"></figure>'
def rec(name, label, d='iPhone18ProMax', cls=''):
    kind = DEV[d][0]
    return (f'<figure class="device device--{kind}{" " + cls if cls else ""}"><video data-app-video src="{CAT}{name}__{d}.mp4" poster="{CAT}{name}__{d}.jpg" '
            f'width="720" height="1564" muted loop playsinline preload="none" aria-label="{label}"></video></figure>')
ALT = {
    'cerca-chat': 'Whatool on iPhone in dark mode: the Family chat searched for “beach”, four messages found across two years, each match highlighted',
    'condividi': 'The iPhone share sheet for WhatsApp Chat - Family.zip, with Import to Whatool among the actions',
    'lista': 'Your Chats in Whatool: the Family chat just imported at the top, ready to open',
    'senza-rete': 'Whatool on iPhone, the Family chat searched for “beach”',
    'file': 'Four WhatsApp chat exports kept in the Files app: Family, Lisbon 2026, Mom and Thursday soccer',
    'gratis': 'The free version of Whatool: three chats ready to open, the others waiting for the chat limit to be lifted',
    'guida-export': 'Whatool’s own Help page in dark mode: export a chat from WhatsApp in five steps',
    'importa': 'Import to Whatool: the file WhatsApp Chat - Family.zip, 17 KB, and the arrow button',
    'filtri': 'Search filters in Whatool: people and period',
    'cerca-tutte': 'A search for “beach” across all chats in Whatool, grouped by chat',
}
def nav_menu(html):
    # the menu cards show the app too: the top of a capture, cut by the card
    for old, name in (('<div class="wt-file"><span class="wt-file__ic" aria-hidden="true"></span><span><b>WhatsApp Chat - Family.zip</b><small>ZIP archive</small></span></div>', 'importa'),
                      ('<div class="wt-acts"><div class="wt-act is-on"><span>Import to Whatool</span><img src="../comune/icona-whatool.png" alt=""></div></div>', 'condividi'),
                      (None, 'filtri')):
        if old is None:
            html = re.sub(r'<div class="ui ui-whatool wt menu-ui"><div class="wt-search">.*?</div></div></div>', lambda m: f'<div class="stage-device menu-dev">{cap("filtri")}</div></div>', html, count=1, flags=re.S)
        else:
            html = html.replace(f'<div class="ui ui-whatool wt menu-ui">{old}</div>', f'<div class="stage-device menu-dev">{cap(name)}</div>')
    return html

# Every link of the menu and the footer goes to a page that exists (struttura.md §3, #5): the pages of #21.
PAGES = {'guide': 'guida-indice.html', 'article': 'guida.html', 'faq': 'faq.html', 'support': 'supporto.html', 'news': 'novita.html',
         'privacy': 'privacy.html', 'legal': 'legale.html'}
def site_links(html, here=None):
    html = re.sub(r'(<a class="nav__link" href=")(?:guida\.html|#top)(")', r'\1guida-indice.html\2', html)
    html = re.sub(r'(<a class="menu-card span-4" href=")(?:guida\.html|#top)(")', r'\1guida.html\2', html)
    html = re.sub(r'href="(?:index\.html)?#faq"', 'href="faq.html"', html)
    html = re.sub(r'href="(?:index\.html)?#privacy"', 'href="privacy.html"', html)
    html = html.replace('<a class="nav__link" href="mailto:whatool@lucarubin.com">Support</a>', '<a class="nav__link" href="supporto.html">Support</a>')
    html = html.replace('<li><a href="mailto:whatool@lucarubin.com">Support</a></li>', '<li><a href="supporto.html">Support</a></li>')
    html = html.replace('<li><a href="#top">Export on iPhone</a></li>', '<li><a href="guida.html">Export on iPhone</a></li>')
    html = html.replace('<li><a href="#contact">News</a></li>', '<li><a href="novita.html">News</a></li>')
    html = html.replace('<li><a href="#contact">Legal</a></li>', '<li><a href="legale.html">Legal</a></li>')
    # not a page: the button that opens the cookie preferences again (#8)
    html = html.replace('<li><a href="#contact">Cookie settings</a></li>', '<li><button type="button" class="footer__cookie" data-cookie-settings>Cookie settings</button></li>')
    html = html.replace(' aria-current="page"', '')
    if here:
        html = re.sub(rf'(<a class="nav__link" href="{re.escape(here)}")', r'\1 aria-current="page"', html, count=1)
    return html
LINK_CSS = """<style>
  .footer__cookie { all: unset; cursor: pointer; color: inherit; font: inherit; }
  .footer__cookie:hover { text-decoration: underline; text-underline-offset: 3px; }
  .footer__cookie:focus-visible { outline: 2px solid var(--ink); outline-offset: 3px; border-radius: 2px; }
</style>"""

dev_head = lambda h: h.replace('<link rel="stylesheet" href="../comune/whatool-ui.css">', '<link rel="stylesheet" href="../comune/whatool-ui.css">\n<link rel="stylesheet" href="../comune/dispositivo.css">', 1)
VIDEO_JS = '<script type="module" src="../comune/video.js"></script>\n'

CSS = '''<style>
  .nav__logo img { width: 28px; height: 28px; border-radius: 7px; }
  :is(a, button, summary):focus-visible { outline: 2px solid var(--ink); outline-offset: 3px; }
  .section-lead, .section-link { margin-top: var(--s-5); } .section-lead + p { margin-top: var(--s-4); }
  .menu-ui { padding: 16px 16px 0; display: grid; gap: 8px; } .menu-ui .wt-search { background: transparent; padding: 0; }
  /* hero: the collage on a dark stage, the iPhone searching, the share sheet laid over its corner */
  .hero__proof { margin-top: var(--s-5); color: var(--ink); font-size: var(--t-small); }
  .hero__qr { display: flex; align-items: center; gap: var(--s-4); margin-top: var(--s-6); }
  .hero__qr img { width: 80px; height: 80px; border-radius: 10px; background: #fff; padding: 4px; } .hero__qr p { max-width: 16ch; }
  .hero__art { background: radial-gradient(70% 60% at 30% 20%, color-mix(in oklab, var(--accent) 30%, var(--bg)), transparent 70%), radial-gradient(60% 50% at 90% 100%, color-mix(in oklab, var(--accent) 12%, var(--surface)), transparent 70%), var(--surface); }
  .hero__art > .ly-piece--main.phone-piece { width: auto; left: 8%; bottom: var(--s-7); background: none; overflow: visible; border-radius: 0; }
  .hero__art .phone-piece .device { height: 100%; width: auto; }
  .hero__art > .ly-piece--note { right: var(--s-5); bottom: var(--s-7); width: 180px; z-index: 2; background: none; overflow: visible; }
  .hero__art .ly-piece--note .device { width: 100%; }
  @media (min-width: 1024px) and (max-width: 1279px) { .hero__qr { display: none; } .hero__art > .ly-piece--note { display: none; } }
  @media (max-width: 1023px) { .hero__qr { display: none !important; } .hero__art > .ly-piece--note { display: none; } .hero__art > .ly-piece--main.phone-piece { left: 50%; transform: translateX(-50%); } .footer__legal { justify-content: flex-start; } }
  @media (max-width: 639px) { .hero .btn--secondary { display: none; }
    .hero__art { overflow: hidden; -webkit-mask-image: linear-gradient(#000 calc(100% - 48px), transparent); mask-image: linear-gradient(#000 calc(100% - 48px), transparent); }
    .hero__art > .ly-piece--main.phone-piece { top: var(--s-5); bottom: auto; width: 66%; }
    .hero__art .phone-piece .device { width: 100%; height: auto; } }
  /* home hero: three iPhones fanned out, the open chat in front (Luca chose C, #21) */
  #hero-h { font-size: calc(var(--ly-h1-col) * .94); text-wrap: balance; }
  .hero__art--fan > .ly-piece { background: none; overflow: visible; border-radius: 0; height: auto; }
  .hero__art--fan .device { width: 100%; height: auto; }
  .hero__art--fan > .fan__main { left: 50%; top: 5%; width: 40%; margin-left: -20%; z-index: 2; }
  .hero__art--fan > .fan__side { top: 16%; width: 32%; }
  .hero__art--fan > .fan__side--l { left: 4%; } .hero__art--fan > .fan__side--r { right: 4%; left: auto; }
  @media (max-width: 1023px) { .hero__art--fan > .fan__side--l, .hero__art--fan > .fan__main { display: none; } .hero__art--fan > .ly-piece.fan__side--r { display: block; left: 50%; right: auto; top: var(--s-5); width: 66%; transform: translateX(-50%); } }
  /* how: one stage holding the three screens of the flow, the three steps under it */
  .flow { margin-top: var(--s-7); height: 430px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); overflow: hidden;
    -webkit-mask-image: linear-gradient(#000 calc(100% - 56px), transparent); mask-image: linear-gradient(#000 calc(100% - 56px), transparent); }
  .flow::before { display: none; }
  .flow { padding: 0; column-gap: 0; }
  .flow__cell { grid-row: 1; width: 100%; height: 100%; display: flex; justify-content: center; padding-top: 40px; overflow: hidden; }
  .flow .device { --dev-w: 250px; }
  .flow > :nth-child(1) { grid-column: 1; } .flow > :nth-child(2) { grid-column: 2; } .flow > :nth-child(3) { grid-column: 3; }
  @media (max-width: 1023px) { .flow > :nth-child(1) { grid-column: 1; } .flow > :nth-child(2) { grid-column: 2; } }
  @media (max-width: 639px) { .flow > :nth-child(1) { grid-column: 1; } }
  .flow-steps { list-style: none; margin: var(--s-6) 0 0; padding: 0; counter-reset: f; }
  .flow-steps li { counter-increment: f; display: grid; gap: var(--s-2); }
  .flow-steps li::before { content: "0" counter(f); font: 500 var(--t-small)/1 var(--font-mono); color: var(--accent); }
  .flow-steps h3 { font-size: var(--t-lead); font-weight: 600; }
  @media (max-width: 1023px) { .flow { grid-template-columns: repeat(2, minmax(0, 1fr)); height: 420px; } .flow > :nth-child(3) { display: none; } }
  @media (max-width: 639px) { .flow { grid-template-columns: 1fr; height: 300px; } .flow__cell { padding-top: 28px; } .flow > :nth-child(2) { display: none; } .flow-steps { row-gap: var(--s-5); } }
  /* phone frames */
  .frame.stage-device { display: flex; justify-content: center; padding-top: 56px; -webkit-mask-image: linear-gradient(#000 calc(100% - 64px), transparent); mask-image: linear-gradient(#000 calc(100% - 64px), transparent); }
  .frame.stage-device { height: 600px; overflow: hidden; } .frame.stage-device .device { --dev-w: min(320px, 72%); }
  @media (max-width: 1023px) { .frame.stage-device { height: 560px; padding-top: 48px; margin-top: var(--s-7); } }
  @media (max-width: 639px) { .frame.stage-device { height: 380px; padding-top: 32px; } .frame.stage-device .device { --dev-w: 220px; } }
  /* keep and price: the files and the free version on open cards */
  .card.card--open.files-card > .panel, .card.card--open.price-card > .panel { margin-top: 0; }
  .files-card > .panel, .price-card > .panel { height: var(--p-h); overflow: hidden; }
  .files-card > .panel { --p-h: 560px; padding: 48px 0 0; } .files-card .device { --dev-w: 280px; }
  /* the free version: the list at the free limit, three chats ready and the rest waiting, cut by the stage's lower edge like the files card */
  .price-card .panel { --p-h: 600px; padding: 48px 0 0; } .price-dev .device { --dev-w: 400px; }
  @media (max-width: 1023px) { .files-card, .price-card { margin-top: var(--s-7); } .price-card .panel { --p-h: 520px; } .price-dev .device { --dev-w: 340px; } }
  @media (max-width: 639px) { .files-card > .panel { --p-h: 320px; padding-top: 32px; } .files-card .device { --dev-w: 200px; } .price-card .panel { --p-h: 340px; padding-top: 32px; } .price-dev .device { --dev-w: 230px; } }
  /* the menu cards: the top of a capture */
  .menu-card .panel.stage-device, .menu-card .panel:has(> .stage-device) { overflow: hidden; }
  .menu-card .panel:has(> .menu-dev) { position: relative; }
  .menu-dev { --stage-top: 14px; position: absolute; inset: 0; } .menu-dev .device { --dev-w: 150px; }
  @media (max-width: 1279px) { #keep, #search { --g-screen: 100svh; align-content: start; } }
  /* questions */
  .store-card { display: flex; gap: var(--s-5); align-items: center; margin-top: var(--s-7); padding: var(--s-5); border-radius: var(--r-lg); background: var(--surface); }
  .store-card img { width: 96px; height: 96px; border-radius: 22px; flex: none; }
  .store-card b { display: block; font-weight: 600; font-size: var(--t-card); }
  .store-card span { display: block; font-size: var(--t-small); color: var(--muted); }
  #faq .faq__item p { font-size: var(--t-lead); line-height: 1.5; }
  /* the close: on the lit slab, the app's green button, the ten languages running under it */
  .footer--statement.closing { padding-top: var(--s-8); }
  @media (min-width: 1280px) { #faq { display: flex; flex-direction: column; justify-content: center; } }
  .footer--statement { --action: var(--p-action); --action-ink: var(--p-action-ink); }
  .close__row { display: flex; align-items: center; gap: var(--s-7); } .close__row > .btn { flex: none; } @media (max-width: 639px) { .close__row > .btn { flex: 1 1 auto; min-width: 0; } } @media (min-width: 1024px) { .close__row { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--gutter); } .close__row > .btn { grid-column: 1 / span 4; justify-self: start; } .close__row > .close__qr { grid-column: 5 / span 4; } } .close__qr { margin-top: 0; flex: none; } .close__qr img { width: 96px; height: 96px; }
  @media (max-width: 1023px) { .close__qr { display: none !important; } }
  .close__langs { margin-top: var(--s-7); margin-bottom: var(--s-7); min-width: 0; max-width: 100%; }
  footer.closing > .wrap > *, .closing__cta { min-width: 0; }
  .close__langs .mo-mq__track { font-size: clamp(22px, 1.4vw + 14px, 34px); color: var(--ink); }
</style>'''

def build_home():
    h = head(v='c', html_attrs=ATTRS, font_href=FONT, root_block=root_c(), theme='#0b0d0a', moments=['marquee-row'], **HOME_META)
    flow_steps = ''.join(f'<li class="span-4"><h3>{t}</h3><p>{p}</p></li>' for t, p in HOW)
    body = f'''<body>
<!-- type: software (an iPhone and iPad app; site-kind software)
     deal: hero collage (dealt; its h1 holds 48 characters and the approved h1 has 44), nav centre, close type,
           footer statement (the lit slab), rhythm space, buttons pill (re-dealt: solid was B's), mark: the app icon, radius round
     palette: dealt for the trade, dark: a near-black ground #0b0d0a, light ink #f2f4ef, the app's brand green #46c832 as the
           accent and the action; type Manrope + JetBrains Mono at scale 0.97. The app's own dark mode in every screen
     grounds (pick.mjs, dark; the first deal gave the hero bg-field, which is B's: dealt again): search bg-band, keep bg-dots
     moment: marquee-row, the app's ten languages running under the closing button
     plan, at 1440x900: hero 1 · how (the flow) 1 · privacy 1 · search (band) 1 · keep 1 · merge 1 · faq 1 (price taken out, 11-12-2026: no ads or purchases on the pages that sell) · footer 1 -->
{nav('home')}
<main id="top">
  <section class="hero hero--collage" data-enter aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text grid hero__grid">
      <div class="hero__text span-5">
        <h1 id="hero-h">Search your exported WhatsApp chats on iPhone</h1>
        <p class="hero__lead">Open the file WhatsApp makes when you export a chat, and search years of messages by word, sender or date. No account, no upload, and it works offline.</p>
        <!-- the primary stands in for Apple's official "Download on the App Store" badge, which goes in at #4 -->
        <div class="btn-row">{btn('Download on the App Store', 'en-home-hero')}<a class="btn btn--secondary" href="guida.html">See how to export a chat</a></div>
        <p class="hero__proof">Free on the App Store · iPhone and iPad · Chats stay on your device</p>
        <div class="hero__qr"><p class="t-small">Scan with your iPhone or iPad camera</p><img src="../comune/qr-app-store.svg" alt="QR code for Whatool on the App Store" width="80" height="80"></div>
      </div>
      <div class="hero__art hero__art--fan span-6 start-7" role="img" aria-label="Whatool in dark mode on three iPhones: the chat list with Family just imported, the Family chat open, and a search for “beach” across all chats">
        <div class="ly-piece fan__side fan__side--l" aria-hidden="true">{cap('lista')}</div>
        <div class="ly-piece fan__side fan__side--r" aria-hidden="true">{cap('cerca-tutte')}</div>
        <div class="ly-piece ly-piece--main fan__main" aria-hidden="true">{cap('chat', eager=True)}</div>
      </div>
    </div></div>
  </section>

  <section class="section" id="how" aria-labelledby="how-h">
    <div class="wrap">
      <h2 id="how-h">From WhatsApp to Whatool in three steps</h2>
      <div class="frame frame--lit flow" role="img" aria-label="The three steps on iPhone: the share sheet with Import to Whatool, the Family chat imported at the top of the list, and the search filters for people and period">
        <div class="flow__cell">{cap('condividi')}</div>
        <div class="flow__cell">{cap('lista')}</div>
        <div class="flow__cell">{cap('filtri')}</div>
      </div>
      <ol class="grid flow-steps">{flow_steps}</ol>
    </div>
  </section>

  <section class="section" id="privacy" aria-labelledby="privacy-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="privacy-h">Your chats stay on your iPhone</h2>
          <p class="t-lead section-lead">Whatool reads and stores your messages on your iPhone or iPad and sends none of them to a server. It needs no account, and your chats open even with no connection, on a plane or abroad.</p>
          <p class="section-link"><a class="link" href="privacy.html">Read the privacy details</a></p>
        </div>
        <div class="frame frame--lit frame--split stage-device span-6 start-7">
          {cap('senza-rete', ALT['senza-rete'])}
        </div>
      </div>
    </div>
  </section>

  <section class="section bg-band bg-bleed" id="search" aria-labelledby="search-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="search-h">Search by word, sender and date</h2>
          <p class="t-lead section-lead">Filters combine, so one search can ask for every message one person sent in June 2019 that mentions “keys”. Jump straight to a day instead of scrolling back through years.</p>
          <p>Search one chat, or all of them at once.</p>
        </div>
        <div class="frame frame--split stage-device span-6 start-7">
          {rec('video-cerca', 'Recording of Whatool on iPhone: “beach” typed in the search of the Family chat, the matches highlighted as they appear')}
        </div>
      </div>
    </div>
  </section>

  <section class="section bg-dots" id="keep" aria-labelledby="keep-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="keep-h">A copy that outlives the phone</h2>
          <p class="t-lead section-lead">The chat with someone you miss, the group from a trip. Export them before you change phone, keep the files in Files or iCloud Drive, and Whatool opens them on any iPhone or iPad, years later.</p>
        </div>
        <div class="card card--open span-6 start-7 files-card">
          <div class="panel stage-device">{cap('file', ALT['file'])}</div>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="merge" aria-labelledby="merge-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="merge-h">MERGE puts several chats on one timeline</h2>
          <p class="t-lead section-lead">A trip planned in the group chat, in a side chat and with your sister reads as one conversation, in order. Every message keeps the sender and the time written in the export.</p>
        </div>
        <div class="frame frame--lit frame--square stage-device span-6 start-7">
          {rec('video-merge', 'Recording of Whatool on iPhone: two chats chosen with MERGE, then read as one timeline')}
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="faq" aria-labelledby="faq-h">
    <div class="wrap">
      <div class="grid">
        <div class="span-5">
          <h2 id="faq-h">Questions about Whatool</h2>
          <p class="section-link"><a class="link" href="mailto:whatool@lucarubin.com">See all questions</a></p>
          {STORE_CARD}
        </div>
        <div class="faq span-6 start-7">{FAQ_HTML}</div>
      </div>
    </div>
  </section>
</main>
{footer('home', close('Your old chats, searchable on iPhone', 'Free on the App Store for iPhone and iPad. Try the sample chat first, then bring in your own. Made by Luca Rubin, an independent developer, on the App Store since 2014.', 'en-home-close'))}
{SCRIPTS}</body>
</html>
'''
    body = body.replace('<a class="link" href="mailto:whatool@lucarubin.com">See all questions</a>', '<a class="link" href="faq.html">See all questions</a>')
    open(D + 'index.html', 'w').write(dev_head(h) + CSS + '\n' + LINK_CSS + '\n' + site_links(body.replace(SCRIPTS, SCRIPTS + VIDEO_JS)))

if __name__ == '__main__':
    build_home(); print('c ok')

GCSS = '''<style>
  .crumbs { color: var(--muted); margin-bottom: var(--s-5); } .crumbs a { color: var(--ink); text-decoration: underline; text-decoration-color: var(--line-strong); text-underline-offset: 3px; }
  .hero__install { margin-top: var(--s-5); max-width: 52ch; }
  @media (max-width: 639px) { .crumbs { margin-bottom: var(--s-2); } .hero__install { margin-top: var(--s-4); font-size: var(--t-small); } }
  .rel-dev { --stage-top: 28px; position: absolute; inset: 0; } .rel-dev .device { --dev-w: min(62%, 240px); }
  @media (min-width: 1024px) { .frame--lit.who-frame { --ratio: 100%; } }
  @media (min-width: 1024px) and (max-width: 1279px) { .frame--lit.who-frame { --ratio: 125%; } }
  @media (min-width: 640px) and (max-width: 1023px) { #contains .txt-stage { --ratio: 110%; } #contains .txt-stage .wt-txt { width: min(100%, 560px); } }
  @media (max-width: 639px) { .hero__art { margin-top: var(--s-4); } }
  @media (min-width: 1024px) { #contains .frame { --ratio: 0px; } #contains .txt-stage { height: 560px; } }
</style>'''

def build_guide():
    h = head(v='c', html_attrs=ATTRS, font_href=FONT, root_block=root_c(), theme='#0b0d0a', moments=['iris-opens'], **GUIDE_META)
    rel = ''.join(f'''        <article class="card card--open span-4">
          <div class="panel panel--top" aria-hidden="true"><div class="stage-device rel-dev">{cap(REL_CAP[k])}</div></div>
          <h3><a href="{B.REL_HREF[k]}">{t}</a></h3>
        </article>
''' for t, k in RELATED)
    body = f'''<body>
<!-- the guide article of direction C, the same deal as its home: hero collage, nav centre, close type, footer statement,
     rhythm space, buttons pill in the app's green, Manrope, the app's dark mode in every screen.
     moment (dealt for this page): iris-opens on #contains, the lit section the page opens into.
     Inside WhatsApp the steps are told in words only (struttura.md, decision 3): the pictures are iOS and Whatool.
     plan, at 1440x900: hero 1 · steps 1 · contains (lit, iris) 1 · open 1 · backup 1 · missing 1 · related 1 · footer 1 -->
{nav('guide')}
<main id="top">
  <section class="hero hero--collage" data-enter aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text grid hero__grid">
      <div class="hero__text span-5">
        <nav class="crumbs t-small" aria-label="Breadcrumb"><a href="#top">Guide</a> › <span>Get your chats out of WhatsApp</span></nav>
        <h1 id="hero-h">How to export a WhatsApp chat on iPhone</h1>
        <p class="hero__lead">Open the chat in WhatsApp, tap its name at the top, scroll down and tap “Export chat”. Choose whether to include media, then pick where the file goes.</p>
        <p class="hero__install">Want to read and search the chat on your iPhone? <a class="link" href="{AS.format('en-guide-inline')}">Install Whatool first</a>, and “Import to Whatool” appears in the share sheet at step 5.</p>
        <!-- the primary stands in for Apple's official "Download on the App Store" badge, which goes in at #4 -->
        <div class="btn-row">{btn('Download on the App Store', 'en-guide-hero')}<a class="btn btn--secondary" href="#steps">See the five steps</a></div>
        <div class="hero__qr"><p class="t-small">Scan with your iPhone or iPad camera</p><img src="../comune/qr-app-store-guide.svg" alt="QR code for Whatool on the App Store" width="80" height="80"></div>
      </div>
      <div class="hero__art span-6 start-7" role="img" aria-label="Whatool’s own Help page in dark mode on iPhone, the export in five steps; beside it, Import to Whatool with the file WhatsApp makes, WhatsApp Chat - Family.zip">
        <div class="ly-piece ly-piece--main phone-piece" aria-hidden="true">
          {cap('guida-export', eager=True)}
        </div>
        <div class="ly-piece ly-piece--note" aria-hidden="true">
          {cap('importa')}
        </div>
      </div>
    </div></div>
  </section>

  <section class="section" id="steps" aria-labelledby="steps-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="steps-h">Export a chat, step by step</h2>
          {STEPS_OL}
        </div>
        <div class="frame frame--lit frame--split stage-device span-6 start-7">
          {cap('condividi', 'Step 5 on iPhone: the share sheet for WhatsApp Chat - Family.zip, with Import to Whatool among the actions')}
        </div>
      </div>
    </div>
  </section>

  <section class="section ground-inverse" id="contains" data-moment="iris-opens" data-moment-opts='{{"from": "base"}}' aria-labelledby="contains-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="contains-h">What the export contains</h2>
          <p class="section-lead">WhatsApp makes a <code>.zip</code> file named after the chat, such as “WhatsApp Chat - Family.zip”. Inside is a text file with the messages, each with its sender and the time it was sent, and the media too if you chose to include them. View once messages are not exported.</p>
          <p>The file is a copy. Deleting the chat in WhatsApp later leaves the export as it is.</p>
        </div>
        <div class="frame frame--square txt-stage span-6 start-7" role="img" aria-label="The Family export opened as plain text: one line per message, with the date, the time, the sender and the words">
          {txt(5)}
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="open" aria-labelledby="open-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="open-h">Open the export in Whatool</h2>
          <p class="t-lead section-lead">Opened in Files, the export is one long text file. Whatool turns it back into a readable chat on your iPhone or iPad and searches it by word, sender or date. Install it, then tap “Import to Whatool” at step 5; if it is not listed, tap “Edit Actions…” and add it. Already saved the file? Share it from Files the same way.</p>
          <p class="card-proof">Free on the App Store · the chat stays on your device</p>
          <div class="btn-row">{btn('Download on the App Store', 'en-guide-inline')}</div>
        </div>
        <div class="frame frame--lit frame--split stage-device span-6 start-7">
          {rec('video-importa', 'Recording on iPhone: the share sheet, Import to Whatool, the arrow, and the Family chat appears in Whatool')}
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="backup" aria-labelledby="backup-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="backup-h">Export or backup</h2>
          <p class="t-lead section-lead">A WhatsApp backup restores your chats into WhatsApp when you change or lose your phone. An export is a text file of one chat: WhatsApp can't import it back, but you can keep it, open it and search it.</p>
        </div>
        <div class="card card--open span-6 start-7 files-card">
          <div class="panel stage-device">{cap('file', ALT['file'])}</div>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="missing" aria-labelledby="missing-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="missing-h">When “Export chat” is missing</h2>
          <p class="t-lead section-lead">The chat probably has Restricted chat turned on, called Advanced chat privacy in earlier versions of WhatsApp. While it is on, nobody in the chat can export it. In a group, an admin can turn it on or off; in a chat between two people, either of you can.</p>
        </div>
        <div class="frame frame--lit frame--square who-frame span-6 start-7">
          <div class="ui ui-whatool wt wt--dark" role="img" aria-label="Who can turn Restricted chat on or off: in a group, an admin; in a chat between two people, either of you">{who_can()}</div>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="related" style="--hm: 2" aria-labelledby="related-h">
    <div class="wrap">
      <div class="section-head"><h2 id="related-h">Related guides</h2></div>
      <div class="grid">
{rel}      </div>
    </div>
  </section>
</main>
{footer('guide', B.close_type('Read and search your exported chat on iPhone and iPad', 'Free, and the chat stays on your device.', 'en-guide-close'))}
{SCRIPTS}</body>
</html>
'''
    css = CSS + '\n' + B.GUIDE_CSS.replace('.who-frame > .wt {', '.who-frame > .wt {') + '\n' + GCSS
    body = body.replace('<nav class="crumbs t-small" aria-label="Breadcrumb"><a href="#top">Guide</a>', '<nav class="crumbs t-small" aria-label="Breadcrumb"><a href="guida-indice.html">Guide</a>')
    open(D + 'guida.html', 'w').write(dev_head(h) + css + '\n' + LINK_CSS + '\n' + site_links(body.replace(SCRIPTS, SCRIPTS + VIDEO_JS), 'guida-indice.html'))

if __name__ == '__main__':
    build_guide(); print('c guide ok')

if __name__ == '__main__':
    # the home and the article approved on 12-12-2026 are built on top of these two and replace them (#21)
    import build_nuova, build_articolo
    build_nuova.build(); build_articolo.build(); print('home and article ok')
