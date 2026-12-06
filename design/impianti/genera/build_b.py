import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ui import *; from head import *
IMP = os.path.join(HERE, '..', '')
D = IMP + 'b/'
FONT = 'https://fonts.googleapis.com/css2?family=Host+Grotesk:wght@400..700&family=JetBrains+Mono:wght@400..500&display=swap'
ATTRS = 'data-type="software" data-radius="soft" data-ground="sage" data-buttons="solid" data-motion'
CHEV = '<svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5l3 3 3-3" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
LOGO = '<a class="nav__logo" href="{top}"><img src="../comune/icona-whatool.png" alt="" width="28" height="28">Whatool</a>'

def nav(page):
    g = 'guida.html' if page == 'home' else '#top'
    h = '' if page == 'home' else 'index.html'
    return f'''<header class="nav">
  <div class="wrap nav__bar">
    <a class="skip-link" href="#top">Skip to content</a>
    {LOGO.format(top='#top' if page == 'home' else 'index.html')}
    <nav class="nav__links" aria-label="Main">
      <div class="nav__item">
        <a class="nav__link" href="{g}"{' aria-current="page"' if page == 'guide' else ''}>Guide {CHEV}</a>
        <div class="nav__menu">
          <div class="wrap grid">
            <a class="menu-card span-4" href="{g}">
              <div class="panel"><div class="ui ui-whatool wt menu-ui"><div class="wt-file"><span class="wt-file__ic" aria-hidden="true"></span><span><b>WhatsApp Chat - Family.zip</b><small>ZIP archive</small></span></div></div></div>
              <span class="t-card">Export a chat on iPhone</span>
              <span class="t-small muted">Tap the name, then “Export chat”</span>
            </a>
            <a class="menu-card span-4" href="{h}#how">
              <div class="panel"><div class="ui ui-whatool wt menu-ui"><div class="wt-acts"><div class="wt-act is-on"><span>Import to Whatool</span><img src="../comune/icona-whatool.png" alt=""></div></div></div></div>
              <span class="t-card">Open an exported chat</span>
              <span class="t-small muted">From the share sheet or Files</span>
            </a>
            <a class="menu-card span-4" href="{h}#search">
              <div class="panel"><div class="ui ui-whatool wt menu-ui"><div class="wt-search"><span class="wt-field">{SRCH}keys</span></div><div class="wt-chips"><span class="wt-chip">Dad</span><span class="wt-chip">June 2019</span></div></div></div>
              <span class="t-card">Search a chat</span>
              <span class="t-small muted">By word, sender or date</span>
            </a>
          </div>
        </div>
      </div>
      <div class="nav__item"><a class="nav__link" href="{h}#faq">FAQ</a></div>
      <div class="nav__item"><a class="nav__link" href="mailto:whatool@lucarubin.com">Support</a></div>
    </nav>
    <div class="nav__actions">
      <a class="btn btn--primary" href="{AS.format(f'en-{page}-header')}">Get Whatool free</a>
    </div>
    <button class="nav__toggle" type="button" aria-expanded="false" aria-label="Menu">
      <svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 5h14M2 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
    </button>
  </div>
</header>'''

def footer(page, cta):
    h = '' if page == 'home' else 'index.html'
    g = 'guida.html' if page == 'home' else '#top'
    return f'''<footer class="footer closing footer--dark ground-inverse" id="contact" aria-labelledby="close-h">
  <div class="wrap">
{cta}
    <div class="closing__links">
      <div class="grid">
        <div class="span-4 stack-4">
          {LOGO.format(top='#top' if page == 'home' else 'index.html')}
          <p class="footer__lede">Read and search exported WhatsApp and LINE chats on iPhone and iPad.</p>
        </div>
        <div class="span-2 footer__col"><h3>Guide</h3><ul><li><a href="{g}">Export on iPhone</a></li><li><a href="{h}#how">Open an export</a></li><li><a href="{h}#search">Search a chat</a></li><li><a href="{h}#merge">MERGE chats</a></li></ul></div>
        <div class="span-2 footer__col"><h3>Help</h3><ul><li><a href="{h}#faq">FAQ</a></li><li><a href="mailto:whatool@lucarubin.com">Support</a></li><li><a href="{h}#price">Restore purchases</a></li></ul></div>
        <div class="span-2 footer__col"><h3>Whatool</h3><ul><li><a href="#contact">News</a></li><li><a href="#contact">Press</a></li><li><a href="https://www.lucarubin.com">lucarubin.com</a></li></ul></div>
        <div class="span-2 footer__col"><h3>Legal</h3><ul><li><a href="{h}#privacy">Privacy</a></li><li><a href="#contact">Legal</a></li><li><a href="#contact">Cookie settings</a></li></ul></div>
      </div>
      <div class="footer__legal">
        <span>&copy; 2026 Luca Rubin</span>
        <span>WhatsApp and LINE are trademarks of their owners; Whatool is not affiliated with them.</span>
      </div>
    </div>
  </div>
</footer>
<nav class="actionbar" aria-label="Quick actions">
  <a class="btn btn--primary" href="{AS.format(f'en-{page}-sticky')}">Get Whatool free</a>
</nav>'''

def close_type(h2, line, ct):
    return f'''    <div class="closing__cta close--type">
      <div class="section-head">
        <h2 id="close-h">{h2}</h2>
        <p>{line}</p>
      </div>
      <a class="btn btn--primary btn--xl btn--wide" href="{AS.format(ct)}">Download on the App Store{ARROW}</a>
    </div>'''

PAGE_CSS = '''<style>
  :is(a, button, summary):focus-visible { outline: 2px solid var(--ink); outline-offset: 3px; }
  .hero.bg-field { --action: var(--p-action); --action-ink: var(--p-action-ink); }
  @media (max-width: 359px) { .closing__cta .btn--xl { font-size: var(--t-body); padding-inline: var(--s-5); } }
  .nav__logo img { width: 28px; height: 28px; border-radius: 7px; }
  .section-lead, .section-link { margin-top: var(--s-5); } .section-lead + p { margin-top: var(--s-4); } .section-foot { margin-top: var(--s-6); }
  .menu-ui { padding: 16px 16px 0; display: grid; gap: 8px; } .menu-ui .wt-search { background: transparent; padding: 0; }
  /* the hero: the statement on the field, the QR at the right of the buttons */
  .hero--statement .hero__qr { display: flex; align-items: center; gap: var(--s-4); margin-top: var(--s-6); }
  .hero__qr img { width: 80px; height: 80px; border-radius: 8px; background: #fff; padding: 4px; } .hero__qr p { max-width: 16ch; }
  @media (max-width: 1023px) { .hero__qr { display: none !important; } }
  @media (max-width: 639px) { .hero--statement .hero__facts { display: grid; grid-template-columns: 1fr 1fr; gap: var(--s-5) var(--gutter); } .hero--statement .btn--secondary { display: none; } }
  /* the three steps, pinned: each step's piece of the app on a lit panel */
  .pc-ui { display: flex; align-items: center; justify-content: center; min-height: 100%; padding: 32px; background: radial-gradient(80% 70% at 20% 10%, color-mix(in oklab, var(--surface) 70%, white), transparent 70%), var(--surface); }
  .pc-ui > .wt { width: min(100%, 340px); }
  .mo-pc__visuals.frame { padding: 0; }
  /* the kit's tablet rule lets a section's .wrap grow (flex 1 0 auto): the held stage keeps its one screen */
  main [data-moment="pinned-chapters"][data-moment].is-live > .mo-pc__grid { flex: none; }
  .mo-pc__visual .pc-ui { aspect-ratio: 4 / 3; }
  @media (max-width: 639px) { .mo-pc__visual .pc-ui { aspect-ratio: auto; padding: 20px 16px; } .mo-pc__visual .pc-ui .wt-act:nth-child(n+3) { display: none; } }
  .rawtxt { margin-top: 10px; padding: 10px 12px; border-radius: 12px; background: var(--a-surface); font: 400 12px/1.5 var(--font-mono); color: var(--a-ink2); white-space: pre-wrap; word-break: break-word; }
  .card-search { border-radius: 16px; overflow: hidden; background: var(--a-surface); box-shadow: 0 0 0 1px rgb(0 0 0 / .08); display: flex; flex-direction: column; }
  .card-search .wt-chat { padding-bottom: 20px; -webkit-mask-image: none; mask-image: none; }
  .pc-ui .wt-sheet { border-radius: 14px; }
  /* privacy: the iPad window across the wrap, in airplane mode */
  #privacy .app-shot { margin-top: var(--s-7); height: 480px; }
  #privacy .wt-pad__list .wt-row { grid-template-columns: 34px minmax(0, 1fr); }
  @media (max-width: 1023px) { #privacy .app-shot { height: 560px; } }
  @media (max-width: 639px) { #privacy .wt-pad__chat .wt-chat > :nth-child(n+7) { display: none; } #privacy .app-shot { height: 460px; } #privacy .wt-pad__list { display: none; } #privacy .wt-pad__body { grid-template-columns: 1fr; } #privacy .wt-seg span:not(.on), #privacy .wt-sel { display: none; } }
  /* search: the phone typing its search, on a frame */
  .frame--split:has(> .wt-phone) { display: flex; justify-content: center; padding-top: 56px; -webkit-mask-image: linear-gradient(#000 calc(100% - 64px), transparent); mask-image: linear-gradient(#000 calc(100% - 64px), transparent); }
  @media (max-width: 1023px) { .frame--split:has(> .wt-phone) { height: 560px; padding-top: 48px; margin-top: var(--s-7); } }
  @media (max-width: 639px) { .frame--split:has(> .wt-phone) { height: 380px; padding-top: 32px; } }
  #search [data-ly-steps] .wt-field .q { border-right: 2px solid var(--a-tint); padding-right: 2px; }
  /* merge: the choice and the timeline, two phones on one wide frame */
  .merge-row { margin-top: var(--s-7); }
  .merge-frame { height: 460px; display: flex; justify-content: center; align-items: flex-start; padding: 40px 24px 0; }
  .merge-frame .wt-phone { --wt-h: 560px; }
  .merge-frame { -webkit-mask-image: linear-gradient(#000 calc(100% - 56px), transparent); mask-image: linear-gradient(#000 calc(100% - 56px), transparent); }
  @media (max-width: 1023px) { .merge-row { grid-template-columns: repeat(2, minmax(0, 1fr)); } .merge-row > .merge-frame { grid-column: auto; } .merge-frame { height: 500px; } }
  @media (max-width: 639px) { .merge-row { grid-template-columns: 1fr; } .merge-frame { height: 400px; } .merge-row > .merge-frame:first-child { display: none; } }
  /* keep: the brand line, set large */
  #keep .keep__text { margin-top: var(--s-6); font-family: var(--font-display); font-weight: var(--display-weight); letter-spacing: var(--display-tracking); font-size: clamp(24px, 1.2vw + 18px, 36px); line-height: 1.25; }
  .keep-files > .wt { width: min(100%, 440px); }
  .keep-files > .wt, .keep-files .wt-files, .keep-files .wt-file, .keep-files .wt-file > span { min-width: 0; }
  .keep-files .wt-file b { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  @media (max-width: 639px) { .keep-files { padding: 20px 16px; } }
  .keep-files .wt-files { gap: 14px; }
  @media (min-width: 1024px) { .keep-files > .wt { zoom: 1.2; } } .keep-files .wt-file { padding: 16px 18px; }
  .keep-files .wt-file { padding: 12px 14px; box-shadow: 0 0 0 1px rgb(0 0 0 / .05); }
  @media (max-width: 1023px) { .keep-files { margin-top: var(--s-7); --ratio: 60%; } }
  #keep .keep__text strong { font-weight: inherit; background: linear-gradient(transparent 62%, color-mix(in oklab, var(--accent) 55%, transparent) 0); }
  /* price: the free version beside the text */
  .card.card--open.price-card > .panel { margin-top: 0; }
  .price-card .panel { --p-h: 600px; display: flex; justify-content: center; padding-top: 48px; overflow: hidden; }
  .price-card .wt-banner span { background: var(--a-surface); color: var(--a-ink); padding: 2px 8px; border-radius: 4px; }
  @media (max-width: 1023px) { .price-card { margin-top: var(--s-7); } .price-card .panel { --p-h: 520px; } }
  @media (max-width: 639px) { .price-card .panel { --p-h: 340px; padding-top: 32px; } }
  /* questions: the App Store card under the heading */
  .store-card { display: flex; gap: var(--s-5); align-items: center; margin-top: var(--s-7); padding: var(--s-5); border-radius: var(--r-lg); background: var(--bg); box-shadow: 0 0 0 1px var(--line); }
  .store-card img { width: 96px; height: 96px; border-radius: 22px; flex: none; }
  .store-card b { display: block; font-weight: 500; font-size: var(--t-card); }
  .store-card span { display: block; font-size: var(--t-small); color: var(--muted); }
  @media (min-width: 640px) and (max-width: 1279px) { #faq { --g-screen: 100svh; } }
  #faq .faq__item p { font-size: var(--t-lead); line-height: 1.5; }
  @media (max-width: 1023px) { .footer__legal { justify-content: flex-start; } }
</style>'''

def phone_import_ui():
    return f'''<div class="ui ui-whatool wt" role="img" aria-label="The iPhone share sheet with Import to Whatool selected">{SHEET}</div>'''

def build_home():
    h = head(v='b', html_attrs=ATTRS, font_href=FONT, root_block=root_of(IMP + '.taste-skill/b.root.txt'), theme='#eef0ec', moments=['pinned-chapters'], **HOME_META)
    v1 = f'''<div class="pc-ui"><div class="ui ui-whatool wt" role="img" aria-label="The exported file, WhatsApp Chat - Family.zip, and the text it holds">
                <div class="wt-file"><span class="wt-file__ic" aria-hidden="true"></span><span><b>WhatsApp Chat - Family.zip</b><small>ZIP archive</small></span></div>
                <div class="rawtxt">{raw(3)}</div>
              </div></div>'''
    v2 = f'<div class="pc-ui">{phone_import_ui()}</div>'
    v3 = f'''<div class="pc-ui"><div class="ui ui-whatool wt card-search" role="img" aria-label="Whatool searching the Family chat for keys">
                <div class="wt-search"><span class="wt-field">{SRCH}keys</span></div>
                <div class="wt-count"><span>2 messages with “keys”</span><span class="wt-link">Clear</span></div>
                <div class="wt-chat">
                  <span class="wt-day">June 14, 2019</span>
                  <div class="wt-b in"><span class="wt-who s3">Anna</span>Left the <mark>keys</mark> under the blue pot<span class="wt-tm">8:12 AM</span></div>
                  <div class="wt-b out">Spare <mark>keys</mark> are with the neighbours<span class="wt-tm">8:15 AM</span></div>
                </div>
              </div></div>'''
    steps = ''.join(f'''          <li class="mo-pc__step">
            <h3>{t}</h3>
            <p>{p}</p>
            <figure class="mo-pc__visual">{v}</figure>
          </li>
''' for (t, p), v in zip(HOW, (v1, v2, v3)))
    body = f'''<body>
<!-- type: software (an iPhone and iPad app; site-kind software)
     deal: hero statement over bg-field (triptych dealt first: its h1 holds 34 characters and the approved h1 has 44;
           split and centred fail the same way; dealt again), nav cards, close type, footer dark, rhythm space, buttons solid,
           mark: the client's own logo (the app icon), radius soft
     palette: dealt for the trade: a grey-green ground #eef0ec, the app's ink #1d2219, the app's highlight orange #ff8000 as
           the accent (the colour of a search match in the app); type host (Host Grotesk + JetBrains Mono)
     grounds (pick.mjs): hero bg-field (the page's one effect), faq bg-dots
     moments: pinned-chapters in #how (the three steps open one at a time); counter-rolls was dealt for #price and taken out after the copy review (the figures repeated the heading)
     the search phone types its search through layout.js steps (data-ly-steps) with its pause disc
     plan, at 1440x900: hero 1 · how 2 (pinned) · privacy (app frame) 1 · search 1 · merge 1 · keep 1 · price 1 · faq 1 · footer 1 -->
{nav('home')}
<main id="top">
  <section class="hero hero--statement bg-field" data-enter aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text hero__in">
      <div>
        <h1 id="hero-h">Viewer for exported WhatsApp chats on iPhone</h1>
        <p class="hero__lead">Open the file WhatsApp gives you when you export a chat, then search years of messages by word, sender or date, even with no connection.</p>
        <!-- the primary stands in for Apple's official "Download on the App Store" badge, which goes in at #4 -->
        <div class="btn-row">{btn('Download on the App Store', 'en-home-hero')}<a class="btn btn--secondary" href="guida.html">See how to export a chat</a></div>
        <div class="hero__qr"><p class="t-small">Scan with your iPhone or iPad camera</p><img src="../comune/qr-app-store.svg" alt="QR code for Whatool on the App Store" width="80" height="80"></div>
      </div>
      <dl class="hero__facts">
        <div><dt>Price</dt><dd>Free on the App Store</dd></div>
        <div><dt>Runs on</dt><dd>iPhone and iPad</dd></div>
        <div><dt>Your chats</dt><dd>Stay on your device</dd></div>
        <div><dt>Account</dt><dd>None needed</dd></div>
      </dl>
    </div></div>
  </section>

  <section class="section" id="how" style="--h: 2" data-moment="pinned-chapters" aria-labelledby="how-h">
    <div class="wrap mo-pc__grid">
      <div class="mo-pc__text">
        <h2 id="how-h">From WhatsApp to Whatool in three steps</h2>
        <ol class="mo-pc__steps">
{steps}        </ol>
        <p><a class="link" href="guida.html">Read the export guide</a></p>
      </div>
      <div class="mo-pc__visuals frame"></div>
    </div>
  </section>

  <section class="section" id="privacy" aria-labelledby="privacy-h">
    <div class="wrap">
      <div class="grid">
        <h2 id="privacy-h" class="span-5">Your chats stay on your iPhone</h2>
        <div class="span-6 start-7">
          <p class="t-lead">Whatool reads and stores your messages on your iPhone or iPad and sends none of them to a server. It needs no account and opens your chats with no connection. The free version shows ads; your messages are never part of them.</p>
          <p class="section-link"><a class="link" href="#faq">Read the privacy details</a></p>
        </div>
      </div>
      {pad_airplane(n=7)}
    </div>
  </section>

  <section class="section" id="search" aria-labelledby="search-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="search-h">Search by word, sender and date</h2>
          <p class="t-lead section-lead">Filters combine, so one search can ask for every message one person sent in June 2019 that mentions “keys”. Jump straight to a day instead of scrolling back through years.</p>
          <p>Search one chat, or all of them at once.</p>
        </div>
        <div class="frame frame--split span-6 start-7">
          {phone_search_steps()}
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="merge" aria-labelledby="merge-h">
    <div class="wrap">
      <div class="grid">
        <h2 id="merge-h" class="span-5">MERGE puts several chats on one timeline</h2>
        <p class="t-lead span-6 start-7">A trip planned in the group chat, in a side chat and with your sister reads as one conversation, in order. Every message keeps the sender and the time written in the export.</p>
      </div>
      <div class="grid merge-row" role="img" aria-label="MERGE in Whatool: three chats picked, Lisbon 2026, Marta and Giulia, then read as one timeline in which each message shows the chat it came from">
        <div class="frame merge-frame span-6">{phone_merge_pick()}</div>
        <div class="frame merge-frame span-6 start-7">{phone_merged()}</div>
      </div>
    </div>
  </section>

  <section class="section" id="keep" aria-labelledby="keep-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="keep-h">A copy that outlives the phone</h2>
          <p class="keep__text">Export the chats you want to keep before you change phone or clear them. Keep the file in Files or iCloud Drive, and Whatool opens it on any iPhone or iPad, <strong>years later</strong>.</p>
        </div>
        <div class="frame frame--square keep-files span-6 start-7">
          <div class="ui ui-whatool wt" role="img" aria-label="Four chat exports kept as files: Family, Mom, Lisbon 2026 and Thursday soccer">{files()}</div>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="price" aria-labelledby="price-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="price-h">Free with 3 chats, purchases for more</h2>
          <p class="t-lead section-lead">The free version keeps up to 3 chats and shows ads. In-app purchases remove the ads, lift the chat limit and lift the MERGE limit; the App Store shows the prices in your currency.</p>
          <p class="section-lead">Not ready to export? The app comes with a sample chat to try first.</p>
        </div>
        <div class="card card--open span-6 start-7 price-card">
          <div class="panel">{phone_free()}</div>
        </div>
      </div>
    </div>
  </section>

  <section class="section bg-dots" id="faq" aria-labelledby="faq-h">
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
{footer('home', close_type('Your old chats, searchable on iPhone', 'Free for iPhone and iPad, in 10 languages. Made by Luca Rubin, an independent developer, and on the App Store since 2014.', 'en-home-close'))}
{SCRIPTS}</body>
</html>
'''
    open(D + 'index.html', 'w').write(h + PAGE_CSS + '\n' + body)

if __name__ == '__main__':
    build_home(); print('ok')

GUIDE_CSS = '''<style>
  .crumbs { color: var(--muted); margin-bottom: var(--s-5); } .crumbs a { color: var(--ink); text-decoration: underline; text-decoration-color: var(--line-strong); text-underline-offset: 3px; }
  .hero__install { margin-top: var(--s-5); max-width: 52ch; }
  @media (max-width: 639px) { .crumbs { margin-bottom: var(--s-2); } .hero__install { margin-top: var(--s-4); font-size: var(--t-small); } }
  .steps { list-style: none; padding: 0; margin: var(--s-6) 0 0; counter-reset: s; display: grid; gap: var(--s-5); }
  .steps li { counter-increment: s; display: grid; grid-template-columns: 36px 1fr; gap: var(--s-4); }
  .steps li::before { content: counter(s); width: 32px; height: 32px; border-radius: 50%; display: grid; place-items: center; background: var(--accent); color: var(--accent-ink); font-weight: 600; font-size: 15px; }
  @media (min-width: 1024px) and (max-width: 1279px) { #steps .grid > .span-5 { grid-column: 1 / span 6; } #steps .steps { gap: 12px; margin-top: var(--s-5); } #steps .steps li { font-size: 15px; line-height: 1.4; } }
  @media (max-width: 639px) { #steps .frame--split:has(> .wt-phone) { height: 280px; margin-top: var(--s-6); } #steps .steps { gap: 10px; margin-top: var(--s-5); } #steps .steps li { font-size: 15px; line-height: 1.4; } }
  #contains p + p { margin-top: var(--s-4); }
  .txt-stage { display: flex; align-items: center; justify-content: center; }
  .txt-stage .wt-txt { width: min(100%, 520px); }
  .txt-stage .wt-txt__body { font-size: 15px; line-height: 1.75; padding: 20px 22px 26px; }
  .txt-stage .wt-txt__head { padding: 14px 22px; font-size: 14px; }
  @media (min-width: 1024px) { .txt-stage { --ratio: 100%; } }
  @media (max-width: 1023px) { .txt-stage { margin-top: var(--s-7); } }
  @media (max-width: 639px) { .txt-stage .wt-txt__body { font-size: 12px; padding: 14px; } }
  .card-proof { font-size: var(--t-small); margin-top: var(--s-5); }
  #open .btn-row { margin-top: var(--s-6); }
  #backup .mo-la__type { font-size: clamp(48px, 6vw + 10px, 120px); line-height: 1; letter-spacing: var(--display-tracking-xl); }
  #backup .mo-la__sub { color: var(--ink); margin-top: var(--s-6); max-width: 46ch; font-size: var(--t-lead); line-height: 1.5; }
  .who-frame > .wt { align-self: stretch; width: 100%; display: flex; }
  .who-can { width: 100%; display: flex; flex-direction: column; border-radius: 14px; overflow: hidden; box-shadow: 0 0 0 1px rgb(0 0 0 / .06), 0 20px 40px -28px rgb(0 0 0 / .35); }
  .who-can .wt-row { flex: 1; grid-template-columns: 72px minmax(0, 1fr); gap: 20px; padding: 24px 28px; align-content: center; }
  .who-can .wt-av { width: 72px; height: 72px; } .who-can .wt-av svg { width: 38px; height: 38px; }
  .who-can .wt-row b { font-size: 22px; font-weight: 600; white-space: normal; } .who-can .wt-row small { white-space: normal; font-size: 17px; margin-top: 4px; }
  @media (min-width: 1024px) and (max-width: 1279px) { .who-can .wt-row b { font-size: 18px; } .who-can .wt-row small { font-size: 15px; } .who-can .wt-row { grid-template-columns: 56px minmax(0, 1fr); padding: 20px; } .who-can .wt-av { width: 56px; height: 56px; } }
  @media (max-width: 639px) { .who-can .wt-row { grid-template-columns: 48px minmax(0, 1fr); gap: 14px; padding: 16px; } .who-can .wt-av { width: 48px; height: 48px; } .who-can .wt-row b { font-size: 17px; } .who-can .wt-row small { font-size: 15px; } }
  @media (max-width: 1023px) { .who-frame { margin-top: var(--s-7); } .frame--square { --ratio: 70%; } }
  @media (max-width: 639px) { .frame--square { --ratio: 90%; } }
  #related .panel { --p-h: 220px; display: flex; flex-direction: column; justify-content: center; gap: 10px; padding: 24px; }
  #related .panel > .wt { width: min(100%, 300px); margin-inline: auto; display: grid; gap: 10px; border-radius: 14px; padding: 12px; box-shadow: 0 0 0 1px rgb(0 0 0 / .06), 0 20px 40px -28px rgb(0 0 0 / .35); }
  #related .rel-open { background: var(--a-grouped); } #related .panel > .wt:not(.rel-open) { background: var(--a-surface); }
  #related .rel-old .wt-chat { -webkit-mask-image: none; mask-image: none; }
  #related h3 a { color: inherit; text-decoration: none; display: inline-block; padding-block: 11px; } #related h3 a::after { content: ""; position: absolute; inset: 0; }
  #related .card { position: relative; }
  @media (min-width: 1024px) { #related .grid > .card { grid-column: auto / span 4; } }
  @media (min-width: 640px) and (max-width: 1023px) {
    #related .grid > .card { grid-column: 1 / -1; display: grid; grid-template-columns: minmax(0, 6fr) minmax(0, 6fr); column-gap: var(--s-6); align-items: center; }
    #related .grid > .card > .panel { --p-h: 200px; margin: 0; }
  }
</style>'''
REL_HREF = {'open': 'index.html#how', 'search': 'index.html#search', 'old': 'index.html#keep'}

def build_guide():
    h = head(v='b', html_attrs=ATTRS, font_href=FONT, root_block=root_of(IMP + '.taste-skill/b.root.txt'), theme='#eef0ec', moments=['letters-assemble'], **GUIDE_META)
    rel = ''.join(f'''        <article class="card card--open span-4">
          <div class="panel panel--top"><div class="ui ui-whatool wt rel-{k}" aria-hidden="true">{rel_ui(k)}</div></div>
          <h3><a href="{REL_HREF[k]}">{t}</a></h3>
        </article>
''' for t, k in RELATED)
    body = f'''<body>
<!-- the guide article of direction B, the same deal as its home: hero statement over bg-field, nav cards, close type,
     footer dark, rhythm space (no bands), buttons solid in the app's orange, Host Grotesk.
     moment (dealt for this page; marquee-row came first and went back, it is C's): letters-assemble on #backup.
     Inside WhatsApp the steps are told in words only (struttura.md, decision 3): the pictures are iOS and Whatool.
     plan, at 1440x900: hero 1 · steps 1 · contains 1 · open 1 · backup (statement) 1 · missing 1 · related 1 · footer 1 -->
{nav('guide')}
<main id="top">
  <section class="hero hero--statement bg-field" data-enter aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text hero__in">
      <div>
        <nav class="crumbs t-small" aria-label="Breadcrumb"><a href="#top">Guide</a> › <span>Get your chats out of WhatsApp</span></nav>
        <h1 id="hero-h">How to export a WhatsApp chat on iPhone</h1>
        <p class="hero__lead">Open the chat in WhatsApp, tap its name at the top, scroll down and tap “Export chat”. Choose whether to include media, then pick where the file goes.</p>
        <p class="hero__install">Want to read and search the chat on your iPhone? <a class="link" href="{AS.format('en-guide-inline')}">Install Whatool first</a>, and “Import to Whatool” appears in the share sheet at step 5.</p>
        <!-- the primary stands in for Apple's official "Download on the App Store" badge, which goes in at #4 -->
        <div class="btn-row">{btn('Download on the App Store', 'en-guide-hero')}<a class="btn btn--secondary" href="#steps">See the five steps</a></div>
      </div>
      <dl class="hero__facts">
        <div><dt>Steps</dt><dd>Five, from WhatsApp to the share sheet</dd></div>
        <div><dt>You get</dt><dd>A .zip file of one chat</dd></div>
        <div><dt>Media</dt><dd>Optional; Whatool needs only the text</dd></div>
        <div><dt>To read it</dt><dd>Whatool, free on the App Store</dd></div>
      </dl>
    </div></div>
  </section>

  <section class="section" id="steps" aria-labelledby="steps-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="steps-h">Export a chat, step by step</h2>
          {STEPS_OL}
        </div>
        <div class="frame frame--split span-6 start-7">
          {phone_help()}
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="contains" aria-labelledby="contains-h">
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
        <div class="frame frame--split span-6 start-7">
          {phone_chat()}
        </div>
      </div>
    </div>
  </section>

  <section class="section statement" id="backup" data-moment="letters-assemble" aria-labelledby="backup-h">
    <div class="wrap">
      <h2 id="backup-h" class="mo-la__type">Export or backup</h2>
      <p class="mo-la__sub">A WhatsApp backup restores your chats into WhatsApp when you change or lose your phone. An export is a text file of one chat: WhatsApp can't import it back, but you can keep it, open it and search it.</p>
    </div>
  </section>

  <section class="section" id="missing" aria-labelledby="missing-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="missing-h">When “Export chat” is missing</h2>
          <p class="t-lead section-lead">The chat probably has Restricted chat turned on, called Advanced chat privacy in earlier versions of WhatsApp. While it is on, nobody in the chat can export it. In a group, an admin can turn it on or off; in a chat between two people, either of you can.</p>
        </div>
        <div class="frame frame--square who-frame span-6 start-7">
          <div class="ui ui-whatool wt" role="img" aria-label="Who can turn Restricted chat on or off: in a group, an admin; in a chat between two people, either of you">{who_can()}</div>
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
{footer('guide', close_type('Read and search your exported chat on iPhone and iPad', 'Free, and the chat stays on your device.', 'en-guide-close'))}
{SCRIPTS}</body>
</html>
'''
    open(D + 'guida.html', 'w').write(h + PAGE_CSS + '\n' + GUIDE_CSS + '\n' + body)

if __name__ == '__main__':
    build_guide(); print('guide ok')
