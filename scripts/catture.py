"""Le catture dell'app per il sito (whatool-swift#537, docs/percorso.md «Il sito segue l'app»).

Le catture le produce il progetto Swift e restano nel suo perimetro (sito/catture/ del repository
dell'app). Questo script le va a prendere lì e ne ricava le versioni per il web in public/catture/,
con gli stessi nomi: una cattura nuova con lo stesso nome entra nelle pagine senza toccarle.

    python3 scripts/catture.py <cartella delle catture>            # le inglesi, in public/catture/
    python3 scripts/catture.py <cartella delle catture>/it it      # una lingua, in public/catture/it/ (whatool-swift#550)

Le pagine di una lingua usano le sue catture e, dove una manca, quella inglese (captureFile in src/lib/site.ts).

- PNG -> WebP alla larghezza che serve (iPhone 780 px, il doppio della cornice più larga; iPad 1200 px). WebP e non
  JPEG (#6): a parità di aspetto pesa meno della metà, e lo leggono tutti i browser da Safari 14. Serve cwebp
  (brew install webp); ffmpeg prepara l'immagine senza perdite, cwebp la comprime una volta sola.
- MP4 -> MP4 H.264 senza audio a 720 px, più l'immagine di attesa in WebP: il primo fotogramma, o l'ultimo
  dove la registrazione finisce sul risultato (FINE). TAGLIO toglie i primi secondi di una registrazione
  che comincia a metà di una transizione.
- RITAGLI: dettagli della cattura intera, a tutta larghezza e alla risoluzione della cattura (1320 px),
  fra due altezze in pixel della cattura originale (1320 x 2868), per mostrare grande ciò che la frase dice.
  Si ritaglia e si ingrandisce, non si disegna sopra. Quando una cattura cambia, le altezze vanno ricontrollate.
Copia anche il manifesto, che dice da quale versione dell'app vengono.
"""
import json, os, subprocess, sys, tempfile

SITE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(SITE, 'public', 'catture')
WIDTH = {'iPhone18ProMax': 780, 'iPadPro13M5': 1200}
TAGLIO = {'video-cerca': 0.5}   # solo la registrazione inglese: quelle delle altre lingue partono dalla chat ferma
FINE = {'video-cerca', 'video-merge', 'video-importa'}
RITAGLI = {  # nome del ritaglio: (cattura, da y, a y[, dispositivo[, margine tolto a destra e a sinistra]]); un ritaglio dell'iPad si riduce a 1320 px
    'ritaglio-condividi': ('condividi', 790, 1975),   # il foglio di condivisione intero
    # i dettagli di una schermata partono sotto la barra di stato (160 px): niente ora, isola e batteria in un ritaglio,
    # che altrimenti sembra un telefono schiacciato (#38). Resta la barra del titolo, che dice quale schermata è.
    'ritaglio-lista': ('lista', 160, 1478),     # fino a «Lisbon 2026»
    'ritaglio-cerca': ('cerca-chat', 160, 1330),   # fino al primo risultato e al segno che separa i messaggi
    'ritaglio-filtri': ('filtri', 1390, 2856, 'iPhone18ProMax', 40),   # il foglio Filtri da Cancel a «To»; via i bordi, dove spunta la chat sotto
    'ritaglio-importa': ('importa', 900, 2160),
    'ritaglio-file': ('file', 160, 1700),
    'ritaglio-impostazioni': ('impostazioni', 230, 1150),
    'ritaglio-bug': ('impostazioni', 1530, 2720),
    'ritaglio-ripristina': ('ripristina', 2290, 2550),
    # la FAQ, «The app»: tre schermate riconoscibili dalla barra del titolo, alla stessa proporzione (sull'iPad la barra di stato finisce a 52 px)
    'ritaglio-app-cerca': ('cerca-tutte', 160, 1190),
    'ritaglio-app-merge': ('merge-scelta', 160, 1190),
    'ritaglio-app-ipad': ('cerca-chat', 52, 1663, 'iPadPro13M5'),
}
# Dove in una lingua i testi sono più lunghi e le righe si spostano (#3). I tre ritagli della FAQ restano alla stessa proporzione fra loro.
APP = {  # il primo risultato va su due righe
    'ritaglio-app-cerca': ('cerca-tutte', 160, 1215),
    'ritaglio-app-merge': ('merge-scelta', 160, 1215),
    'ritaglio-app-ipad': ('cerca-chat', 52, 1702, 'iPadPro13M5'),
}
RITAGLI_LINGUA = {
    # il foglio Filtri si ferma prima dell'angolo in basso, dove spunta un messaggio della chat sotto
    'es': {**APP, 'ritaglio-filtri': ('filtri', 1390, 2834, 'iPhone18ProMax', 40)},
    'pt': {**APP, 'ritaglio-filtri': ('filtri', 1390, 2806, 'iPhone18ProMax', 40)},
    'it': {**APP, 'ritaglio-filtri': ('filtri', 1390, 2760, 'iPhone18ProMax', 40)},   # le persone vanno su due righe: si ferma a «Dal»
    # il foglio arriva fino al bordo: un margine più largo toglie la chat che spunta ai lati, fuori dal riquadro di Von e Bis
    'de': {**APP, 'ritaglio-filtri': ('filtri', 1390, 2846, 'iPhone18ProMax', 78)},
    'id': {**APP, 'ritaglio-filtri': ('filtri', 1390, 2842, 'iPhone18ProMax', 78)},
    # «Sélectionner» è lungo e il titolo scende sotto la barra: la lista si allunga di 100 px, e così i tre ritagli della FAQ;
    # le persone vanno su due righe e «Au» esce dallo schermo: il foglio Filtri si ferma a «Du», come l'italiano a «Dal»
    'fr': {
        'ritaglio-lista': ('lista', 160, 1578),
        'ritaglio-app-cerca': ('cerca-tutte', 160, 1315),
        'ritaglio-app-merge': ('merge-scelta', 160, 1315),
        'ritaglio-app-ipad': ('cerca-chat', 52, 1858, 'iPadPro13M5'),
        'ritaglio-filtri': ('filtri', 1390, 2766, 'iPhone18ProMax', 40),
    },
    # gli anni dell'Egira vanno su due righe e sotto «إلى» spunta un messaggio della chat: il foglio Filtri si ferma a «من»
    'ar': {'ritaglio-filtri': ('filtri', 1390, 2644, 'iPhone18ProMax', 40)},
    # il foglio arriva fino al bordo: un margine più largo toglie la chat che spunta ai lati, e si ferma sopra il nome sotto
    'tr': {'ritaglio-filtri': ('filtri', 1390, 2832, 'iPhone18ProMax', 78)},
}


def run(*a):
    subprocess.run(a, check=True)


def webp(ffmpeg_in, vf, out):
    """Un'immagine per il web: ffmpeg la prepara (taglio, scala) senza perdite, cwebp la comprime."""
    with tempfile.TemporaryDirectory() as tmp:
        png = os.path.join(tmp, 'i.png')
        run('ffmpeg', '-v', 'error', '-y', *ffmpeg_in, '-vf', vf, '-frames:v', '1', png)
        run('cwebp', '-quiet', '-q', '82', '-m', '6', '-sharp_yuv', '-metadata', 'none', png, '-o', os.path.join(OUT, out + '.webp'))


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    global OUT
    src_dir = os.path.abspath(sys.argv[1])
    lang = sys.argv[2] if len(sys.argv) > 2 else None
    if lang:
        OUT = os.path.join(OUT, lang)
    man = json.load(open(os.path.join(src_dir, 'manifest.json')))
    os.makedirs(OUT, exist_ok=True)
    for f in man['files']:
        name, ext = os.path.splitext(f)
        w = WIDTH.get(name.split('__')[1], 780)
        src = os.path.join(src_dir, f)
        if ext == '.png':
            webp(['-i', src], f'scale={w}:-2:flags=lanczos', name)
        elif ext == '.mp4':
            base = name.split('__')[0]
            cut = ['-ss', str(TAGLIO[base])] if base in TAGLIO and not lang else []
            run('ffmpeg', '-v', 'error', '-y', *cut, '-i', src, '-an', '-vf', 'scale=720:-2:flags=lanczos', '-c:v', 'libx264', '-preset', 'slow', '-crf', '27',
                '-pix_fmt', 'yuv420p', '-movflags', '+faststart', os.path.join(OUT, name + '.mp4'))
            at = ['-sseof', '-0.2'] if base in FINE else cut
            webp([*at, '-i', src], 'scale=720:-2:flags=lanczos', name)
    crops = {**RITAGLI, **RITAGLI_LINGUA.get(lang, {})}
    missing = []
    for out, (base, y0, y1, *dev) in crops.items():
        src = os.path.join(src_dir, f"{base}__{dev[0] if dev else 'iPhone18ProMax'}.png")
        if lang and not os.path.exists(src):   # la cattura manca in questa lingua: la pagina usa il ritaglio inglese
            missing.append(out)
            continue
        x = dev[1] if len(dev) > 1 else 0
        webp(['-i', src], f"crop=iw-{2 * x}:{y1 - y0}:{x}:{y0},scale='min(iw,1320)':-2:flags=lanczos", out)
    json.dump(man, open(os.path.join(OUT, 'manifest.json'), 'w'), indent=2, ensure_ascii=False)
    print(f"{len(man['files'])} catture e {len(crops) - len(missing)} ritagli da {src_dir} (app {man.get('app_version')}, {man.get('generated')})")
    if missing:
        print('restano in inglese:', ', '.join(missing))


if __name__ == '__main__':
    main()
