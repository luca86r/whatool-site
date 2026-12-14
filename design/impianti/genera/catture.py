"""Le catture dell'app per gli impianti (#5, whatool-swift#537).

Le catture le produce il progetto Swift e restano nel suo perimetro (sito/catture/ del repository
dell'app). Questo script le va a prendere lì e ne ricava le versioni per il web in
design/impianti/catture/, con gli stessi nomi: una cattura nuova con lo stesso nome entra nella
pagina senza toccare il layout (docs/percorso.md, «Il sito segue l'app»).

    python3 catture.py [<cartella delle catture>]

Senza argomento legge ../whatool/sito/catture accanto al repository del sito.
PNG -> JPEG alla larghezza che serve (iPhone 780 px, il doppio della cornice più larga; iPad 1200 px).
MP4 -> MP4 H.264 senza audio a 720 px, più l'immagine di attesa in JPEG: il primo fotogramma, o l'ultimo
dove la registrazione finisce sul risultato (FINE). TAGLIO toglie i primi secondi di una registrazione
che comincia a metà di una transizione (video-cerca parte mentre si chiude «Who are you in Family?»).
Copia anche il manifesto, che dice da quale versione dell'app vengono.
RITAGLI: dettagli ritagliati dalla cattura intera, a tutta larghezza, fra due altezze in pixel della cattura originale
(1320 x 2868), per mostrare grande ciò che la frase dice (docs/percorso.md, «Catture ritagliate e ingrandite»).
Si ritaglia e si ingrandisce, non si disegna sopra. Quando una cattura cambia, le altezze vanno ricontrollate.
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
SRC = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.normpath(os.path.join(SITE, '..', 'whatool', 'sito', 'catture'))
OUT = os.path.join(HERE, '..', 'catture')
WIDTH = {'iPhone18ProMax': 780, 'iPadPro13M5': 1200}
TAGLIO = {'video-cerca': 0.5}
FINE = {'video-cerca', 'video-merge', 'video-importa'}
RITAGLI = {  # nome del ritaglio: (cattura, da y, a y)
    'ritaglio-condividi': ('condividi', 800, 2240),
    'ritaglio-lista': ('lista', 0, 1440),
    'ritaglio-cerca': ('cerca-chat', 0, 1440),
    'ritaglio-tutte': ('cerca-tutte', 0, 2060),
    'ritaglio-merge': ('merge-scelta', 0, 1120),
    'ritaglio-importa': ('importa', 900, 2160),
    'ritaglio-file': ('file', 160, 1700),
    'ritaglio-impostazioni': ('impostazioni', 230, 1150),
    'ritaglio-bug': ('impostazioni', 1530, 2720),
    'ritaglio-ripristina': ('ripristina', 2290, 2550),
}

def run(*a):
    subprocess.run(a, check=True)

def main():
    man = json.load(open(os.path.join(SRC, 'manifest.json')))
    os.makedirs(OUT, exist_ok=True)
    for f in man['files']:
        name, ext = os.path.splitext(f)
        dev = name.split('__')[1]
        w = WIDTH.get(dev, 780)
        src = os.path.join(SRC, f)
        if ext == '.png':
            run('ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f'scale={w}:-2:flags=lanczos', '-q:v', '3', os.path.join(OUT, name + '.jpg'))
        elif ext == '.mp4':
            base = name.split('__')[0]
            cut = ['-ss', str(TAGLIO[base])] if base in TAGLIO else []
            run('ffmpeg', '-v', 'error', '-y', *cut, '-i', src, '-an', '-vf', 'scale=720:-2:flags=lanczos', '-c:v', 'libx264', '-preset', 'slow', '-crf', '27',
                '-pix_fmt', 'yuv420p', '-movflags', '+faststart', os.path.join(OUT, name + '.mp4'))
            at = ['-sseof', '-0.2'] if base in FINE else cut
            run('ffmpeg', '-v', 'error', '-y', *at, '-i', src, '-vf', 'scale=720:-2:flags=lanczos', '-frames:v', '1', '-q:v', '3', os.path.join(OUT, name + '.jpg'))
    for out, (base, y0, y1) in RITAGLI.items():
        src = os.path.join(SRC, base + '__iPhone18ProMax.png')
        run('ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f'crop=1320:{y1 - y0}:0:{y0},scale=1100:-2:flags=lanczos', '-q:v', '3', os.path.join(OUT, out + '.jpg'))
    json.dump(man, open(os.path.join(OUT, 'manifest.json'), 'w'), indent=2, ensure_ascii=False)
    print(f"{len(man['files'])} catture da {SRC} (app {man.get('app_version')}, {man.get('generated')})")

if __name__ == '__main__':
    main()
