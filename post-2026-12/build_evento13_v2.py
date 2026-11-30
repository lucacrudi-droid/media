"""Post 019 · Evento «Il prezzo di una scelta» (dom 13/12/2026, 17:30, Acquario Studios) nel programma
dell'apertura della nuova Biblioteca Centrale di Torino (VALE, 11–13/12/2026) · stile v2, carosello 4 slide (30/11/2026). Ordine: 1 locandina, 2 copertina, 3 biblioteca, 4 come partecipare.
Uso: python3 build_evento13_v2.py <cartella foto> <cartella output>
Foto: locandina_vale.jpg (locandina ufficiale VALE, inviata da Luca il 30/11 con permesso di condividerla taggando
@valepoloculturale); nervi_1950.jpg e esterno_2021.jpg (Wikimedia Commons, CC BY-SA 4.0). Senza foto Commons la
copertina usa un dettaglio della volta della locandina.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "strumenti"))
import stile_v2 as v
from PIL import Image, ImageDraw

FOTO, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
R, N, TOT = "EVENTO", "019", 4

def foto(n):
    p = os.path.join(FOTO, n)
    return Image.open(p).convert("RGB") if os.path.exists(p) else None

loc, nervi, est = foto("locandina_vale.jpg"), foto("nervi_1950.jpg"), foto("esterno_2021.jpg")
C_NERVI = "Torino Esposizioni, il salone di Nervi, 1950 · Biblioteca civica centrale di Torino · CC BY-SA 4.0"
C_EST = "Torino Esposizioni, 2021 · foto Mastrocom · CC BY-SA 4.0"
C_LOC = "La volta di Palazzo Nervi · dalla locandina ufficiale VALE"

s = []
# 1 · copertina
if nervi is not None:
    s.append(v.photo_cover(nervi, R, N, "Torino · domenica 13 dicembre · ore 17:30",
        "Il detective\nsei tu.", "Un ragazzo scomparso. Un fascicolo da riaprire.", C_NERVI, f"2/{TOT}"))
else:  # copertina tipografica con una fascia della volta di Nervi presa dalla locandina (parte senza testi)
    img = Image.new("RGB", (v.W, v.H), v.PAPER)
    w, h = loc.size
    band = loc.crop((0, 0, w, int(0.098 * h)))
    bh = round(band.size[1] * v.W / w)
    img.paste(band.resize((v.W, bh), Image.LANCZOS), (0, 0))
    top = Image.new("L", (v.W, 130), 0); td = ImageDraw.Draw(top)
    for y in range(130):
        td.line([(0, y), (v.W, y)], fill=int(200 * (1 - y / 130) ** 0.7))
    img.paste(Image.new("RGB", (v.W, 130), v.INK), (0, 0), top)
    d = ImageDraw.Draw(img)
    v.tracked(d, v.M, 52, R, v.B_MED(22), v.PAPER, 5)
    v.tracked(d, v.W - v.M - v.tw(d, N, v.B_MED(22), 5), 52, N, v.B_MED(22), v.PAPER, 5)
    cf = v.B_LIGHT(16); cw = d.textlength(C_LOC, font=cf); cx = v.W - v.M - cw; cy = bh - 34
    d.rectangle((cx - 10, cy - 5, v.W - v.M + 10, cy + 22), fill=v.INK)
    d.text((cx, cy), C_LOC, font=cf, fill=(235, 232, 225))
    d.rectangle([0, bh, v.W, bh + 6], fill=v.RED)
    y = bh + 120
    v.tracked(d, v.M, y, "Torino · domenica 13 dicembre · ore 17:30".upper(), v.B_MED(24), v.GOLD, 5)
    y += 70
    tf = v.H_BOLD(150)
    for line in ["IL DETECTIVE", "SEI TU."]:
        d.text((v.M, y), line, font=tf, fill=v.INK); y += 150
    rf = v.font("EBGaramond-Italic.ttf", 50)
    for line in ["Un ragazzo scomparso.", "Un fascicolo da riaprire."]:
        d.text((v.M, y + 30), line, font=rf, fill=v.RED); y += 64
    y += 80
    d.rectangle([v.M, y, v.M + 120, y + 6], fill=v.GOLD)
    d.text((v.M, y + 30), "«Il prezzo di una scelta» · gioco d’indagine dal vivo", font=v.font("EBGaramond.ttf", 36), fill=v.INK)
    d.text((v.M, y + 78), "per l’apertura della nuova Biblioteca Centrale", font=v.font("EBGaramond.ttf", 36), fill=v.INK)
    v.footer(d, f"2/{TOT}")
    s.append(img)

# 2 · locandina ufficiale su carta
img = Image.new("RGB", (v.W, v.H), v.PAPER)
d = ImageDraw.Draw(img)
v.header(d, R, N)
d.rectangle([v.M, 120, v.W - v.M, 121], fill=v.GOLD)
ph = 1040
pw = round(loc.size[0] * ph / loc.size[1])
x0, y0 = (v.W - pw) // 2, 150
img.paste(Image.new("RGB", (pw + 12, ph + 12), (210, 203, 190)), (x0 - 2, y0 + 4))  # ombra leggera
img.paste(loc.resize((pw, ph), Image.LANCZOS), (x0, y0))
cap = "Locandina ufficiale · VALE Polo Culturale Valentino · @valepoloculturale"
f = v.B_LIGHT(20)
d.text(((v.W - d.textlength(cap, font=f)) // 2, y0 + ph + 22), cap, font=f, fill=(110, 106, 98))
v.footer(d, f"1/{TOT}")
s.insert(0, img)  # la locandina è la prima slide (richiesta di Luca, 30/11)

# 3 · la biblioteca
body3 = ("L’11 dicembre apre la nuova Biblioteca Centrale di Torino, nel Palazzo Nervi di Torino Esposizioni. "
         "Tre giorni di festa, fino al 13, anche fuori dalle sue mura: «Il quartiere in festa», "
         "tra il Parco del Valentino e San Salvario. «Il prezzo di una scelta» è nel programma ufficiale.")
if est is not None:
    s.append(v.photo_text_slide(est, (0, 0, est.size[0], est.size[1]), R, N, "Apre la Biblioteca Centrale",
        "11–13 dicembre · Torino Esposizioni", body3, f"3/{TOT}", credit=C_EST))
else:
    s.append(v.text_slide(R, N, "Apre la Biblioteca Centrale", "11–13 dicembre · Torino Esposizioni", body3, f"3/{TOT}"))

# 4 · come partecipare
body4 = ("Domenica 13 dicembre, ore 17:30\nAcquario Studios · via Ormea 2e, Torino\n\n"
         "Tre tavoli investigativi:\ngli indizi sono gli stessi, le scelte no.\n"
         "A seguire aperitivo e firmacopie.\n\n"
         "Prenotazioni: lucacrudi.com\nWhatsApp 339 586 5887")
s.append(v.text_slide(R, N, "Come partecipare", "Gioco d’indagine dal vivo · da La linea bianca", body4, f"4/{TOT}"))

for i, im in enumerate(s, 1):
    im.save(os.path.join(OUT, f"019_evento13_{i}.png"))
print("ok", len(s))
