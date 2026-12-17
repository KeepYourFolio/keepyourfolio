# Refait la version de test mobile à partir de mobile/ (à lancer depuis la racine du dépôt : python3 -I atelier-m7/fabriquer.py)
# Mêmes données que l'appli mobile (même adresse de site), mais réserves hors ligne, nom et icône à part.
import os, shutil, json
from PIL import Image, ImageDraw, ImageFont
SRC, DST = 'mobile', 'atelier-m7'
for n in os.listdir(SRC):
    a, b = os.path.join(SRC, n), os.path.join(DST, n)
    if os.path.isdir(a):
        shutil.rmtree(b, ignore_errors=True); shutil.copytree(a, b)
    else:
        shutil.copy2(a, b)
def edit(n, pairs):
    p = os.path.join(DST, n); s = open(p, encoding='utf-8', newline='').read()
    for old, new in pairs:
        assert old in s, (n, old); s = s.replace(old, new)
    open(p, 'w', encoding='utf-8', newline='').write(s)
edit('sw.js', [('"kyfm-lourd"', '"kyflab-lourd"'), ('CACHE="kyfm-', 'CACHE="kyflab-'), ('indexOf("kyfm-")', 'indexOf("kyflab-")')])
edit('index.html', [('"kyfm-lourd"', '"kyflab-lourd"'), ('indexOf("kyfm-")', 'indexOf("kyflab-")'), ('st="kyfm."', 'st="kyfm.lab."'),
    ('<title>Keep Your Folio Mobile</title>', '<title>Keep Your Folio Atelier</title>\n<meta name="robots" content="noindex, nofollow">'),
    ('content="Keep Your Folio Mobile"', 'content="KYF Atelier"')])
m = os.path.join(DST, 'manifest.webmanifest'); j = json.load(open(m, encoding='utf-8'))
j['name'], j['short_name'] = 'Keep Your Folio Atelier', 'Atelier'
json.dump(j, open(m, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
for n in os.listdir(DST):
    if (n.startswith('icon-') or n == 'apple-touch-icon.png') and n.endswith('.png'):
        p = os.path.join(DST, n); im = Image.open(p).convert('RGBA'); w, h = im.size; d = ImageDraw.Draw(im)
        d.rectangle([int(w*.14), int(h*.66), int(w*.86), int(h*.86)], fill=(124, 58, 237, 255))
        f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(h*.14))
        d.text((w/2, h*.76), 'TEST', font=f, fill=(255, 255, 255, 255), anchor='mm'); im.save(p)
print('atelier-m7 refait')
