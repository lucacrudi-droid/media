#!/usr/bin/env python3
"""OLTRE LA LINEA · 001 (pilota) — La lettera di Amundsen.
Tre grafiche 1080x1350 in stile v2 per un Trial Reel.

Uso: python3 build_oltrelalinea_pilota.py CARTELLA_USCITA
Foto in post-2026-12/foto/: 14_mummia_guaman_poma.jpg, 14_polheim_bjaaland.jpg
"""
import os, sys
from PIL import Image, ImageDraw, ImageOps, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "strumenti"))
from stile_v2 import (W, H, M, PAPER, GOLD, RED, INK, font, H_BOLD, B_MED, B_LIGHT,
                      tracked, tw, wrap, header, footer, photo_text_slide)

OUT = sys.argv[1] if len(sys.argv) > 1 else HERE
FOTO = os.path.join(HERE, "foto")
RUB, NUM = "OLTRE LA LINEA", "001"
CRED_MUMMIA = "Felipe Guaman Poma de Ayala, c. 1615 · pubblico dominio"
CRED_POLHEIM = "Foto Olav Bjaaland, dicembre 1911 · pubblico dominio"


def drawing_on_paper(path, box_h, crop=None):
    """Disegno a inchiostro fuso sulla carta (moltiplica), senza viraggio fotografico."""
    im = Image.open(path).convert("L")
    if crop:
        im = im.crop(crop)
    im = ImageOps.autocontrast(im, cutoff=1)
    ratio = box_h / im.height
    im = im.resize((int(im.width * ratio), box_h), Image.LANCZOS)
    ink = Image.new("RGB", im.size, INK)
    paper = Image.new("RGB", im.size, PAPER)
    # bianco -> carta, nero -> inchiostro
    return Image.composite(paper, ink, im)


def slide_narratore(mummia):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    header(d, RUB, NUM)
    d.rectangle([M, 120, W - M, 121], fill=GOLD)
    dr = drawing_on_paper(mummia, 610)
    img.paste(dr, ((W - dr.width) // 2, 150))
    cf = B_LIGHT(16)
    d.text(((W - d.textlength(CRED_MUMMIA, font=cf)) // 2, 768), CRED_MUMMIA, font=cf, fill=GOLD)
    y = 812
    d.text((M, y), "Ricorda.", font=font("EBGaramond-Italic.ttf", 64), fill=RED)
    y += 92
    tf = H_BOLD(70)
    for line in wrap(d, "AL POLO SUD AMUNDSEN LASCIÒ UNA LETTERA PER IL SUO RE.", tf, W - 2 * M):
        d.text((M, y), line, font=tf, fill=INK)
        y += 72
    y += 18
    d.text((M, y), "E chiese al suo rivale di portarla a casa.", font=font("EBGaramond.ttf", 44), fill=INK)
    footer(d, "1/3")
    return img


def slide_chiusura(mummia):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    header(d, RUB, NUM)
    d.rectangle([M, 120, W - M, 121], fill=GOLD)
    y = 200
    d.text((M, y), "12 NOVEMBRE 1912", font=H_BOLD(64), fill=INK)
    y += 76
    tracked(d, M, y, "LA SQUADRA DI RICERCA", B_MED(22), GOLD, 5)
    y += 50
    d.rectangle([M, y, M + 120, y + 6], fill=RED)
    y += 44
    bf = font("EBGaramond.ttf", 42)
    body = ("La tenda di Scott emerge dalla neve sulla Barriera di Ross. Dentro ci sono i corpi "
            "di Scott, Wilson e Bowers, morti al ritorno dal Polo. E tra le loro carte c'è "
            "ancora la lettera di Amundsen.")
    for line in wrap(d, body, bf, W - 2 * M):
        d.text((M, y), line, font=bf, fill=INK)
        y += 58
    y += 30
    tracked(d, M, y, "GEORGE CHIEDE", B_MED(22), GOLD, 5)
    y += 44
    qf = font("EBGaramond-Italic.ttf", 46)
    for line in wrap(d, "«Se Amundsen non fosse tornato, chi avrebbe raccontato che aveva vinto?»", qf, W - 2 * M - 40):
        d.text((M, y), line, font=qf, fill=INK)
        y += 62
    # la mummia, piccola, che se ne va
    dr = drawing_on_paper(mummia, 300)
    img.paste(dr, (W - M - dr.width, H - 130 - dr.height))
    d.text((M, H - 330), "Ci rivediamo", font=font("EBGaramond-Italic.ttf", 52), fill=RED)
    d.text((M, H - 266), "oltre la linea.", font=font("EBGaramond-Italic.ttf", 52), fill=RED)
    footer(d, "3/3")
    return img


def main():
    mummia = os.path.join(FOTO, "14_mummia_guaman_poma.jpg")
    polheim = Image.open(os.path.join(FOTO, "14_polheim_bjaaland.jpg"))
    s1 = slide_narratore(mummia)
    s2 = photo_text_slide(
        polheim, (0, 0, polheim.width, polheim.height), RUB, NUM,
        "Polheim, dicembre 1911", "La tenda lasciata al Polo Sud",
        "Il 14 dicembre Amundsen arriva per primo al Polo. Prima di ripartire lascia nella tenda "
        "una lettera per re Haakon VII e un biglietto per Scott: se i norvegesi non torneranno, "
        "sarà lui a consegnarla. Il 18 gennaio 1912 Scott scrive nel diario: «Un biglietto di "
        "Amundsen, che conservo, mi chiede di inoltrare una lettera a re Haakon!»",
        page="2/3", credit=CRED_POLHEIM)
    for i, s in enumerate([s1, s2, slide_chiusura(mummia)], 1):
        p = os.path.join(OUT, f"pilota_oltrelalinea_{i}.png")
        s.save(p)
        print(p)


if __name__ == "__main__":
    main()
