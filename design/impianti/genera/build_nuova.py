"""La home con una regia nuova (#21). Prima versione il 12-12-2026: dispositivi interi, tutto sullo stesso fondo.
Seconda versione (stesso giorno, dopo le osservazioni di Luca: piatta, fondo uguale, troppo da scorrere, catture illeggibili):
- i fondi si alternano (scuro, superficie, banda verde per la ricerca), sempre scuri;
- ogni sezione sta in uno schermo;
- dove la frase parla di un dettaglio, la cattura è ritagliata e ingrandita (catture.py, RITAGLI), così il testo dell'app
  si legge; dove la frase parla di una schermata intera, il dispositivo resta intero;
- l'arancione dei risultati come secondo colore: la parola cercata nel testo della ricerca è evidenziata come nell'app.
Stessi testi e stesso hero (il ventaglio scelto da Luca). Scrive c/nuova.html partendo dalla home generata da build_c.py."""
import os, re, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build_c as C
from ui import HOW

CROP_ALT = {
    'condividi': 'The iPhone share sheet for WhatsApp Chat - Family.zip, with Whatool and Import to Whatool among the actions',
    'lista': 'Your Chats in Whatool: Family under Incoming, ready to open, above the chats already imported',
    'cerca': 'The Family chat in Whatool searched for “beach”: four messages found, each match highlighted in orange',
}

def crop(name, alt, w=1100, h=None):
    import subprocess
    if h is None:
        h = int(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=height', '-of', 'csv=p=0', os.path.join(HERE, '..', 'catture', f'ritaglio-{name}.jpg')], capture_output=True, text=True).stdout)
    return f'<figure class="n-crop"><img src="{C.CAT}ritaglio-{name}.jpg" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"></figure>'

def steps():
    out = ''
    for (t, p), name in zip(HOW, ('condividi', 'lista', 'cerca')):
        out += f'<li class="n-step">{crop(name, CROP_ALT[name])}<h3>{t}</h3><p>{p}</p></li>'
    return out

SECTIONS = f'''  <section class="section n-flush n-g-surface" id="how" style="--hm: 2" aria-labelledby="how-h">
    <div class="wrap">
      <h2 id="how-h">From WhatsApp to Whatool in three steps</h2>
      <ol class="n-steps" aria-label="The three steps, each with the part of the iPhone screen it happens on">{steps()}</ol>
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

  <section class="section n-flush n-g-green" id="search" aria-labelledby="search-h">
    <div class="wrap">
      <div class="grid n-split">
        <div class="span-5">
          <h2 id="search-h">Search by word, sender and date</h2>
          <p class="t-lead section-lead">Filters combine, so one search can ask for every message one person sent in June 2019 that mentions <mark class="n-hit">keys</mark>. Jump straight to a day instead of scrolling back through years.</p>
          <p class="n-more">Search one chat, or all of them at once.</p>
        </div>
        <div class="n-art n-art--crops span-6 start-7" role="img" aria-label="Whatool on iPhone: the search filters, with Mom chosen among the people and all dates among the years, beside a search of all chats for “beach” that finds six messages, the matches highlighted in orange">
          <div class="n-c n-c--filters">{crop('filtri', '')}</div>
          <div class="n-c n-c--all">{crop('tutte', '')}</div>
        </div>
      </div>
    </div>
  </section>

  <section class="section n-flush n-g-surface" id="keep" aria-labelledby="keep-h">
    <div class="wrap">
      <div class="grid n-split">
        <div class="span-5">
          <h2 id="keep-h">A copy that outlives the phone</h2>
          <p class="t-lead section-lead">The chat with someone you miss, the group from a trip. Export them before you change phone, keep the files in Files or iCloud Drive, and Whatool opens them on any iPhone or iPad, years later.</p>
        </div>
        <div class="n-art n-art--file span-6 start-7">{crop('file', 'WhatsApp chat exports kept in the Files app on iPhone: Family, Lisbon 2026 and Mom, each a zip file with its date and size')}</div>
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
  /* dark grounds only, alternating so each section reads as its own: base, surface, and a green band for search */
  html[data-ground] { --ground-bg: #121510; --ground-surface: #1c2119; --ground-ink: #f2f4ef; --ground-muted: #adb5a8; --ground-accent: #46c832; }
  body { background: #121510; }
  :root { --p-muted: #b0b8ab; }
  .n-g-surface { background: #1c2119; }
  .n-g-green { background: radial-gradient(70% 90% at 85% 25%, rgb(70 200 50 / .16), transparent 70%), #0e1a0c; }
  #faq { background: #1c2119; }
  .footer--statement { --action: var(--p-action); --action-ink: var(--p-action-ink); padding-top: 40px;
    background: radial-gradient(60% 80% at 85% 20%, rgb(70 200 50 / .16), transparent 70%), #121510; }
  .device { box-shadow: inset 0 0 0 1px rgb(255 255 255 / .12), 0 0 0 1px rgb(255 255 255 / .10), 0 40px 80px -20px rgb(0 0 0 / .6); }
  /* the second colour: the word searched is highlighted as the app highlights a match */
  mark.n-hit { background: #ff9f0a; color: #1a1000; padding: 0 .18em; border-radius: 4px; }
  /* a detail of a real capture, cut and enlarged so the app's own text reads; never drawn over */
  .n-crop { margin: 0; border-radius: 22px; overflow: hidden; background: #000;
    box-shadow: 0 0 0 1px rgb(255 255 255 / .12), 0 30px 60px -24px rgb(0 0 0 / .7); }
  .n-crop img { display: block; width: 100%; height: auto; }

  .n-flush > .wrap { height: 100%; display: flex; flex-direction: column; }
  .n-split { flex: 1; min-height: 0; align-items: stretch; }
  .n-art { position: relative; min-height: 0; display: flex; justify-content: center; align-items: flex-start; }
  .n-art--pair { justify-content: flex-end; }
  .n-art--pair .n-at--back { margin-left: var(--s-6); }
  /* a whole device as tall as the screen leaves it (100svh less the nav, the words above and the bottom padding) */
  .n-at { position: relative; flex: none; margin-top: var(--y); margin-left: var(--ml, 0); margin-right: var(--mr, 0);
    width: min(var(--max, 420px), calc((100svh - var(--top, 300px) - var(--y)) * var(--k, 1) / var(--r, 2.116))); }
  .n-at .device { width: 100%; }
  .n-at--front { z-index: 1; }
  .n-more { margin-top: var(--s-4); color: var(--muted); }
  /* search: the filters beside the results across all chats, the filters set lower */
  /* search: the filters beside the results across all chats, the filters set lower, read as one picture */
  .n-art--crops { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); column-gap: var(--s-5); align-items: start; }
  .n-c--filters { grid-column: 1 / span 3; margin-top: var(--s-8); } .n-c--all { grid-column: 4 / span 3; }
  /* keep: the files, large */
  .n-art--file { justify-content: flex-end; }
  .n-art--file .n-crop { width: 100%; }
  @media (min-width: 1280px) { #faq { padding-bottom: 72px; } #faq > .wrap { justify-content: center; } #faq .faq__item { padding-block: var(--s-6); } }
  /* how: three steps in one screen, each over the part of the screen it happens on */
  .n-steps { list-style: none; margin: var(--s-8) 0 0; padding: 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: var(--gap); counter-reset: f; }
  .n-step { counter-increment: f; display: flex; flex-direction: column; gap: var(--s-2); min-width: 0; }
  .n-step .n-crop { width: min(100%, calc((100svh - 470px) * 1100 / 1200)); margin-bottom: var(--s-5); }
  .n-step h3 { font-size: var(--t-lead); font-weight: 600; }
  .n-step h3::before { content: "0" counter(f); display: block; margin-bottom: var(--s-2); font: 500 var(--t-small)/1 var(--font-mono); color: var(--accent); }
  .n-step p { color: var(--muted); max-width: 36ch; }
  @media (max-width: 1023px) {
    .n-flush > .wrap { height: auto; }
    .n-art { flex: none; margin-top: var(--s-7); justify-content: center; }
    .n-at, .n-at--front, .n-at--back { width: min(260px, 66vw); margin: 0; }
    #merge .n-at:first-child { display: none; }
    .n-art--crops { display: flex; justify-content: center; } .n-c--filters { display: none; } .n-c--all { width: min(380px, 100%); }
    .n-art--file { justify-content: center; } .n-art--file .n-crop { width: min(480px, 100%); }
    .n-steps { grid-template-columns: 1fr; row-gap: var(--s-7); max-width: 420px; }
    .n-step .n-crop { width: 100%; }
    /* on a phone each step shows the top of its detail: the share sheet with Whatool, Family under Incoming, the first match */
    .n-step .n-crop img { aspect-ratio: 4 / 3; object-fit: cover; object-position: top; }
    .n-step:nth-child(3) .n-crop img { object-position: 50% 80%; }
  }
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
