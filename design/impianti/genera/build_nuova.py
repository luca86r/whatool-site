"""La home con una regia nuova (#21, decisione di Luca del 12-12-2026): la proposta dell'esperto di design, da
confrontare sulla tavola con la home di oggi. Stessi testi e stesso hero (il ventaglio scelto da Luca); cambiano le
composizioni, che si alternano, le catture, grandi e tagliate dal bordo senza sfumatura, e i fondi, tutti scuri.
Scrive c/nuova.html partendo dalla home generata da build_c.py."""
import os, re, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build_c as C
from ui import HOW

def steps():
    out = ''
    for (t, p), name in zip(HOW, ('condividi', 'lista', 'cerca-chat')):
        out += f'<li class="n-step"><h3>{t}</h3><p>{p}</p><div class="n-cut">{C.cap(name)}</div></li>'
    return out

SECTIONS = f'''  <section class="section n-flush" id="how" style="--h: 2; --hm: 2" aria-labelledby="how-h">
    <div class="wrap">
      <h2 id="how-h">From WhatsApp to Whatool in three steps</h2>
      <ol class="n-steps" aria-label="The three steps, each with its screen on iPhone">{steps()}</ol>
    </div>
  </section>

  <section class="section n-flush" id="privacy" aria-labelledby="privacy-h">
    <div class="wrap">
      <div class="grid n-split">
        <div class="span-5">
          <h2 id="privacy-h">Your chats stay on your iPhone</h2>
          <p class="t-lead section-lead">Whatool reads and stores your messages on your iPhone or iPad and sends none of them to a server. It needs no account, and your chats open even with no connection, on a plane or abroad.</p>
          <p class="section-link"><a class="link" href="privacy.html">Read the privacy details</a></p>
        </div>
        <!-- the airplane-mode capture asked on whatool-swift#537 replaces senza-rete here, under the same name -->
        <div class="n-art span-6 start-7" role="img" aria-label="Whatool on iPhone: the Family chat open, the messages of the export read on the phone"><div class="n-at" style="--y: 0px">{C.cap('chat')}</div></div>
      </div>
    </div>
  </section>

  <section class="section n-flush n-band" id="search" aria-labelledby="search-h">
    <div class="wrap">
      <div class="grid n-split">
        <div class="span-5">
          <h2 id="search-h">Search by word, sender and date</h2>
          <p class="t-lead section-lead">Filters combine, so one search can ask for every message one person sent in June 2019 that mentions “keys”. Jump straight to a day instead of scrolling back through years.</p>
          <p class="n-more">Search one chat, or all of them at once.</p>
        </div>
        <div class="n-art n-art--pair span-6 start-7" role="img" aria-label="Whatool on iPhone: the search filters for people and period in front, and behind them a recording of “beach” searched in the Family chat">
          <div class="n-at n-at--front" style="--y: 0px">{C.cap('filtri')}</div>
          <div class="n-at n-at--back" style="--y: 96px; --k: .86">{C.rec('video-cerca', 'Recording of Whatool on iPhone: “beach” typed in the search of the Family chat, the matches highlighted as they appear')}</div>
        </div>
      </div>
    </div>
  </section>

  <section class="section n-flush" id="keep" aria-labelledby="keep-h">
    <div class="wrap">
      <div class="grid n-split">
        <div class="span-5">
          <h2 id="keep-h">A copy that outlives the phone</h2>
          <p class="t-lead section-lead">The chat with someone you miss, the group from a trip. Export them before you change phone, keep the files in Files or iCloud Drive, and Whatool opens them on any iPhone or iPad, years later.</p>
        </div>
        <div class="n-art n-art--keep span-6 start-7" role="img" aria-label="Whatool on iPad with the chat list beside the Family chat, and on iPhone four WhatsApp chat exports kept in the Files app">
          <div class="n-at" style="--y: 0px">{C.cap('cerca-chat', d='iPadPro13M5')}</div>
          <div class="n-at n-at--front n-at--first" style="--y: 200px; --mr: var(--s-5)">{C.cap('file')}</div>
        </div>
      </div>
    </div>
  </section>

  <section class="section n-flush" id="merge" aria-labelledby="merge-h">
    <div class="wrap">
      <div class="grid n-split">
        <div class="span-5">
          <h2 id="merge-h">MERGE puts several chats on one timeline</h2>
          <p class="t-lead section-lead">A trip planned in the group chat, in a side chat and with your sister reads as one conversation, in order. Every message keeps the sender and the time written in the export.</p>
        </div>
        <div class="n-art n-art--pair span-6 start-7" role="img" aria-label="MERGE on iPhone: Family and Lisbon 2026 chosen in the list of chats, then a recording of the two read as one timeline">
          <div class="n-at" style="--y: 96px; --k: .86">{C.cap('merge-scelta')}</div>
          <div class="n-at n-at--front" style="--y: 0px; --ml: var(--s-6)">{C.rec('video-merge', 'Recording of Whatool on iPhone: two chats chosen with MERGE, then read as one timeline')}</div>
        </div>
      </div>
    </div>
  </section>

'''

NCSS = '''<style>
  /* the new direction: dark grounds only, no fog on the captures, every device whole, sized by the height it is given */
  html[data-ground] { --ground-bg: #141712; --ground-surface: #1d211b; --ground-ink: #f2f4ef; --ground-muted: #a3ab9e; --ground-accent: #46c832; }
  .footer--statement { --action: var(--p-action); --action-ink: var(--p-action-ink); padding-top: 40px;
    background: radial-gradient(60% 80% at 85% 20%, rgb(70 200 50 / .16), transparent 70%), var(--ground-bg); }
  .device { box-shadow: inset 0 0 0 1px rgb(255 255 255 / .12), 0 0 0 1px rgb(255 255 255 / .10), 0 40px 80px -20px rgb(0 0 0 / .6); }
  .n-flush > .wrap { height: 100%; display: flex; flex-direction: column; }
  .n-split { flex: 1; min-height: 0; align-items: stretch; }
  .n-art { position: relative; min-height: 0; display: flex; justify-content: center; align-items: flex-start; }
  .n-art--wide { flex: 1; margin-top: var(--s-8); } .n-art--start { justify-content: flex-start; } .n-art--end { justify-content: flex-end; }
  #keep .n-art, .n-art--pair { justify-content: flex-end; }
  .n-art--pair .n-at--back { margin-left: var(--s-6); }
  /* a device as tall as the screen leaves it (100svh less the nav, the words above and the bottom padding), never cut */
  .n-at { position: relative; flex: none; margin-top: var(--y); margin-left: var(--ml, 0); margin-right: var(--mr, 0);
    width: min(var(--max, 420px), calc((100svh - var(--top, 300px) - var(--y)) * var(--k, 1) / var(--r, 2.116))); }
  .n-at .device { width: 100%; }
  .n-split .n-at { --top: 300px; } .n-art--wide .n-at { --top: 500px; }
  #keep .n-at:not(.n-at--front) { --r: 1.32; --max: 31vw; } #keep .n-at--front { --k: .62; }
  .n-at--first { order: -1; } .n-at--front { z-index: 1; }
  .n-more { margin-top: var(--s-4); color: var(--muted); }
  @media (min-width: 1280px) { #faq { padding-bottom: 72px; } #faq > .wrap { justify-content: center; } #faq .faq__item { padding-block: var(--s-6); } }
  /* how: three columns, each step over its own screen, whole */
  .n-steps { flex: 1; min-height: 0; list-style: none; margin: var(--s-8) 0 0; padding: 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: var(--gap); counter-reset: f; }
  .n-step { counter-increment: f; display: grid; grid-template-rows: auto auto auto minmax(0, 1fr); gap: var(--s-2); min-height: 0; }
  .n-step::before { content: "0" counter(f); font: 500 var(--t-small)/1 var(--font-mono); color: var(--accent); }
  .n-step h3 { font-size: var(--t-lead); font-weight: 600; }
  .n-step p { color: var(--muted); max-width: 34ch; }
  .n-step .n-cut { min-height: 0; margin-top: var(--s-5); }
  .n-step .device { width: min(370px, 100%, calc((200svh - 900px) / 2.116)); }
  /* the three screens step down the two screens, one after the other */
  @media (min-width: 1024px) { .n-step:nth-child(2) .n-cut { margin-top: calc(var(--s-5) + 120px); } .n-step:nth-child(3) .n-cut { margin-top: calc(var(--s-5) + 240px); } }
  .n-band { background: var(--p-surface); }
  @media (max-width: 1023px) {
    .n-flush > .wrap { height: auto; }
    .n-art, .n-art--wide { flex: none; margin-top: var(--s-7); justify-content: center; }
    #keep .n-art { justify-content: center; }
    .n-at, .n-at--front, .n-at--back, #keep .n-at--front { width: min(260px, 66vw); margin: 0; }
    #search .n-at--back, #merge .n-at:first-child, #keep .n-at:not(.n-at--front) { display: none; }
    .n-steps { grid-template-columns: 1fr; row-gap: var(--s-8); }
    .n-step .n-cut { display: flex; justify-content: flex-start; } .n-step .device { width: 200px; }
    #merge .grid > p, #search .grid > div { margin-top: var(--s-4); }
  }
  @media (max-width: 639px) { .n-step { grid-template-columns: 150px minmax(0, 1fr); grid-template-rows: auto auto minmax(0, 1fr); column-gap: var(--s-5); align-items: start; }
    .n-step::before, .n-step h3, .n-step p { grid-column: 2; } .n-step .n-cut { grid-column: 1; grid-row: 1 / span 3; margin-top: 0; } .n-step .device { width: 150px; } .n-steps { row-gap: var(--s-6); } }
</style>'''

def build():
    C.build_home()
    s = open(C.D + 'index.html').read()
    a = s.index('  <section class="section" id="how"'); b = s.index('  <section class="section" id="faq"')
    s = s[:a] + SECTIONS + s[b:]
    s = s.replace('plan, at 1440x900:', 'new direction (12-12-2026, build_nuova.py): alternating compositions, big captures cut by the edge, dark grounds only. plan, at 1440x900:', 1)
    s = s.replace('</body>', NCSS + '\n</body>', 1)
    s = s.replace('<link rel="canonical" href="https://whatool.lucarubin.com/">', '<link rel="canonical" href="https://whatool.lucarubin.com/">\n<meta name="robots" content="noindex">', 1)
    open(C.D + 'nuova.html', 'w').write(s)

if __name__ == '__main__':
    build(); print('nuova ok')
