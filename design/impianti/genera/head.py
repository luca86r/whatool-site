# The head of a home or guide page for one direction: fonts, the dealt :root, the kit links, the moments.
def head(*, v, html_attrs, font_href, root_block, theme, moments, title, desc, og_title, og_desc, og_type='website', canonical='/en/'):
    pre = ''.join(f'<link rel="modulepreload" href="../assets/moments/{m}/moment.js">\n' for m in moments)
    return f'''<!doctype html>
<html lang="en" {html_attrs}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{og_desc}">
<meta property="og:image" content="share.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="apple-itunes-app" content="app-id=818579485">
<link rel="icon" href="../comune/icona-whatool.png" type="image/png">
<meta name="theme-color" content="{theme}">
<!-- <link rel="canonical" href="https://whatool.lucarubin.com{canonical}"> : al dominio definitivo (#18) -->
<meta name="site-kind" content="software">
<meta name="page-type" content="software">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{font_href}" rel="stylesheet">
<link rel="stylesheet" href="../assets/system.css">
<link rel="stylesheet" href="../assets/ui/cards.css">
<link rel="stylesheet" href="../assets/motion/motion.css">
<link rel="stylesheet" href="../assets/backgrounds/backgrounds.css">
<link rel="stylesheet" href="../assets/layout/layout.css">
<link rel="stylesheet" href="../assets/icons/icon.css">
<style>
{root_block}
</style>
<link rel="stylesheet" href="../assets/ui/base.css">
<link rel="stylesheet" href="../comune/whatool-ui.css">
<script>document.documentElement.classList.add('m-enter');setTimeout(()=>document.documentElement.classList.add('m-enter-done'),700)</script>
<script src="../assets/backgrounds/backgrounds.js"></script>
<script>document.documentElement.classList.add('mo-js');setTimeout(()=>document.documentElement.classList.add('mo-safe'),2500)</script>
<link rel="modulepreload" href="../assets/moments/moments.js">
<link rel="modulepreload" href="../assets/moments/lib.js">
{pre}'''
def root_of(path):
    t = open(path).read()
    return t[t.index(':root'):t.index('</style>')].rstrip()
SCRIPTS = '''<script type="module" src="../assets/system.js"></script>
<script type="module" src="../assets/motion/motion.js"></script>
<script type="module" src="../assets/layout/layout.js"></script>
<script type="module" src="../comune/barra.js"></script>
'''
HOME_META = dict(title='Exported WhatsApp chat viewer for iPhone and iPad | Whatool',
    desc='Open WhatsApp chat exports on iPhone and iPad and search them by word, sender or date. Free, no account, works offline, and your chats stay on your device.',
    og_title='Exported WhatsApp chat viewer for iPhone and iPad | Whatool',
    og_desc='Open the chats you export from WhatsApp and search them by word, sender or date.')
GUIDE_META = dict(title='How to export a WhatsApp chat on iPhone | Whatool',
    desc='Tap the chat’s name, then “Export chat”. The steps on iPhone, with or without media, what the .zip holds, and what to do when the option is missing.',
    og_title='How to export a WhatsApp chat on iPhone',
    og_desc='Tap the chat’s name, then “Export chat”. The steps on iPhone, with or without media, what the .zip holds, and what to do when the option is missing.',
    og_type='article', canonical='/en/guide/export-whatsapp-chat-iphone/')
