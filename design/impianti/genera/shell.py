# Parti comuni di una guida.html, prese dalla index.html della stessa variante.
import re
def parts(index_html):
    s = open(index_html).read()
    head = s[:s.index('<body>')]
    head = re.sub(r'<title>.*?</title>', '<title>How to export a WhatsApp chat on iPhone | Whatool</title>', head)
    desc = 'Tap the chat’s name, then “Export chat”. The steps on iPhone, with or without media, what the .zip holds, and what to do when the option is missing.'
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', head)
    head = re.sub(r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="article">', head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="How to export a WhatsApp chat on iPhone">', head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', head)
    head = re.sub(r'<!-- <link rel="canonical"[^>]*-->', '<!-- <link rel="canonical" href="https://whatool.lucarubin.com/en/guide/export-whatsapp-chat-iphone/"> : al dominio definitivo (#18) -->', head)
    i = head.rindex('<style>'); j = head.index('</style>', i) + len('</style>\n'); head = head[:i] + head[j:] if 'whatool-ui.css' in head[:i] else head
    nav = s[s.index('<header class="nav">'):s.index('</header>')+len('</header>')]
    links = s[s.index('<div class="closing__links">'):]
    links = links[:links.index('</footer>')]
    links = links[:links.rindex('</div>')]  # drop the wrap's closing div
    bar = s[s.index('<nav class="actionbar"'):s.index('</nav>', s.index('<nav class="actionbar"'))+6]
    scripts = s[s.index('<script type="module"'):s.index('</body>')]
    def fix(x):
        x = re.sub(r'href="#(?!top")', 'href="index.html#', x)
        x = x.replace('ct=en-home-', 'ct=en-guide-')
        x = x.replace('href="guida.html"', 'href="#top"')
        x = x.replace('href="guida.html#missing"', 'href="#missing"')
        return x
    return head, fix(nav), fix(links), fix(bar), scripts
