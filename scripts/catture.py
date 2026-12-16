"""Le catture dell'app per il sito (whatool-swift#537, docs/percorso.md «Il sito segue l'app»).

Le catture le produce il progetto Swift e restano nel suo perimetro (sito/catture/ del repository
dell'app). Questo script le va a prendere lì e ne ricava le versioni per il web in public/catture/,
con gli stessi nomi: una cattura nuova con lo stesso nome entra nelle pagine senza toccarle.

    python3 scripts/catture.py <cartella delle catture>

- PNG -> JPEG alla larghezza che serve (iPhone 780 px, il doppio della cornice più larga; iPad 1200 px).
- MP4 -> MP4 H.264 senza audio a 720 px, più l'immagine di attesa in JPEG: il primo fotogramma, o l'ultimo
  dove la registrazione finisce sul risultato (FINE). TAGLIO toglie i primi secondi di una registrazione
  che comincia a metà di una transizione.
- RITAGLI: dettagli della cattura intera, a tutta larghezza e alla risoluzione della cattura (1320 px),
  fra due altezze in pixel della cattura originale (1320 x 2868), per mostrare grande ciò che la frase dice.
  Si ritaglia e si ingrandisce, non si disegna sopra. Quando una cattura cambia, le altezze vanno ricontrollate.
Copia anche il manifesto, che dice da quale versione dell'app vengono.
"""
import json, os, subprocess, sys

SITE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(SITE, 'public', 'catture')
WIDTH = {'iPhone18ProMax': 780, 'iPadPro13M5': 1200}
TAGLIO = {'video-cerca': 0.5}
FINE = {'video-cerca', 'video-merge', 'video-importa'}
RITAGLI = {  # nome del ritaglio: (cattura, da y, a y[, dispositivo]); un ritaglio dell'iPad si riduce a 1320 px
    'ritaglio-condividi': ('condividi', 790, 1975),   # il foglio di condivisione intero
    # i dettagli di una schermata partono sotto la barra di stato (160 px): niente ora, isola e batteria in un ritaglio,
    # che altrimenti sembra un telefono schiacciato (#38). Resta la barra del titolo, che dice quale schermata è.
    'ritaglio-lista': ('lista', 160, 1478),     # fino a «Lisbon 2026»
    'ritaglio-cerca': ('cerca-chat', 160, 1330),   # fino al primo risultato e al segno che separa i messaggi
    'ritaglio-tutte': ('cerca-tutte', 160, 1970),  # fino all'ultimo messaggio di Family, prima della fascia che separa le chat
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


def run(*a):
    subprocess.run(a, check=True)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src_dir = os.path.abspath(sys.argv[1])
    man = json.load(open(os.path.join(src_dir, 'manifest.json')))
    os.makedirs(OUT, exist_ok=True)
    for f in man['files']:
        name, ext = os.path.splitext(f)
        w = WIDTH.get(name.split('__')[1], 780)
        src = os.path.join(src_dir, f)
        if ext == '.png':
            run('ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f'scale={w}:-2:flags=lanczos', '-q:v', '3', os.path.join(OUT, name + '.jpg'))
        elif ext == '.mp4':
            base = name.split('__')[0]
            cut = ['-ss', str(TAGLIO[base])] if base in TAGLIO else []
            run('ffmpeg', '-v', 'error', '-y', *cut, '-i', src, '-an', '-vf', 'scale=720:-2:flags=lanczos', '-c:v', 'libx264', '-preset', 'slow', '-crf', '27',
                '-pix_fmt', 'yuv420p', '-movflags', '+faststart', os.path.join(OUT, name + '.mp4'))
            at = ['-sseof', '-0.2'] if base in FINE else cut
            run('ffmpeg', '-v', 'error', '-y', *at, '-i', src, '-vf', 'scale=720:-2:flags=lanczos', '-frames:v', '1', '-q:v', '3', os.path.join(OUT, name + '.jpg'))
    for out, (base, y0, y1, *dev) in RITAGLI.items():
        src = os.path.join(src_dir, f"{base}__{dev[0] if dev else 'iPhone18ProMax'}.png")
        run('ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f"crop=iw:{y1 - y0}:0:{y0},scale='min(iw,1320)':-2:flags=lanczos", '-q:v', '3', os.path.join(OUT, out + '.jpg'))
    json.dump(man, open(os.path.join(OUT, 'manifest.json'), 'w'), indent=2, ensure_ascii=False)
    print(f"{len(man['files'])} catture e {len(RITAGLI)} ritagli da {src_dir} (app {man.get('app_version')}, {man.get('generated')})")


if __name__ == '__main__':
    main()
