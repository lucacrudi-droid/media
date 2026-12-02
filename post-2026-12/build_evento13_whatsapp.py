"""Evento 13/12 «Il prezzo di una scelta» · versioni per WhatsApp (2/12/2026).
Storia 1: locandina ufficiale VALE 1080×1920 · Storia 2: dettagli in stile v2 1080×1920 · Gruppo: immagine 1080×1350.
Uso: python3 build_evento13_whatsapp.py <cartella output>
"""
import os, sys
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, "..", "strumenti"))
import stile_v2 as v
from PIL import Image, ImageDraw

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
loc = Image.open(os.path.join(QUI, "foto", "19_locandina_vale.jpg")).convert("RGB")

# Storia 1: locandina a tutto schermo
loc.resize((1080, 1920), Image.LANCZOS).save(os.path.join(OUT, "wa_storia_1_locandina.jpg"), quality=92)

def scheda(H, foto_h, nome, breve=False, spazio=0):
    W, M = 1080, v.M
    img = Image.new("RGB", (W, H), v.PAPER); d = ImageDraw.Draw(img)
    # dettaglio fotografico: la volta di Palazzo Nervi dalla locandina
    w, h = loc.size
    vol = loc.crop((0, int(h * 0.195), w, int(h * 0.305)))
    ph = v.grade(vol, (W, foto_h)); ph = v.vignette(ph, 0.35)
    ombra = Image.new("L", (W, foto_h), 0); od = ImageDraw.Draw(ombra)
    for yy in range(min(130, foto_h)): od.line((0, yy, W, yy), fill=int(190 * (1 - yy / 130)))
    ph = Image.composite(Image.new("RGB", (W, foto_h), v.INK), ph, ombra)
    img.paste(ph, (0, 0))
    d.rectangle((0, foto_h, W, foto_h + 6), fill=v.RED)
    v.tracked(d, M, 56, "EVENTO · TORINO", v.B_MED(22), v.PAPER, 5)
    cr = "Volta di Palazzo Nervi · dalla locandina ufficiale VALE"
    cf = v.B_LIGHT(16); cw = d.textlength(cr, font=cf)
    d.rectangle((W - M - cw - 10, foto_h - 39, W - M + 10, foto_h - 12), fill=v.INK)
    d.text((W - M - cw, foto_h - 34), cr, font=cf, fill=(235, 232, 225))
    y = foto_h + 50 + spazio
    v.tracked(d, M, y, "DOMENICA 13 DICEMBRE · ORE 17:30", v.B_MED(26), v.GOLD, 4); y += 60
    for riga in ["IL DETECTIVE", "SEI TU."]:
        d.text((M, y), riga, font=v.H_BOLD(108), fill=v.INK); y += 106
    y += 14
    fr = v.font("EBGaramond-Italic.ttf", 46)
    for riga in ["Un ragazzo scomparso.", "Un fascicolo da riaprire."]:
        d.text((M, y), riga, font=fr, fill=v.RED); y += 56
    y += 30
    d.rectangle((M, y, M + 80, y + 4), fill=v.GOLD); y += 36
    corpo = v.font("EBGaramond.ttf", 40)
    testo = ["«Il prezzo di una scelta»", "gioco d’indagine dal vivo tratto da La linea bianca.",
             "Tre tavoli investigativi: gli indizi sono", "gli stessi, le scelte no.", "",
             "Acquario Studios · via Ormea 2e, Torino", "A seguire aperitivo e firmacopie.", "",
             "Nel programma «Il quartiere in festa»", "per l’apertura della nuova Biblioteca Centrale."]
    if breve:
        testo = ["«Il prezzo di una scelta», gioco d’indagine dal vivo", "tratto da La linea bianca. Tre tavoli investigativi.", "",
                 "Acquario Studios · via Ormea 2e, Torino", "Aperitivo e firmacopie · per l’apertura", "della nuova Biblioteca Centrale."]
    for riga in testo:
        if riga: d.text((M, y), riga, font=corpo, fill=v.INK)
        y += 52
    # invito alla prenotazione
    y += 20
    box_h = 120
    d.rectangle((M, y, W - M, y + box_h), fill=v.INK)
    v.tracked(d, M + 32, y + 22, "PRENOTA IL TUO POSTO", v.H_SEMI(30), v.GOLD, 5)
    d.text((M + 32, y + 62), "lucacrudi.com  ·  WhatsApp 339 586 5887", font=v.B_MED(32), fill=v.PAPER)
    v.tracked(d, M, H - 92, "LUCA CRUDI", v.H_SEMI(26), v.INK, 7)
    tag = "@valepoloculturale"
    d.text((W - M - d.textlength(tag, font=v.B_MED(24)), H - 94), tag, font=v.B_MED(24), fill=v.GOLD)
    img.save(os.path.join(OUT, nome), quality=92)

scheda(1920, 380, "wa_storia_2_dettagli.jpg", spazio=150)
scheda(1350, 210, "wa_gruppo_evento.jpg", breve=True)
print("ok")
