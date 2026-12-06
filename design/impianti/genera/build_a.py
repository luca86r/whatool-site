import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from shell import parts; from ui import *
D = os.path.join(HERE, '..', 'a', '')
head, nav, links, bar, scripts = parts(D + 'index.html')
head = head.replace('<link rel="modulepreload" href="../assets/moments/word-highlight/moment.js">\n', '')
REL_HREF = {'open': 'index.html#how', 'search': 'index.html#search', 'old': 'index.html#keep'}
css = '''<style>
  .nav__logo img { width: 28px; height: 28px; border-radius: 7px; }
  .section-lead { margin-top: var(--s-5); } .card-proof + .btn-row, .section-lead + .card-proof { margin-top: var(--s-5); }
  /* hero (collage): the share sheet on an iPhone, the export as text over its right side */
  .crumbs { color: var(--muted); margin-bottom: var(--s-5); } .crumbs a { color: var(--ink); text-decoration: underline; text-decoration-color: var(--line-strong); text-underline-offset: 3px; }
  .hero__install { margin-top: var(--s-5); max-width: 46ch; }
  .hero__art { background: radial-gradient(70% 60% at 18% 12%, color-mix(in oklab, var(--ground-surface) 80%, white), transparent 70%), radial-gradient(60% 50% at 90% 100%, color-mix(in oklab, var(--ground-bg) 80%, var(--ground-accent)), transparent 70%), var(--ground-bg); }
  .hero__art > .ly-piece--main.phone-piece { width: auto; background: none; overflow: visible; border-radius: 0; }
  .hero__art > .ly-piece--note { right: var(--s-6); bottom: var(--s-8); width: 340px; z-index: 2; background: none; overflow: visible; }
  .hero__art .wt-txt__body { font-size: 12px; }
  .hero__qr { display: flex; align-items: center; gap: var(--s-5); margin-top: var(--s-6); }
  .hero__qr img { width: 88px; height: 88px; border-radius: 8px; } .hero__qr p { max-width: 14ch; }
  @media (min-width: 1024px) and (max-width: 1279px) { .hero__qr { display: none; } .hero .btn-row .btn--secondary { padding-inline-start: 0; } }
  @media (max-width: 1023px) { .hero__qr { display: none; } .hero__art > .ly-piece--note { right: var(--s-5); bottom: var(--s-5); width: 320px; } .footer__legal { justify-content: flex-start; } }
  @media (max-width: 639px) { .hero__art > .ly-piece--main.phone-piece { left: 50%; transform: translateX(-50%) scale(.78); transform-origin: top center; } }
  /* the steps: numbered in the accent, the app's own help page beside them */
  .steps { list-style: none; padding: 0; margin: var(--s-6) 0 0; counter-reset: s; display: grid; gap: var(--s-5); }
  .steps li { counter-increment: s; display: grid; grid-template-columns: 36px 1fr; gap: var(--s-4); }
  .steps li::before { content: counter(s); width: 32px; height: 32px; border-radius: 50%; display: grid; place-items: center; background: var(--surface); color: var(--accent); font-weight: 600; font-size: 15px; }
  .frame--split:has(> .wt-phone) { display: flex; justify-content: center; padding-top: 56px; -webkit-mask-image: linear-gradient(#000 calc(100% - 64px), transparent); mask-image: linear-gradient(#000 calc(100% - 64px), transparent); }
  @media (max-width: 1023px) { .frame--split:has(> .wt-phone) { height: 560px; padding-top: 48px; margin-top: var(--s-7); } }
  @media (max-width: 639px) { .frame--split:has(> .wt-phone) { height: 420px; padding-top: 32px; } }
  /* what the export holds, on the dark band: the file opened as text */
  #contains p + p { margin-top: var(--s-4); }
  @media (min-width: 1024px) { #contains .txt-stage { --ratio: 112%; } }
  #contains .txt-stage .wt-txt__body { font-size: 15px; line-height: 1.75; padding: 20px 22px 26px; }
  #contains .txt-stage .wt-txt__head { padding: 14px 22px; font-size: 14px; }
  @media (max-width: 1023px) { #contains .txt-stage { margin-top: var(--s-7); } }
  @media (max-width: 639px) { #contains .txt-stage .wt-txt__body { font-size: 12px; padding: 14px; } }
  /* the app card: the same chat, readable, on the dark band */
  .card-proof { font-size: var(--t-small); margin-top: var(--s-5); }
  #open .btn-row { margin-top: var(--s-6); }
  /* backup: the exports kept in Files */
  .files-card > .panel { --p-h: 560px; display: flex; align-items: center; justify-content: center; padding: var(--s-6); }
  .files-card .wt-files { width: min(100%, 400px); }
  @media (max-width: 1023px) { .files-card { margin-top: var(--s-7); } .files-card > .panel { --p-h: 440px; } }
  @media (max-width: 639px) { .files-card > .panel { --p-h: 340px; padding: var(--s-4); } }
  /* when the option is missing: who can turn Restricted chat off */
  .card.card--open.files-card > .panel { margin-top: 0; }
  .txt-stage .wt-txt { width: min(100%, 520px); }
  .who-frame > .wt { align-self: stretch; width: 100%; display: flex; }
  .who-can { width: 100%; display: flex; flex-direction: column; border-radius: 14px; overflow: hidden; box-shadow: 0 0 0 1px rgb(0 0 0 / .06), 0 20px 40px -28px rgb(0 0 0 / .35); }
  .who-can .wt-row { flex: 1; grid-template-columns: 72px minmax(0, 1fr); gap: 20px; padding: 24px 28px; align-content: center; }
  .who-can .wt-av { width: 72px; height: 72px; } .who-can .wt-av svg { width: 38px; height: 38px; }
  .who-can .wt-row b { font-size: 22px; font-weight: 600; } .who-can .wt-row small { white-space: normal; font-size: 17px; margin-top: 4px; }
  @media (max-width: 639px) { .who-can .wt-row { grid-template-columns: 48px minmax(0, 1fr); gap: 14px; padding: 16px; } .who-can .wt-av { width: 48px; height: 48px; } .who-can .wt-row b { font-size: 17px; } .who-can .wt-row small { font-size: 15px; } }
  .who-can .wt-row b { white-space: normal; }
  @media (min-width: 1024px) and (max-width: 1279px) { .who-can .wt-row b { font-size: 18px; } .who-can .wt-row small { font-size: 15px; } .who-can .wt-row { grid-template-columns: 56px minmax(0, 1fr); padding: 20px; } .who-can .wt-av { width: 56px; height: 56px; } .who-frame { --ratio: 120%; } }
  #related h3 a { display: inline-block; padding-block: 11px; }
  @media (max-width: 1023px) { .who-frame { margin-top: var(--s-7); } .frame--square { --ratio: 70%; } }
  @media (max-width: 639px) { .frame--square { --ratio: 90%; } }
  /* related guides: three open cards, a piece of the app on each */
  #related .panel { --p-h: 220px; display: flex; flex-direction: column; justify-content: center; gap: 10px; padding: 24px; }
  #related .panel > .wt { width: min(100%, 300px); margin-inline: auto; display: grid; gap: 10px; }
  #related h3 a { color: inherit; text-decoration: none; } #related h3 a::after { content: ""; position: absolute; inset: 0; }
  #related .card { position: relative; }
  #related .rel-open { background: var(--a-grouped); } #related .panel > .wt:not(.rel-open) { background: var(--a-surface); }
  #related .panel > .wt { border-radius: 14px; padding: 12px; box-shadow: 0 0 0 1px rgb(0 0 0 / .06), 0 20px 40px -28px rgb(0 0 0 / .35); }
  #related .rel-old .wt-chat { -webkit-mask-image: none; mask-image: none; }
  @media (min-width: 1024px) { #related .grid > .card { grid-column: auto / span 4; } }
  @media (min-width: 640px) and (max-width: 1023px) {
    #related .grid > .card { grid-column: 1 / -1; display: grid; grid-template-columns: minmax(0, 6fr) minmax(0, 6fr); column-gap: var(--s-6); align-items: center; }
    #related .grid > .card > .panel { --p-h: 200px; margin: 0; }
  }
  /* the hero's phone: as tall as the sheet it holds */
  .hero__art .phone-piece .wt-phone { --wt-h: 470px; }
  @media (max-width: 639px) { .hero .btn--secondary { display: none; } .crumbs { margin-bottom: var(--s-2); } .hero__install { margin-top: var(--s-4); font-size: var(--t-small); } }
  /* under 1280 the hero's phone alone; under 1024 a shorter phone, the sheet without Copy */
  @media (min-width: 640px) and (max-width: 1279px) { .hero__art > .ly-piece--note { display: none; } }
  @media (min-width: 640px) and (max-width: 1023px) { .hero__art .phone-piece .wt-phone { --wt-h: 300px; } .hero__art .ios-dim { padding-top: 16px; } .hero__art .wt-act--copy { display: none; } }
  /* the steps: a wider column of text where the screen narrows */
  @media (min-width: 1024px) and (max-width: 1279px) { #steps .grid > .span-5 { grid-column: 1 / span 6; } #steps .steps { gap: 12px; margin-top: var(--s-5); } #steps .steps li { font-size: 15px; line-height: 1.4; grid-template-columns: 30px 1fr; } #steps .steps li::before { width: 28px; height: 28px; font-size: 13px; } }
  @media (max-width: 639px) { .hero__art { margin-top: var(--s-4); } }
</style>'''
head = head.replace('</head>', css + '\n</head>') if '</head>' in head else head + css + '\n'
body = f'''<body>
<!-- the guide article of direction A, the same deal as its home: hero collage, nav mega, close word, footer columns,
     rhythm dark-band (the app card), buttons arrow, the app's colours, familjen; moment: liquid-type on the closing name.
     Inside WhatsApp the steps are told in words only (struttura.md, decision 3): the pictures are iOS and Whatool.
     plan, at 1440x900: hero 1 · steps 1 · contains 1 · open (dark band, app card) 1 · backup 1 · missing 1 · related 1 · close 1 -->
{nav}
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
        <div class="hero__qr"><p class="t-small muted">Scan with your iPhone or iPad camera</p><img src="../comune/qr-app-store-guide.svg" alt="QR code for Whatool on the App Store" width="88" height="88"></div>
      </div>
      <div class="hero__art span-6 start-7" role="img" aria-label="Step 5 on iPhone: the share sheet for WhatsApp Chat - Family, with Import to Whatool first among the actions; beside it, the export opened as plain text">
        <div class="ly-piece ly-piece--main phone-piece" aria-hidden="true">
          {phone_sheet()}
        </div>
        <div class="ly-piece ly-piece--note" aria-hidden="true">
          {txt(3)}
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
        <div class="frame frame--split span-6 start-7">
          {phone_help()}
        </div>
      </div>
    </div>
  </section>

  <section class="section ground-inverse" id="contains" aria-labelledby="contains-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="contains-h">What the export contains</h2>
          <p class="section-lead">WhatsApp makes a <code>.zip</code> file named after the chat, such as “WhatsApp Chat - Family.zip”. Inside is a text file with the messages, each with its sender and the time it was sent, and the media too if you chose to include them. View once messages are not exported.</p>
          <p>The file is a copy. Deleting the chat in WhatsApp later leaves the export as it is.</p>
        </div>
        <div class="frame frame--lit frame--square txt-stage span-6 start-7" role="img" aria-label="The Family export opened as plain text: one line per message, with the date, the time, the sender and the words">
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

  <section class="section" id="backup" aria-labelledby="backup-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5">
          <h2 id="backup-h">Export or backup</h2>
          <p class="t-lead section-lead">A WhatsApp backup restores your chats into WhatsApp when you change or lose your phone. An export is a text file of one chat: WhatsApp can't import it back, but you can keep it, open it and search it.</p>
        </div>
        <div class="card card--open span-6 start-7 files-card">
          <div class="panel"><div class="ui ui-whatool wt" role="img" aria-label="Four chat exports kept as files: Family, Mom, Lisbon 2026 and Thursday soccer">{files()}</div></div>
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
''' + ''.join(f'''        <article class="card card--open span-4">
          <div class="panel panel--top"><div class="ui ui-whatool wt rel-{k}" aria-hidden="true">{rel_ui(k)}</div></div>
          <h3><a href="{REL_HREF[k]}">{t}</a></h3>
        </article>
''' for t, k in RELATED) + f'''      </div>
    </div>
  </section>
</main>
<footer class="footer closing" id="contact" aria-labelledby="close-h">
  <div class="wrap">
    <div class="closing__cta close--word">
      <div class="section-head--split">
        <div><h2 id="close-h">Read and search your exported chat on iPhone and iPad</h2><p class="t-lead">Free, and the chat stays on your device.</p></div>
        {btn('Download on the App Store', 'en-guide-close')}
      </div>
      <div data-moment="liquid-type"><p class="close__word mo-lt__type" aria-hidden="true">Whatool</p></div>
    </div>
    {links}
  </div>
</footer>
{bar}
{scripts}</body>
</html>
'''
open(D + 'guida.html', 'w').write(head + body)
print('ok')
