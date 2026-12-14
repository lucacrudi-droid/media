"""022 · Ringraziamento dopo l'evento «Il prezzo di una scelta» (dom 13/12/2026, Acquario Studios, Torino).
Carosello 4 slide (rivisto 14/12: tolta la foto della sala vuota; griglia dei tre tavoli; motto finale «Ogni scelta ha un prezzo.») 1080×1350, stile v2, foto di Luca Crudi (inviate da lui il 14/12/2026).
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
    # 14/12 (seconda revisione): luci naturali, come negli scatti originali; solo un leggero recupero di colore e nitidezza
    p = ImageOps.fit(photo.convert("RGB"), size, Image.LANCZOS, centering=(0.5, 0.45))
    p = ImageEnhance.Color(p).enhance(1.08)
    p = ImageEnhance.Contrast(p).enhance(1.04)
    return p.filter(ImageFilter.UnsharpMask(radius=1.5, percent=35, threshold=3))
v.grade = grade_vivo
v.vignette = lambda img, strength=0: img   # niente vignettatura: luci come negli scatti originali
RED_VIVO = (226, 62, 72)

def full_bleed(photo, kicker, title, red, page, credit, title_size=96):
    W, H, M = v.W, v.H, v.M
    img = grade_vivo(photo, (W, H))
    shade = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(shade)
    for y in range(H):
        a = int(190 * (1 - y / 170) ** 0.7) if y < 170 else 0
        if y > H - 760: a = max(a, int(248 * min(1, (y - (H - 760)) / 400) ** 0.8))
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
                 "Il caso è stato riaperto.", "Grazie a tutti voi.", "1/4", CRED, 104)
img.save(os.path.join(OUT, "022_grazie_1.png"), optimize=True)

def grid_slide(page):
    """Griglia dei tre tavoli (Conoscenza grande a sinistra, Potere e Intuizione a destra) e testo sotto."""
    W, H, M = v.W, v.H, v.M
    img = Image.new("RGB", (W, H), v.PAPER)
    ph, g = 760, 6
    con = foto("22_tavolo_conoscenza.jpg").crop((330, 380, 1290, 1900))     # 1512×2016
    pot = foto("22_tavolo_potere.jpg").crop((330, 420, 2160, 1700))         # 2576×1932
    intu = foto("22_tavolo_intuizione.jpg").crop((120, 300, 2400, 1900))    # 2576×1932
    lw = (W - g) // 2; rh = (ph - g) // 2
    img.paste(grade_vivo(con, (lw, ph)), (0, 0))
    img.paste(grade_vivo(pot, (W - lw - g, rh)), (lw + g, 0))
    img.paste(grade_vivo(intu, (W - lw - g, ph - rh - g)), (lw + g, rh + g))
    top = Image.new("L", (W, 150), 0); td = ImageDraw.Draw(top)
    for y in range(150): td.line([(0, y), (W, y)], fill=int(200 * (1 - y / 150) ** 0.7))
    img.paste(Image.new("RGB", (W, 150), v.INK), (0, 0), top)
    d = ImageDraw.Draw(img)
    v.tracked(d, M, 52, RUB.upper(), v.B_MED(22), v.PAPER, 5)
    v.tracked(d, W - M - v.tw(d, NUM, v.B_MED(22), 5), 52, NUM, v.B_MED(22), v.PAPER, 5)
    cf = v.B_LIGHT(16); cw = d.textlength(CRED, font=cf); cy = ph - 34
    d.rectangle((W - M - cw - 10, cy - 5, W - M + 10, cy + 22), fill=v.INK)
    d.text((W - M - cw, cy), CRED, font=cf, fill=(235, 232, 225))
    d.rectangle([0, ph, W, ph + 6], fill=v.RED)
    y = ph + 44
    d.text((M, y), "COMPLIMENTI AI TAVOLI", font=v.H_BOLD(64), fill=v.INK); y += 74
    v.tracked(d, M, y, "CONOSCENZA · POTERE · INTUIZIONE", v.B_MED(22), v.GOLD, 5); y += 52
    bf = v.font("EBGaramond.ttf", 40)
    body = ("Ogni tavolo ha ricevuto indizi diversi: come ogni giorno, la realtà arriva a pezzi, "
            "costruita su misura per chi la riceve. Complimenti a tutti, e in particolare al tavolo Conoscenza, "
            "che anche contro le avversità ha dimostrato la sua tesi in modo ineccepibile.")
    for line in v.wrap(d, body, bf, W - 2 * M):
        d.text((M, y), line, font=bf, fill=v.INK); y += 56
    v.tracked(d, M, H - 92, "LUCA CRUDI", v.H_SEMI(26), v.INK, 7)
    d.text((W - M - d.textlength(page, font=v.B_REG(22)), H - 90), page, font=v.B_REG(22), fill=v.GOLD)
    return img

# 2 · complimenti ai tavoli (foto dei tre tavoli inviate da Luca il 14/12)
grid_slide("2/4").save(os.path.join(OUT, "022_grazie_2.png"), optimize=True)

# 3 · grazie a chi ci ha ospitato: dettaglio della sala durante il gioco
img = v.photo_text_slide(tav, (230, 1000, 1700, 1660), RUB, NUM,
    "Grazie a chi ci ha aperto le porte", "Acquario Studios · Giulia Vola · VALE",
    "Ad Acquario Studios e a Giulia Vola per averci accolto, e a VALE – Polo Culturale Valentino, "
    "che ci ha voluti nella festa di apertura della nuova Biblioteca Centrale.", page="3/4", credit=CRED)
d = ImageDraw.Draw(img)
tags = "@acquariolibri  ·  @giuliavola_vola  ·  @valepoloculturale"
v.tracked(d, v.M, v.H - 150, tags.upper(), v.B_MED(20), v.RED, 3)
img.save(os.path.join(OUT, "022_grazie_3.png"), optimize=True)

# 4 · grazie ai partecipanti: foto intera, testo minimo (motto rivisto 14/12)
luca = foto("22_luca_crudi.jpg")                  # 1932×2576
img = full_bleed(luca, None, "Ogni scelta ha un prezzo.", "Grazie a chi ha scelto di indagare.", "4/4", CRED, 88)
img.save(os.path.join(OUT, "022_grazie_4.png"), optimize=True)
print("ok")
