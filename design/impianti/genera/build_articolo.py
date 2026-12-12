"""Il modello di articolo con la colonna di lettura (#21, decisione di Luca del 12-12-2026): da confrontare sulla tavola
con l'articolo di oggi. Stessi testi e stesso hero; dopo l'hero l'articolo si legge in una colonna, con la scheda
dell'app ferma a lato (pulsante e QR), e il blocco «Open the export in Whatool» subito dopo il passo 5.
È un'eccezione alle regole del kit, scelta da Luca il 12-12-2026 e scritta in docs/percorso.md: è il modello degli articoli.
Scrive c/guida.html partendo dall'articolo generato da build_c.py, che sovrascrive."""
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build_c as C
import regia as R
from ui import STEPS_OL, STORE_CARD, txt, who_can, btn

ARTICLE = f'''  <section class="section n-article" id="steps" aria-labelledby="steps-h">
    <div class="wrap">
      <div class="grid n-article__grid">
        <article class="n-read span-7">
          <h2 id="steps-h">Export a chat, step by step</h2>
          {STEPS_OL}
          <figure class="n-fig">{C.cap('condividi', 'Step 5 on iPhone: the share sheet for WhatsApp Chat - Family.zip, with Import to Whatool among the actions')}</figure>

          <div class="n-open" id="open">
            <div class="n-open__text">
              <h3 id="open-h">Open the export in Whatool</h3>
              <p>Opened in Files, the export is one long text file. Whatool turns it back into a readable chat on your iPhone or iPad and searches it by word, sender or date. Install it, then tap “Import to Whatool” at step 5; if it is not listed, tap “Edit Actions…” and add it. Already saved the file? Share it from Files the same way.</p>
              <p class="card-proof">Free on the App Store · the chat stays on your device</p>
              <div class="btn-row">{btn('Download on the App Store', 'en-guide-inline')}</div>
            </div>
            <div class="n-open__dev">{C.rec('video-importa', 'Recording on iPhone: the share sheet, Import to Whatool, the arrow, and the Family chat appears in Whatool')}</div>
          </div>

          <h2 id="contains-h">What the export contains</h2>
          <p>WhatsApp makes a <code>.zip</code> file named after the chat, such as “WhatsApp Chat - Family.zip”. Inside is a text file with the messages, each with its sender and the time it was sent, and the media too if you chose to include them. View once messages are not exported.</p>
          <div class="n-txt" role="img" aria-label="The Family export opened as plain text: one line per message, with the date, the time, the sender and the words">{txt(5)}</div>
          <p>The file is a copy. Deleting the chat in WhatsApp later leaves the export as it is.</p>

          <h2 id="backup-h">Export or backup</h2>
          <p>A WhatsApp backup restores your chats into WhatsApp when you change or lose your phone. An export is a text file of one chat: WhatsApp can't import it back, but you can keep it, open it and search it.</p>
          <figure class="n-fig">{C.cap('file', C.ALT['file'])}</figure>

          <h2 id="missing-h">When “Export chat” is missing</h2>
          <p>The chat probably has Restricted chat turned on, called Advanced chat privacy in earlier versions of WhatsApp. While it is on, nobody in the chat can export it. In a group, an admin can turn it on or off; in a chat between two people, either of you can.</p>
          <div class="n-who ui ui-whatool wt wt--dark" role="img" aria-label="Who can turn Restricted chat on or off: in a group, an admin; in a chat between two people, either of you">{who_can()}</div>
        </article>
        <aside class="n-aside span-4 start-9" aria-label="Get Whatool">
          <div class="n-aside__card">
            {STORE_CARD}
            {btn('Download on the App Store', 'en-guide-aside')}
            <div class="hero__qr"><img src="../comune/qr-app-store-guide.svg" alt="QR code for Whatool on the App Store" width="96" height="96"><p class="t-small">Scan with your iPhone or iPad camera</p></div>
          </div>
        </aside>
      </div>
    </div>
  </section>

'''

ACSS = '''<style>
  /* the article model: one reading column, the app's card held at the side while you read */
  html[data-ground] { --ground-bg: #141712; --ground-surface: #1d211b; --ground-ink: #f2f4ef; --ground-muted: #a3ab9e; --ground-accent: #46c832; }
  .footer--statement { --action: var(--p-action); --action-ink: var(--p-action-ink); }
  .n-article { --h: auto; height: auto; min-height: 0; }
  .n-article__grid { align-items: start; }
  .n-read { max-width: 680px; }
  .n-read > h2 { margin-top: var(--s-10); } .n-read > h2:first-child { margin-top: 0; }
  .n-read > p { margin-top: var(--s-5); font-size: var(--t-lead); line-height: 1.6; color: var(--muted); }
  .n-read > p code { color: var(--ink); }
  .n-read .steps { margin-top: var(--s-6); font-size: var(--t-lead); line-height: 1.6; }
  .n-fig { margin: var(--s-7) 0 0; height: 520px; overflow: hidden; display: flex; justify-content: center; border-radius: var(--radius-lg, 24px); background: var(--p-surface); padding-top: var(--s-7); }
  .n-fig .device { --dev-w: 300px; }
  .n-open { margin-top: var(--s-9); display: grid; grid-template-columns: minmax(0, 1fr) 240px; gap: var(--s-7); align-items: start; padding: var(--s-7); border-radius: var(--radius-lg, 24px); background: var(--p-surface); border: 1px solid color-mix(in oklab, var(--accent) 40%, transparent); }
  .n-open h3 { font-size: var(--t-card); }
  .n-open p { margin-top: var(--s-4); color: var(--muted); }
  .n-open .card-proof { color: var(--ink); }
  .n-open .btn-row { margin-top: var(--s-5); }
  .n-open__dev .device { --dev-w: 240px; }
  .n-txt { margin-top: var(--s-6); }
  .n-who { margin-top: var(--s-6); }
  .n-aside { position: sticky; top: calc(var(--nav-h, 72px) + var(--s-6)); }
  .n-aside__card { display: grid; gap: var(--s-5); padding: var(--s-6); border-radius: var(--radius-lg, 24px); background: var(--p-surface); }
  .n-aside__card .btn { width: 100%; justify-content: center; }
  .n-aside .hero__qr { margin-top: 0; display: flex; gap: var(--s-4); align-items: center; }
  @media (max-width: 1023px) {
    .n-aside { display: none; }
    .n-read { max-width: none; }
    .n-open { grid-template-columns: 1fr; } .n-open__dev { display: flex; justify-content: center; }
  }
  @media (max-width: 639px) { .n-fig { height: 400px; } .n-fig .device { --dev-w: 240px; } .n-open { padding: var(--s-5); } }
</style>'''

def build():
    C.build_guide()
    s = open(C.D + 'guida.html').read()
    a = s.index('  <section class="section" id="steps"'); b = s.index('  <section class="section" id="related"')
    s = s[:a] + ARTICLE + s[b:]
    s = s.replace('data-moment="iris-opens"', '')
    # the moment of the article: the languages running under the closing button, as on the other pages (the iris went
    # with the section it opened); the close gains the QR code the other pages have
    s = s.replace('../assets/moments/iris-opens/moment.js', '../assets/moments/marquee-row/moment.js', 1)
    a = s.index('    <div class="closing__cta close--type">'); b = s.index('    <div class="closing__links">')
    s = s[:a] + C.close('Read and search your exported chat on iPhone and iPad', 'Free, and the chat stays on your device.', 'en-guide-close') + '\n' + s[b:]
    s = s.replace('</body>', ACSS + '\n</body>', 1)
    s = s.replace('</body>', R.REGIA_CSS + '\n</body>', 1)
    open(C.D + 'guida.html', 'w').write(s)

if __name__ == '__main__':
    build(); print('articolo ok')
