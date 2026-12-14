"""022 · Ringraziamento dopo l'evento «Il prezzo di una scelta» (dom 13/12/2026, Acquario Studios, Torino).
Carosello 3 slide (rivisto 14/12: tolta la foto della sala, testo ridistribuito; slide finale a foto intera) 1080×1350, stile v2, foto di Luca Crudi (inviate da lui il 14/12/2026).
1 copertina: i tavoli in gioco · 2 complimenti ai tavoli (tavolo Intuizione) · 3 grazie ad Acquario, Giulia Vola e VALE (sala allestita) · 4 grazie ai partecipanti (Luca)
Uso: python3 build_022_grazie.py <cartella output>
"""
import os, sys
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, "..", "strumenti"))
import stile_v2 as v
from PIL import Image, ImageDraw, ImageEnhance, ImageOps, ImageFilter

# Foto di Luca (non d'archivio): trattamento più vivo e contrastato al posto del viraggio «archivio» (richiesta di Luca 14/12: «colori piatti e spenti»)
def grade_vivo(photo, size):
    p = ImageOps.fit(photo.convert("RGB"), size, Image.LANCZOS, centering=(0.5, 0.45))
    p = ImageOps.autocontrast(p, cutoff=1)
    p = ImageEnhance.Color(p).enhance(1.28)
    p = ImageEnhance.Contrast(p).enhance(1.16)
    p = Image.blend(p, Image.new("RGB", size, (200, 120, 60)), 0.05)
    return p.filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=3))
v.grade = grade_vivo
RED_VIVO = (226, 62, 72)

def full_bleed(photo, kicker, title, red, page, credit, title_size=96):
    W, H, M = v.W, v.H, v.M
    img = v.vignette(grade_vivo(photo, (W, H)), 0.18)
    shade = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(shade)
    for y in range(H):
        a = int(190 * (1 - y / 170) ** 0.7) if y < 170 else 0
        if y > H - 760: a = max(a, int(248 * min(1, (y - (H - 760)) / 470) ** 1.1))
        sd.line([(0, y), (W, y)], fill=a)
    img.paste(Image.new("RGB", (W, H), v.INK), (0, 0), shade)
    d = ImageDraw.Draw(img)
    v.tracked(d, M, 52, RUB.upper(), v.B_MED(22), v.PAPER, 5)
    v.tracked(d, W - M - v.tw(d, NUM, v.B_MED(22), 5), 52, NUM, v.B_MED(22), v.PAPER, 5)
    tf = v.H_BOLD(title_size)
    lines = v.wrap(d, title.upper(), tf, W - 2 * M)
    y = H - 175 - 70 - len(lines) * title_size
    cf = v.B_LIGHT(16); cw = d.textlength(credit, font=cf)
    d.rectangle((W - M - cw - 10, y - 150, W - M + 10, y - 123), fill=v.INK)
    d.text((W - M - cw, y - 145), credit, font=cf, fill=(235, 232, 225))
    d.rectangle([M, y - 70, M + 140, y - 62], fill=RED_VIVO)
    if kicker:
        v.tracked(d, M, y - 42, kicker.upper(), v.B_MED(24), v.GOLD, 5)
    for line in lines:
        d.text((M, y), line, font=tf, fill=v.PAPER); y += title_size
    d.text((M, y + 10), red, font=v.font("EBGaramond-Italic.ttf", 50), fill=RED_VIVO)
    v.tracked(d, M, H - 92, "LUCA CRUDI", v.H_SEMI(26), v.PAPER, 7)
    d.text((W - M - d.textlength(page, font=v.B_REG(22)), H - 90), page, font=v.B_REG(22), fill=v.GOLD)
    return img

OUT = sys.argv[1] if len(sys.argv) > 1 else QUI
os.makedirs(OUT, exist_ok=True)
FOTO = os.path.join(QUI, "foto")
def foto(n): return Image.open(os.path.join(FOTO, n)).convert("RGB")

RUB = "Il prezzo di una scelta"
NUM = "13 · 12 · 2026"
CRED = "Foto Luca Crudi"

# 1 · copertina: la sala durante l'indagine (fascia centrale della foto verticale)
tav = foto("22_tavoli_in_gioco.jpg")             # 1932×2576
cover_src = tav.crop((0, 380, 1932, 2576))        # tavoli e giocatori a tutta pagina
img = full_bleed(cover_src, "Torino · ieri sera · Acquario Studios",
                 "Il caso è stato riaperto.", "Grazie a tutti voi.", "1/3", CRED, 104)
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
v.tracked(d, v.M, v.H - 150, tags.upper(), v.B_MED(20), v.RED, 3)
img.save(os.path.join(OUT, "022_grazie_2.png"), optimize=True)

# 3 · grazie ai partecipanti: foto intera, testo minimo
luca = foto("22_luca_crudi.jpg")                  # 1932×2576
img = full_bleed(luca, None, "Oltre ogni aspettativa.", "Grazie a ogni investigatore.", "3/3", CRED, 88)
img.save(os.path.join(OUT, "022_grazie_3.png"), optimize=True)
print("ok")
