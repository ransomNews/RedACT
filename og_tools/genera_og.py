# ransomNews - anteprime social di tutte le card: r/SEQ.html e og/SEQ.png
# Lo esegue GitHub (.github/workflows/generate_og.yml) a ogni nuovo index.html
import json, re, html, os, glob, sys
from PIL import Image, ImageDraw, ImageFont

QUI = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
OUT = sys.argv[2] if len(sys.argv) > 2 else '.'
B = 'https://ransomnews.github.io/RedACT'
NS = 'Non specificato'

S = open(SRC, encoding='utf-8').read()
allr = []
for anno, j in sorted(re.findall(r'const DATA_(\d{4}) = (\[.*?\]);', S, re.S)):
    allr += json.loads(j)
if len(allr) < 977:
    sys.exit(f'ERRORE: lette solo {len(allr)} card, non cambio nulla')

base = Image.open(f'{QUI}/base.webp').convert('RGB').resize((1200, 857), Image.LANCZOS).crop((0, 110, 1200, 740))
cache = {}
def f(w, s):
    if (w, s) not in cache:
        cache[w, s] = ImageFont.truetype(f'{QUI}/Poppins-{w}.ttf', s)
    return cache[w, s]

def testo(v):
    return str(v or '').strip() or NS

os.makedirs(f'{OUT}/r', exist_ok=True)
os.makedirs(f'{OUT}/og', exist_ok=True)
e = html.escape
for i, r in enumerate(allr):
    seq = f'{i+1:05d}'
    nome = testo(r.get('VITTIMA'))
    raw = str(r.get('DATI', '')).strip().replace(',', '.')
    q = NS if not raw else ('0 GB' if float(raw) == 0 else f'{float(raw):,.2f} GB'.translate(str.maketrans(',.', '.,')))
    righe = [('Gruppo attaccante: ', testo(r.get('GRUPPO'))), ('Data rilevazione: ', testo(r.get('DATA'))), ('Totale dati esfiltrati: ', q)]

    im = base.copy()
    d = ImageDraw.Draw(im)
    size = 50
    while d.textlength(nome, font=f('Bold', size)) > 1000 and size > 34:
        size -= 2
    righe_nome = ['']
    for parola in nome.split():
        prova = (righe_nome[-1] + ' ' + parola).strip()
        if d.textlength(prova, font=f('Bold', size)) > 1000 and righe_nome[-1]:
            righe_nome.append(parola)
        else:
            righe_nome[-1] = prova
    # il nome intero, su piu' righe se serve (l'ultima resta allineata)
    for n, riga in enumerate(righe_nome):
        d.text((99, 255 - (len(righe_nome) - 1 - n) * (size + 8)), riga, font=f('Bold', size), fill='#fff', anchor='ls')
    d.rectangle((99, 279, 177, 283), fill='#ff0000')
    y = 350
    for k, v in righe:
        d.text((99, y), k, font=f('Light', 30), fill='#c4c4c4', anchor='ls')
        d.text((99 + d.textlength(k, font=f('Light', 30)), y), v, font=f('Bold', 30), fill='#fff', anchor='ls')
        y += 55
    # 256 colori: immagini molto piu' leggere
    im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(f'{OUT}/og/{seq}.png', optimize=True)

    t = e(nome)
    desc = e(' · '.join(k + v for k, v in righe))
    with open(f'{OUT}/r/{seq}.html', 'w', encoding='utf-8') as out:
        out.write(f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="UTF-8">
<title>{t} · ransomNews</title>
<meta property="og:type" content="article">
<meta property="og:site_name" content="ransomNews">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{B}/r/{seq}.html">
<meta property="og:image" content="{B}/og/{seq}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script>location.replace('../#{seq}');</script>
</head>
<body><a href="../#{seq}">Apri la rivendicazione</a></body>
</html>
''')

# toglie i file di card che non esistono piu'
validi = {f'{i+1:05d}' for i in range(len(allr))}
for p in glob.glob(f'{OUT}/r/*.html') + glob.glob(f'{OUT}/og/*.png'):
    n = os.path.splitext(os.path.basename(p))[0]
    if re.fullmatch(r'\d{5}', n) and n not in validi:
        os.remove(p)
print(f'Anteprime create: {len(allr)}')
