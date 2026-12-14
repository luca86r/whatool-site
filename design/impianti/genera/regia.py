"""La regia della nuova home, estesa a tutte le pagine (#21, decisa con Luca il 12-12-2026).

Solo fondi scuri, che si alternano fra una sezione e l'altra (scuro, superficie; la banda verde dove serve);
niente salvia e niente nebbia; la chiusura scura con l'alone verde; il filo chiaro attorno ai dispositivi;
l'arancione dei risultati come secondo colore (mark.n-hit); le catture ritagliate e ingrandite (.n-crop).
Si aggiunge in fondo alla pagina, dopo il CSS del kit e quello della pagina, e vince su entrambi."""

BASE = '#121510'
SURFACE = '#1c2119'

REGIA_CSS = f'''<style>
  /* the regia of the home on every page: dark grounds only, alternating; no sage, no fog */
  html[data-ground] {{ --ground-bg: {BASE}; --ground-surface: {SURFACE}; --ground-ink: #f2f4ef; --ground-muted: #adb5a8; --ground-accent: #46c832; }}
  :root {{ --p-muted: #b0b8ab; }}
  body {{ background: {BASE}; }}
  .n-g-surface {{ background: {SURFACE}; }}
  .n-g-green {{ background: radial-gradient(70% 90% at 85% 20%, rgb(70 200 50 / .22), transparent 70%), linear-gradient(160deg, #1a4314, #0f2c0d); --p-muted: #c4ccc2; }}
  .footer--statement {{ --action: var(--p-action); --action-ink: var(--p-action-ink);
    background: radial-gradient(60% 80% at 85% 20%, rgb(70 200 50 / .16), transparent 70%), {BASE}; }}
  .device {{ box-shadow: inset 0 0 0 1px rgb(255 255 255 / .12), 0 0 0 1px rgb(255 255 255 / .10), 0 40px 80px -20px rgb(0 0 0 / .6); }}
  /* the second colour: a word searched is highlighted as the app highlights a match */
  mark.n-hit {{ background: #ff9f0a; color: #1a1000; padding: 0 .18em; border-radius: 4px; }}
  /* a detail of a real capture, cut and enlarged so the app's own text reads; never drawn over */
  .n-crop {{ margin: 0; border-radius: 22px; overflow: hidden; background: #000;
    box-shadow: 0 0 0 1px rgb(255 255 255 / .12), 0 30px 60px -24px rgb(0 0 0 / .7); }}
  .n-crop img {{ display: block; width: 100%; height: auto; }}
  /* the panels that hold a capture: near black like the app's own screen, a light rim, no fade at the cut */
  .panel {{ background: #0a0b09; box-shadow: inset 0 0 0 1px rgb(255 255 255 / .10); }}
  .stage-device {{ -webkit-mask-image: none; mask-image: none; }}
  /* in a card's panel and in the FAQ strips the capture is a detail: no frame, the panel's width, enlarged, framed on the
     part the words describe (--zy: how far down the capture the window sits) */
  :is(.card .panel .stage-device, .faq-flow .flow__cell) {{ height: 100%; padding: 0; }}
  :is(.card .panel .stage-device, .faq-flow .flow__cell) .device {{ --dev-w: 100%; width: 100%; height: 100%; max-width: none; aspect-ratio: auto;
    padding: 0; background: none; box-shadow: none; border-radius: 0; }}
  :is(.card .panel .stage-device, .faq-flow .flow__cell) .device > :is(img, video) {{ object-fit: cover; object-position: 50% var(--zy, 0%); border-radius: 0; }}
  .faq-flow {{ column-gap: 2px; background: #0a0b09; overflow: hidden; }}
  /* a hero that holds one piece (a version): one glow, no inner box; the icon stays in the app card below */
  .hero__art.art-solo {{ background: radial-gradient(70% 60% at 50% 40%, rgb(70 200 50 / .20), transparent 70%), var(--surface); }}
  .art-solo > .version-card {{ background: none; box-shadow: none; border: 0; }}
  .art-solo > .version-card img {{ display: none; }}
  /* the FAQ strips: three details of the app, side by side, 24px apart */
  .n-strip {{ margin-top: var(--s-5); display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: var(--gutter); height: 200px; }}
  #import .n-strip {{ height: 160px; }}
  .n-strip .n-crop {{ height: 100%; }} .n-strip .n-crop img {{ height: 100%; object-fit: cover; object-position: top; }}
  .n-strip img[src*="ritaglio-importa"] {{ object-position: center; }}
  @media (max-width: 639px) {{ .n-strip {{ grid-template-columns: 1fr; height: auto; row-gap: var(--s-4); }} .n-strip .n-crop:not(:first-child) {{ display: none; }} .n-strip .n-crop img {{ height: auto; }} }}
  /* a link inside a sentence stays in the line: underlined like text, no arrow; the arrow is for a link on its own */
  p:not(.section-link) > a.link:not(.back, .more, .alone) {{ display: inline; font-weight: inherit; text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px;
    text-decoration-color: color-mix(in oklab, currentColor 45%, transparent); padding: 0; border: 0; }}
  p:not(.section-link) > a.link:not(.back, .more, .alone)::after {{ content: none; }}
  /* the languages, when motion is reduced and the row does not run: a tidy grid, Arabic right to left in its cell */
  @media (prefers-reduced-motion: reduce) {{
    .close__langs .mo-mq__track {{ display: flex; flex-wrap: wrap; column-gap: var(--s-6); row-gap: var(--s-2); font-size: var(--t-lead, 20px); }}
    .close__langs .mo-mq__track [lang="ar"] {{ direction: rtl; }}
  }}
  @media (prefers-reduced-motion: reduce) and (max-width: 639px) {{ .close__langs .mo-mq__track {{ display: grid; grid-template-columns: 1fr 1fr; }} }}
  .n-crops {{ display: grid; gap: var(--s-4); align-content: start; }} .n-crops .n-crop img {{ width: 100%; height: auto; }}
  #restore .n-crops .n-crop:first-child img {{ max-height: 440px; object-fit: cover; object-position: top; }}
  img[src*="/condividi__"] {{ --zy: 40%; }} img[src*="/importa__"] {{ --zy: 38%; }} img[src*="/filtri__"] {{ --zy: 70%; }}
</style>'''

# the sections of a page alternate: every second one after the hero sits on the surface
ALTERNATE_CSS = f'''<style>
  main > section.section:nth-of-type(odd):not(.n-g-green) {{ background: {SURFACE}; }}
  main > section.section:nth-of-type(odd) {{ --surface: #262c23; }}
  main > section.section:nth-of-type(odd) .panel {{ background: #080907; }}
</style>'''
