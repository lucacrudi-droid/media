"""Evento 13/12 · «superpost» WhatsApp (album di 4 immagini 1080×1350), 2/12/2026.
1 locandina ufficiale VALE · 2 dal quartiere alla città · 3 la domenica nel programma ufficiale · 4 chi lo rende possibile
Fonte programma e crediti: valetorino.it/evento/il-quartiere-in-festa-2/ (consultata il 2/12/2026); TorinoOggi 27/11/2026.
Uso: python3 build_evento13_superpost_wa.py <cartella output>   (richiede whatsapp/evento13_programma_ufficiale.jpg già generata)
"""
import os, sys
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, "..", "strumenti"))
import stile_v2 as v
from PIL import Image, ImageDraw

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H, M = 1080, 1350, v.M
loc = Image.open(os.path.join(QUI, "foto", "19_locandina_vale.jpg")).convert("RGB")

def base(n, tot=4):
    img = Image.new("RGB", (W, H), v.PAPER); d = ImageDraw.Draw(img)
    v.tracked(d, M, 60, "IL PREZZO DI UNA SCELTA · 13 DICEMBRE", v.B_MED(22), v.GOLD, 5)
    d.text((W - M - d.textlength(f"{n}/{tot}", font=v.B_MED(22)), 60), f"{n}/{tot}", font=v.B_MED(22), fill=v.RED)
    d.rectangle((M, 100, W - M, 101), fill=v.GOLD)
    v.tracked(d, M, H - 92, "LUCA CRUDI", v.H_SEMI(26), v.INK, 7)
    tag = "@valepoloculturale"
    d.text((W - M - d.textlength(tag, font=v.B_MED(24)), H - 94), tag, font=v.B_MED(24), fill=v.GOLD)
    return img, d

# 1 · locandina ufficiale
img, d = base(1)
lh = H - 140 - 150; lw = int(lh * loc.width / loc.height)
img.paste(loc.resize((lw, lh), Image.LANCZOS), ((W - lw) // 2, 130))
cr = "Locandina ufficiale · VALE Polo Culturale Valentino"
d.text(((W - d.textlength(cr, font=v.B_LIGHT(18))) // 2, 130 + lh + 12), cr, font=v.B_LIGHT(18), fill=(120, 116, 108))
img.save(os.path.join(OUT, "wa_super_1_locandina.jpg"), quality=92)

# 2 · dal quartiere alla città (già pronta)
Image.open(os.path.join(QUI, "whatsapp", "evento13_programma_ufficiale.jpg")).save(os.path.join(OUT, "wa_super_2_programma.jpg"), quality=92)

# 3 · la domenica nel programma ufficiale
img, d = base(3)
y = 140
d.text((M, y), "DOMENICA 13 DICEMBRE", font=v.H_BOLD(76), fill=v.INK); y += 84
d.text((M, y), "Il quartiere in festa · programma ufficiale", font=v.font("EBGaramond-Italic.ttf", 38), fill=v.RED); y += 70
voci = [("11:00", "Parco del Valentino", "Il Trenino del Valentino"),
        ("11:00", "Ingresso Biblioteca", "Book Rave Reading con Gian Luca Favetto"),
        ("11:00", "Cinema Teatro Baretti", "Schegge – Ciau Cine"),
        ("12:00", "Imbarchino", "Sessione d’Urto"),
        ("15:30", "Antro", "Bestiario immaginario"),
        ("17:00", "Imbarchino", "RBL Funktion · Radio Banda Larga"),
        ("17:30", "Acquario Studios", "IL PREZZO DI UNA SCELTA · Luca Crudi"),
        ("18:00", "Cinema Teatro Baretti", "Contrappunto")]
for ora, dove, cosa in voci:
    nostro = ora == "17:30"
    if nostro:
        d.rectangle((M - 16, y - 12, W - M + 16, y + 92), fill=v.INK)
    c_ora = v.GOLD if nostro else v.RED
    c_txt = v.PAPER if nostro else v.INK
    d.text((M, y), ora, font=v.H_BOLD(40), fill=c_ora)
    d.text((M + 140, y + 2), cosa, font=(v.H_SEMI(34) if nostro else v.font("EBGaramond.ttf", 34)), fill=c_txt)
    v.tracked(d, M + 140, y + 48, dove.upper(), v.B_MED(19), v.GOLD if not nostro else (200, 190, 170), 3)
    y += 112 if nostro else 100
d.text((M, H - 140), "Fonte: valetorino.it · il programma può subire aggiornamenti", font=v.B_LIGHT(18), fill=(120, 116, 108))
img.save(os.path.join(OUT, "wa_super_3_domenica.jpg"), quality=92)

# 4 · chi lo rende possibile
img, d = base(4)
y = 140
d.text((M, y), "GRAZIE.", font=v.H_BOLD(100), fill=v.INK); y += 110
d.text((M, y), "A chi ha portato l’indagine dentro la festa della città.", font=v.font("EBGaramond-Italic.ttf", 38), fill=v.RED); y += 76
gruppi = [("VALE · UN PROGETTO DELLA", ["Città di Torino"]),
          ("PROGRAMMA A CURA DI", ["Fondazione per la Cultura Torino", "Biblioteche Civiche Torinesi"]),
          ("PARTNER DEL PROGRAMMA", ["Reale Mutua, partner culturale di VALE", "Vergnano · Duparc Bistrot Hotel Spa"]),
          ("AL TAGLIO DEL NASTRO, 11 DICEMBRE", ["Fondazione CRT · Fondazione Compagnia di San Paolo", "Politecnico di Torino · Università di Torino"]),
          ("IL QUARTIERE", ["Le librerie, i teatri, i locali e le associazioni di San Salvario"])]
for tit, righe in gruppi:
    v.tracked(d, M, y, tit, v.B_MED(22), v.GOLD, 4); y += 38
    for r in righe:
        d.text((M, y), r, font=v.font("EBGaramond.ttf", 38), fill=v.INK); y += 50
    y += 40
y += 6
d.rectangle((M, y, W - M, y + 96), fill=v.INK)
v.tracked(d, M + 32, y + 18, "PROGRAMMA COMPLETO", v.H_SEMI(26), v.GOLD, 4)
d.text((M + 32, y + 50), "valetorino.it  ·  prenotazioni: lucacrudi.com", font=v.B_MED(30), fill=v.PAPER)
img.save(os.path.join(OUT, "wa_super_4_grazie.jpg"), quality=92)
print("ok")
