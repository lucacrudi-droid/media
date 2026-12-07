"""021 · slide 2 (da post WhatsApp «Il caso si allarga» (2/12/2026), 1080×1350.
Testate verificate il 2/12/2026: hanno scritto del programma di apertura della Biblioteca Centrale (27/11–1/12/2026).
Uso: python3 build_evento13_risonanza.py <cartella output>
"""
import os, sys
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, "..", "strumenti"))
import stile_v2 as v
from PIL import Image, ImageDraw

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H, M = 1080, 1350, v.M
loc = Image.open(os.path.join(QUI, "foto", "19_locandina_vale.jpg")).convert("RGB")
img = Image.new("RGB", (W, H), v.PAPER); d = ImageDraw.Draw(img)

foto_h = 210
w, h = loc.size
ph = v.vignette(v.grade(loc.crop((0, int(h * 0.195), w, int(h * 0.305))), (W, foto_h)), 0.35)
ombra = Image.new("L", (W, foto_h), 0); od = ImageDraw.Draw(ombra)
for yy in range(130): od.line((0, yy, W, yy), fill=int(190 * (1 - yy / 130)))
img.paste(Image.composite(Image.new("RGB", (W, foto_h), v.INK), ph, ombra), (0, 0))
d.rectangle((0, foto_h, W, foto_h + 6), fill=v.RED)
v.tracked(d, M, 56, "EVENTO · TORINO", v.B_MED(22), v.PAPER, 5)

y = foto_h + 50
v.tracked(d, M, y, "«IL PREZZO DI UNA SCELTA» · 13 DICEMBRE", v.B_MED(26), v.GOLD, 4); y += 60
for r in ["IL CASO", "SI ALLARGA."]:
    d.text((M, y), r, font=v.H_BOLD(112), fill=v.INK); y += 110
y += 14
fr = v.font("EBGaramond-Italic.ttf", 44)
for r in ["L’indagine è nel programma ufficiale", "della nuova Biblioteca Centrale di Torino."]:
    d.text((M, y), r, font=fr, fill=v.RED); y += 54
y += 30
d.rectangle((M, y, M + 80, y + 4), fill=v.GOLD); y += 32
v.tracked(d, M, y, "LA FESTA È RACCONTATA DA", v.B_MED(22), v.GOLD, 4); y += 44
testate = ["TorinoToday · Torino Oggi · Quotidiano Piemontese",
           "Il Torinese · Torino Cronaca · Torino Magazine",
           "Mole24 · Mentelocale · Guida Torino",
           "in diretta: Radio Banda Larga · Usmaradio"]
for r in testate:
    d.text((M, y), r, font=v.font("EBGaramond.ttf", 40), fill=v.INK); y += 52
y += 26
for riga in ["Posti esauriti, c’è una lista d’attesa: se sei prenotato e non puoi",
            "venire, disdici per lasciare il posto a chi aspetta."]:
    d.text((M, y), riga, font=v.font("EBGaramond-Italic.ttf", 32), fill=v.RED); y += 40
y += 24
d.rectangle((M, y, W - M, y + 116), fill=v.INK)
v.tracked(d, M + 32, y + 20, "DOMENICA 13 DICEMBRE · ORE 17:30", v.H_SEMI(28), v.GOLD, 4)
d.text((M + 32, y + 60), "Acquario Studios · via Ormea 2e  ·  lucacrudi.com", font=v.B_MED(30), fill=v.PAPER)
v.tracked(d, M, H - 92, "LUCA CRUDI", v.H_SEMI(26), v.INK, 7)
tag = "@valepoloculturale"
d.text((W - M - d.textlength(tag, font=v.B_MED(24)), H - 94), tag, font=v.B_MED(24), fill=v.GOLD)
d.text((W - M - d.textlength("2/3", font=v.B_MED(22)), 56), "2/3", font=v.B_MED(22), fill=v.PAPER)
img.save(os.path.join(OUT, "021_teaser_2.png"), optimize=True)
print("ok")
