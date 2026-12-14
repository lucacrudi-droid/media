"""022 · Ringraziamento dopo l'evento «Il prezzo di una scelta» (dom 13/12/2026, Acquario Studios, Torino).
Carosello 3 slide (rivisto 14/12: tolta la foto della sala, testo ridistribuito; slide finale a foto intera) 1080×1350, stile v2, foto di Luca Crudi (inviate da lui il 14/12/2026).
1 copertina: i tavoli in gioco · 2 complimenti ai tavoli (tavolo Intuizione) · 3 grazie ad Acquario, Giulia Vola e VALE (sala allestita) · 4 grazie ai partecipanti (Luca)
Uso: python3 build_022_grazie.py <cartella output>
"""
import os, sys
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, "..", "strumenti"))
import stile_v2 as v
from PIL import Image, ImageDraw

OUT = sys.argv[1] if len(sys.argv) > 1 else QUI
os.makedirs(OUT, exist_ok=True)
FOTO = os.path.join(QUI, "foto")
def foto(n): return Image.open(os.path.join(FOTO, n)).convert("RGB")

RUB = "Il prezzo di una scelta"
NUM = "13 · 12 · 2026"
CRED = "Foto Luca Crudi"

# 1 · copertina: la sala durante l'indagine (fascia centrale della foto verticale)
tav = foto("22_tavoli_in_gioco.jpg")             # 1932×2576
cover_src = tav.crop((0, 800, 1932, 2230))        # tavoli e giocatori, senza soffitto
img = v.photo_cover(cover_src, RUB, NUM, "Torino · ieri sera · Acquario Studios",
                    "Il caso è stato riaperto.", "Grazie a tutti voi.", CRED, page="1/3")
img.save(os.path.join(OUT, "022_grazie_1.png"), optimize=True)

# 2 · complimenti ai tavoli + grazie a chi ci ha ospitato (testo della ex slide 3, foto tolta su richiesta di Luca 14/12)
intu = foto("22_tavolo_intuizione.jpg")           # 2576×1932
img = v.photo_text_slide(intu, (150, 350, 2350, 1600), RUB, NUM,
    "Complimenti ai tavoli", "Gli indizi erano gli stessi, le scelte no",
    "È grazie alle vostre scelte se la giustizia ha potuto riaprire il caso.\n\n"
    "Grazie ad Acquario Studios e a Giulia Vola per averci accolto, e a VALE – Polo Culturale Valentino, "
    "che ci ha voluti nella festa di apertura della nuova Biblioteca Centrale.", page="2/3", credit=CRED)
d = ImageDraw.Draw(img)
tags = "@acquariolibri  ·  @giuliavola_vola  ·  @valepoloculturale"
v.tracked(d, v.M, v.H - 150, tags.upper(), v.B_MED(20), v.GOLD, 3)
img.save(os.path.join(OUT, "022_grazie_2.png"), optimize=True)

# 3 · grazie ai partecipanti: foto intera, testo minimo
luca = foto("22_luca_crudi.jpg")                  # 1932×2576
W, H, M = v.W, v.H, v.M
img = v.vignette(v.grade(luca, (W, H)), 0.25)
shade = Image.new("L", (W, H), 0)
sd = ImageDraw.Draw(shade)
for y in range(H):
    a = 0
    if y < 160: a = int(200 * (1 - y / 160) ** 0.7)
    if y > H - 470: a = max(a, int(225 * ((y - (H - 470)) / 470) ** 0.9))
    sd.line([(0, y), (W, y)], fill=a)
img.paste(Image.new("RGB", (W, H), v.INK), (0, 0), shade)
d = ImageDraw.Draw(img)
v.tracked(d, M, 52, RUB.upper(), v.B_MED(22), v.PAPER, 5)
v.tracked(d, W - M - v.tw(d, NUM, v.B_MED(22), 5), 52, NUM, v.B_MED(22), v.PAPER, 5)
cf = v.B_LIGHT(16); cw = d.textlength(CRED, font=cf)
cy = H - 400
d.rectangle((W - M - cw - 10, cy - 5, W - M + 10, cy + 22), fill=v.INK)
d.text((W - M - cw, cy), CRED, font=cf, fill=(235, 232, 225))
d.rectangle([M, H - 330, M + 120, H - 324], fill=v.RED)
d.text((M, H - 300), "OLTRE OGNI ASPETTATIVA.", font=v.H_BOLD(84), fill=v.PAPER)
d.text((M, H - 200), "Grazie a ogni investigatore.", font=v.font("EBGaramond-Italic.ttf", 46), fill=(232, 150, 150))
v.tracked(d, M, H - 92, "LUCA CRUDI", v.H_SEMI(26), v.PAPER, 7)
d.text((W - M - d.textlength("3/3", font=v.B_REG(22)), H - 90), "3/3", font=v.B_REG(22), fill=v.GOLD)
img.save(os.path.join(OUT, "022_grazie_3.png"), optimize=True)
print("ok")
