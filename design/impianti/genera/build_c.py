import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ui import *; from head import *
import build_b as B
IMP = B.IMP; D = IMP + 'c/'
FONT = 'https://fonts.googleapis.com/css2?family=Manrope:wght@400..700&family=JetBrains+Mono:wght@400..500&display=swap'
ATTRS = 'data-type="software" data-radius="round" data-ground="sage" data-buttons="pill" data-motion'
def root_c():
    t = open(IMP + '.taste-skill/c.root.txt').read()
    return t[t.index(':root'):t.index('</style>')].rstrip()
nav = lambda page: B.nav(page).replace('<header class="nav">', '<header class="nav nav--centre">', 1)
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
      <a class="btn btn--primary btn--xl btn--wide" href="{AS.format(ct)}">Download on the App Store{ARROW}</a>
      <div class="close__langs" data-moment="marquee-row" data-moment-opts='{{"speed": 30}}' aria-label="The ten languages of Whatool">
        <ul class="mo-mq__track">{items}</ul>
      </div>
    </div>'''

def phone_beach(dark=True):
    return f'''<div class="ui ui-whatool wt{' wt--dark' if dark else ''} wt-phone">
            <div class="wt-screen">
              <div class="wt-top">
                <div class="wt-status"><span>9:41</span><span class="wt-ind">{SIG}</span></div>
                <div class="wt-bar">{BACK}<b>Family</b>{MORE}</div>
              </div>
              <div class="wt-search"><span class="wt-field">{SRCH}<span class="q">beach</span></span>{FILT}</div>
              <div class="wt-count"><span>4 messages with “beach”</span><span class="wt-link">Clear</span></div>
              <div class="wt-chat">
                <span class="wt-day">July 12, 2024</span>
                <div class="wt-b in"><span class="wt-who s1">Mom</span>Who’s coming to the <mark>beach</mark> on Sunday? I’ll make sandwiches 🥪<span class="wt-tm">6:20 PM</span></div>
                <span class="wt-cut"></span>
                <span class="wt-day">August 3, 2024</span>
                <div class="wt-b in"><span class="wt-who">Dad</span>Found the photo of you two at the <mark>beach</mark> in 1998 😂<span class="wt-tm">9:05 PM</span></div>
                <span class="wt-cut"></span>
                <span class="wt-day">June 28, 2025</span>
                <div class="wt-b out"><mark>Beach</mark> house booked for the first week of August ☀️<span class="wt-tm">10:12 AM</span></div>
                <span class="wt-cut"></span>
                <span class="wt-day">August 9, 2025</span>
                <div class="wt-b in"><span class="wt-who s3">Leo</span>Sand everywhere, best <mark>beach</mark> day 🏖️<span class="wt-tm">7:31 PM</span></div>
              </div>
            </div>
          </div>'''
def phone_list_new(dark=True):
    rows = (row('group', 'Family', '1,858 messages · 4 people', on=True, extra='<time>Now</time>')
            + row('two', 'Mom', '1,210 messages · 2 people', extra='<time>May 2</time>')
            + row('group', 'Lisbon 2026', '319 messages · 4 people', extra='<time>Mar 9</time>')
            + row('two', 'Olivia', '968 messages · 2 people', extra='<time>Jan 4</time>'))
    return f'''<div class="ui ui-whatool wt{' wt--dark' if dark else ''} wt-phone">
            <div class="wt-screen">
              <div class="wt-top"><div class="wt-status"><span>9:41</span><span class="wt-ind">{SIG}</span></div><div class="wt-bar"><span></span><b>Conversations</b><span></span></div></div>
              <div class="wt-list">
                <div class="wt-search" style="background:transparent"><span class="wt-field">{SRCH}<span class="ph">Search in all chats</span></span></div>
                <div class="wt-sec">WhatsApp Messenger</div>
                {rows}
              </div>
            </div>
          </div>'''
def phone_airplane(dark=True):
    return f'''<div class="ui ui-whatool wt{' wt--dark' if dark else ''} wt-phone" role="img" aria-label="Whatool on an iPhone in airplane mode, the Lisbon 2026 chat open">
            <div class="wt-screen">
              <div class="wt-top">
                <div class="wt-status"><span>9:41</span><span class="wt-ind">{PLANE}</span></div>
                <div class="wt-bar">{BACK}<b>Lisbon 2026</b>{MORE}</div>
              </div>
              <div class="wt-chat">
                <span class="wt-day">March 2, 2026</span>
                <div class="wt-b in"><span class="wt-who s3">Marta</span>Flights are €84 each if we book tonight ✈️<span class="wt-tm">7:48 PM</span></div>
                <div class="wt-b in"><span class="wt-who s4">Jonas</span>Booked. Seats 14A to 14D<span class="wt-tm">8:02 PM</span></div>
                <div class="wt-b out">Apartment in Alfama for four nights, the one with the terrace<span class="wt-tm">8:15 PM</span></div>
                <span class="wt-day">March 3, 2026</span>
                <div class="wt-b in"><span class="wt-who s1">Sofia</span>Tram 28 leaves from Martim Moniz, go early 🚋<span class="wt-tm">9:30 AM</span></div>
                <div class="wt-b in"><span class="wt-who s3">Marta</span>Dinner Friday at 8, by the river<span class="wt-tm">9:41 AM</span></div>
                <div class="wt-b out">I’ll bring the charger for everyone<span class="wt-tm">9:44 AM</span></div>
              </div>
            </div>
          </div>'''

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
  .hero__art .phone-piece .wt-chat > :nth-child(n+6) { display: none; }
  .hero__art .phone-piece .wt-phone { height: 100%; box-shadow: 0 0 0 1px rgb(255 255 255 / .08), 0 40px 80px -30px rgb(0 0 0 / .8); }
  .hero__art > .ly-piece--note { right: var(--s-5); bottom: var(--s-7); width: 250px; z-index: 2; background: none; overflow: visible; }
  .hero__art .ly-piece--note .wt-sheet { border-radius: 18px; box-shadow: 0 30px 60px -20px rgb(0 0 0 / .7), 0 0 0 1px rgb(255 255 255 / .06); }
  @media (min-width: 1024px) and (max-width: 1279px) { .hero__qr { display: none; } .hero__art > .ly-piece--note { display: none; } }
  @media (max-width: 1023px) { .hero__qr { display: none !important; } .hero__art > .ly-piece--note { display: none; } .hero__art > .ly-piece--main.phone-piece { left: 50%; transform: translateX(-50%); } .footer__legal { justify-content: flex-start; } }
  @media (max-width: 639px) { .hero .btn--secondary { display: none; } .hero__art > .ly-piece--main.phone-piece { bottom: var(--s-5); } .hero__art .phone-piece :is(.wt-count, .wt-day) { display: none; } .hero__art .phone-piece .wt-chat { padding-top: 8px; } }
  /* how: one stage holding the three screens of the flow, the three steps under it */
  .flow { margin-top: var(--s-7); height: 430px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); overflow: hidden;
    -webkit-mask-image: linear-gradient(#000 calc(100% - 56px), transparent); mask-image: linear-gradient(#000 calc(100% - 56px), transparent); }
  .flow::before { display: none; }
  .flow { padding: 0; column-gap: 0; }
  .flow__cell { grid-row: 1; width: 100%; height: 100%; display: flex; justify-content: center; padding-top: 40px; overflow: hidden; }
  .flow .wt-phone { --wt-h: 560px; }
  .flow .wt-chat > :nth-child(n+6) { display: none; }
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
  .frame--split:has(> .wt-phone), .frame--square:has(> .wt-phone) { display: flex; justify-content: center; padding-top: 56px; -webkit-mask-image: linear-gradient(#000 calc(100% - 64px), transparent); mask-image: linear-gradient(#000 calc(100% - 64px), transparent); }
  @media (max-width: 1023px) { .frame--split:has(> .wt-phone), .frame--square:has(> .wt-phone) { height: 560px; padding-top: 48px; margin-top: var(--s-7); } }
  @media (max-width: 639px) { .frame--split:has(> .wt-phone), .frame--square:has(> .wt-phone) { height: 380px; padding-top: 32px; } }
  #search [data-ly-steps] .wt-field .q { border-right: 2px solid var(--a-tint); padding-right: 2px; }
  /* keep and price: the files and the free version on open cards */
  .card.card--open.files-card > .panel, .card.card--open.price-card > .panel { margin-top: 0; }
  .files-card > .panel { --p-h: 560px; display: flex; align-items: center; justify-content: center; padding: var(--s-6); }
  .files-card .wt-files { width: min(100%, 420px); gap: 12px; }
  .files-card .wt-file { padding: 14px 16px; }
  .files-card .wt, .files-card .wt-files, .files-card .wt-file, .files-card .wt-file > span { min-width: 0; }
  .files-card .wt-file b { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .price-card .panel { --p-h: 600px; display: flex; justify-content: center; padding-top: 48px; overflow: hidden; }
  .price-card .wt-banner span { background: var(--a-surface); color: var(--a-ink); padding: 2px 8px; border-radius: 4px; }
  @media (max-width: 1023px) { .files-card, .price-card { margin-top: var(--s-7); } .files-card > .panel { --p-h: 560px; } .hero__art .phone-piece .wt-chat > :nth-child(n+3) { display: none; } .price-card .panel { --p-h: 520px; } }
  @media (max-width: 639px) { .files-card > .panel { --p-h: 320px; padding: var(--s-4); } .price-card .panel { --p-h: 340px; padding-top: 32px; } }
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
  .close__langs { margin-top: var(--s-7); min-width: 0; max-width: 100%; }
  footer.closing > .wrap > *, .closing__cta { min-width: 0; }
  .close__langs .mo-mq__track { font-size: clamp(22px, 1.4vw + 14px, 34px); color: var(--ink); }
  @media (max-width: 359px) { .closing__cta .btn--xl { font-size: var(--t-body); padding-inline: var(--s-5); } }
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
     plan, at 1440x900: hero 1 · how (the flow) 1 · privacy 1 · search (band) 1 · merge 1 · keep 1 · price 1 · faq 1 · footer 1 -->
{nav('home')}
<main id="top">
  <section class="hero hero--collage" data-enter aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text grid hero__grid">
      <div class="hero__text span-5">
        <h1 id="hero-h">Viewer for exported WhatsApp chats on iPhone</h1>
        <p class="hero__lead">Open the file WhatsApp gives you when you export a chat, then search years of messages by word, sender or date, even with no connection.</p>
        <!-- the primary stands in for Apple's official "Download on the App Store" badge, which goes in at #4 -->
        <div class="btn-row">{btn('Download on the App Store', 'en-home-hero')}<a class="btn btn--secondary" href="guida.html">See how to export a chat</a></div>
        <p class="hero__proof">Free on the App Store · iPhone and iPad · Chats stay on your device</p>
        <div class="hero__qr"><p class="t-small">Scan with your iPhone or iPad camera</p><img src="../comune/qr-app-store.svg" alt="QR code for Whatool on the App Store" width="80" height="80"></div>
      </div>
      <div class="hero__art span-6 start-7" role="img" aria-label="Whatool in dark mode on iPhone: the Family chat searched for beach, four messages found across two years; over its corner, the iPhone share sheet with Import to Whatool">
        <div class="ly-piece ly-piece--main phone-piece" aria-hidden="true">
          {phone_beach()}
        </div>
        <div class="ly-piece ly-piece--note" aria-hidden="true">
          <div class="ui ui-whatool wt wt--dark">{SHEET}</div>
        </div>
      </div>
    </div></div>
  </section>

  <section class="section" id="how" aria-labelledby="how-h">
    <div class="wrap">
      <h2 id="how-h">From WhatsApp to Whatool in three steps</h2>
      <div class="frame frame--lit flow" role="img" aria-label="The three steps on iPhone: the share sheet with Import to Whatool, the Family chat imported at the top of the list, and a search in it">
        <div class="flow__cell">{phone_sheet(dark=True)}</div>
        <div class="flow__cell">{phone_list_new()}</div>
        <div class="flow__cell">{phone_beach()}</div>
      </div>
      <ol class="grid flow-steps">{flow_steps}</ol>
    </div>
  </section>

  <section class="section" id="privacy" aria-labelledby="privacy-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="privacy-h">Your chats stay on your iPhone</h2>
          <p class="t-lead section-lead">Whatool reads and stores your messages on your iPhone or iPad and sends none of them to a server. It needs no account and opens your chats with no connection. The free version shows ads; your messages are never part of them.</p>
          <p class="section-link"><a class="link" href="#faq">Read the privacy details</a></p>
        </div>
        <div class="frame frame--lit frame--split span-6 start-7">
          {phone_airplane()}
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
        <div class="frame frame--split span-6 start-7">
          {phone_search_steps()}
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
        <div class="frame frame--lit frame--square span-6 start-7" role="img" aria-label="Three chats merged in Whatool: Lisbon 2026, Marta and Giulia read as one timeline, each message tagged with the chat it came from">
          {phone_merged(dark=True)}
        </div>
      </div>
    </div>
  </section>

  <section class="section bg-dots" id="keep" aria-labelledby="keep-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="keep-h">A copy that outlives the phone</h2>
          <p class="t-lead section-lead">Export the chats you want to keep before you change phone or clear them. Keep the file in Files or iCloud Drive, and Whatool opens it on any iPhone or iPad, years later.</p>
        </div>
        <div class="card card--open span-6 start-7 files-card">
          <div class="panel"><div class="ui ui-whatool wt wt--dark" role="img" aria-label="Four chat exports kept as files: Family, Mom, Lisbon 2026 and Thursday soccer">{files()}</div></div>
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
          <div class="panel">{phone_free(dark=True)}</div>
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
{footer('home', close('Your old chats, searchable on iPhone', 'Free for iPhone and iPad, in 10 languages. Made by Luca Rubin, an independent developer, and on the App Store since 2014.', 'en-home-close'))}
{SCRIPTS}</body>
</html>
'''
    open(D + 'index.html', 'w').write(h + CSS + '\n' + body)

if __name__ == '__main__':
    build_home(); print('c ok')

GCSS = '''<style>
  .crumbs { color: var(--muted); margin-bottom: var(--s-5); } .crumbs a { color: var(--ink); text-decoration: underline; text-decoration-color: var(--line-strong); text-underline-offset: 3px; }
  .hero__install { margin-top: var(--s-5); max-width: 52ch; }
  @media (max-width: 639px) { .crumbs { margin-bottom: var(--s-2); } .hero__install { margin-top: var(--s-4); font-size: var(--t-small); } }
  .hero__art .ly-piece--note .wt-file { padding: 14px 16px; border-radius: 16px; box-shadow: 0 30px 60px -20px rgb(0 0 0 / .7), 0 0 0 1px rgb(255 255 255 / .06); }
  .hero__art .phone-piece .wt-help { overflow: hidden; }
  @media (min-width: 1024px) and (max-width: 1279px) { .hero__art .phone-piece .wt-step:nth-child(n+5) { display: none; } }
  @media (min-width: 640px) and (max-width: 1023px) { .hero__art .phone-piece .wt-step:nth-child(n+3) { display: none; } }
  @media (max-width: 639px) { .hero__art .phone-piece .wt-step:nth-child(n+3) { display: none; } }
  @media (min-width: 1024px) { .frame--lit.who-frame { --ratio: 100%; } }
  @media (min-width: 1024px) and (max-width: 1279px) { .frame--lit.who-frame { --ratio: 125%; } }
  @media (min-width: 640px) and (max-width: 1023px) { #contains .txt-stage { --ratio: 110%; } #contains .txt-stage .wt-txt { width: min(100%, 560px); } }
  @media (max-width: 639px) { .hero__art { margin-top: var(--s-4); } }
  @media (min-width: 1024px) { #contains .frame { --ratio: 0px; } #contains .txt-stage { height: 560px; } }
</style>'''

def build_guide():
    h = head(v='c', html_attrs=ATTRS, font_href=FONT, root_block=root_c(), theme='#0b0d0a', moments=['iris-opens'], **GUIDE_META)
    rel = ''.join(f'''        <article class="card card--open span-4">
          <div class="panel panel--top"><div class="ui ui-whatool wt wt--dark rel-{k}" aria-hidden="true">{rel_ui(k)}</div></div>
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
      <div class="hero__art span-6 start-7" role="img" aria-label="Whatool’s own Help page in dark mode on iPhone, the export in five steps; beside it, the file WhatsApp makes, WhatsApp Chat - Family.zip">
        <div class="ly-piece ly-piece--main phone-piece" aria-hidden="true">
          {phone_help(dark=True)}
        </div>
        <div class="ly-piece ly-piece--note" aria-hidden="true">
          <div class="ui ui-whatool wt wt--dark"><div class="wt-file"><span class="wt-file__ic" aria-hidden="true"></span><span><b>WhatsApp Chat - Family.zip</b><small>ZIP archive</small></span></div></div>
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
        <div class="frame frame--lit frame--split span-6 start-7" role="img" aria-label="Step 5 on iPhone: the share sheet for WhatsApp Chat - Family, with Import to Whatool first among the actions">
          {phone_sheet(dark=True)}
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
        <div class="frame frame--lit frame--split span-6 start-7">
          {phone_chat(dark=True)}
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
          <div class="panel"><div class="ui ui-whatool wt wt--dark" role="img" aria-label="Four chat exports kept as files: Family, Mom, Lisbon 2026 and Thursday soccer">{files()}</div></div>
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
    open(D + 'guida.html', 'w').write(h + css + '\n' + body)

if __name__ == '__main__':
    build_guide(); print('c guide ok')
