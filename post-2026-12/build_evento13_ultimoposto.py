"""Evento 13/12 · post «Ultimo posto» (2/12/2026), 1080×1350, per WhatsApp e Instagram.
Uso: python3 build_evento13_ultimoposto.py <cartella output>
"""
import os, sys
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, "..", "strumenti"))
import stile_v2 as v
from PIL import Image, ImageDraw

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
loc = Image.open(os.path.join(QUI, "foto", "19_locandina_vale.jpg")).convert("RGB")
W, H, M = 1080, 1350, v.M
img = Image.new("RGB", (W, H), v.PAPER); d = ImageDraw.Draw(img)

foto_h = 210
w, h = loc.size
ph = v.vignette(v.grade(loc.crop((0, int(h * 0.195), w, int(h * 0.305))), (W, foto_h)), 0.35)
ombra = Image.new("L", (W, foto_h), 0); od = ImageDraw.Draw(ombra)
for yy in range(130): od.line((0, yy, W, yy), fill=int(190 * (1 - yy / 130)))
ph = Image.composite(Image.new("RGB", (W, foto_h), v.INK), ph, ombra)
img.paste(ph, (0, 0))
d.rectangle((0, foto_h, W, foto_h + 6), fill=v.RED)
v.tracked(d, M, 56, "EVENTO · TORINO", v.B_MED(22), v.PAPER, 5)
cr = "Volta di Palazzo Nervi · dalla locandina ufficiale VALE"
cf = v.B_LIGHT(16); cw = d.textlength(cr, font=cf)
d.rectangle((W - M - cw - 10, foto_h - 39, W - M + 10, foto_h - 12), fill=v.INK)
d.text((W - M - cw, foto_h - 34), cr, font=cf, fill=(235, 232, 225))

y = foto_h + 48
v.tracked(d, M, y, "«IL PREZZO DI UNA SCELTA» · 13 DICEMBRE", v.B_MED(26), v.GOLD, 4); y += 58
# numero grande + titolo
d.text((M, y - 18), "1", font=v.H_BOLD(260), fill=v.RED)
x2 = M + d.textlength("1", font=v.H_BOLD(260)) + 36
d.text((x2, y + 34), "POSTO", font=v.H_BOLD(100), fill=v.INK)
d.text((x2, y + 132), "ANCORA LIBERO.", font=v.H_BOLD(100), fill=v.INK)
y += 258
fr = v.font("EBGaramond-Italic.ttf", 44)
d.text((M, y), "Poi l’indagine si potrà solo osservare.", font=fr, fill=v.RED); y += 76
d.rectangle((M, y, M + 80, y + 4), fill=v.GOLD); y += 34
corpo = v.font("EBGaramond.ttf", 38)
for riga in ["Ai tavoli investigativi resta un solo posto.",
             "Chi arriva dopo potrà seguire l’indagine come",
             "osservatore esterno, per tutta la durata.", "",
             "Domenica 13 dicembre, ore 17:30",
             "Acquario Studios · via Ormea 2e, Torino"]:
    if riga: d.text((M, y), riga, font=corpo, fill=v.INK)
    y += 45
y += 16
d.rectangle((M, y, W - M, y + 116), fill=v.INK)
v.tracked(d, M + 32, y + 20, "ULTIMO POSTO O POSTO DA OSSERVATORE", v.H_SEMI(28), v.GOLD, 4)
d.text((M + 32, y + 60), "lucacrudi.com  ·  WhatsApp 339 586 5887", font=v.B_MED(32), fill=v.PAPER)
yg = y + 116 + 26
gf = v.font("EBGaramond-Italic.ttf", 30)
for riga in ["Grazie a VALE Polo Culturale Valentino, alla Fondazione per la Cultura Torino e alle istituzioni",
             "che hanno voluto l’evento nella festa di San Salvario e nell’inaugurazione della nuova",
             "Biblioteca Centrale, dandogli una risonanza oltre la città metropolitana di Torino."]:
    while d.textlength(riga, font=gf) > W - 2 * M: gf = v.font("EBGaramond-Italic.ttf", gf.size - 1)
for riga in ["Grazie a VALE Polo Culturale Valentino, alla Fondazione per la Cultura Torino e alle istituzioni",
             "che hanno voluto l’evento nella festa di San Salvario e nell’inaugurazione della nuova",
             "Biblioteca Centrale, dandogli una risonanza oltre la città metropolitana di Torino."]:
    d.text((M, yg), riga, font=gf, fill=(90, 86, 80)); yg += gf.size + 10
v.tracked(d, M, H - 92, "LUCA CRUDI", v.H_SEMI(26), v.INK, 7)
tag = "@valepoloculturale"
d.text((W - M - d.textlength(tag, font=v.B_MED(24)), H - 94), tag, font=v.B_MED(24), fill=v.GOLD)
img.save(os.path.join(OUT, "evento13_ultimo_posto.jpg"), quality=92)
print("ok")
