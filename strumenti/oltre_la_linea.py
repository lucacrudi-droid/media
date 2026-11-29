#!/usr/bin/env python3
"""Rubrica «OLTRE LA LINEA» — tre grafiche 1080x1350 (stile v2) per puntata, da montare in Trial Reel.

Ogni puntata esce nel giorno esatto dell'anniversario e porta il richiamo temporale in copertina
(«5 DICEMBRE 1914 · 112 ANNI FA»).

Uso: python3 strumenti/oltre_la_linea.py ID [ID ...]   (ID = numero puntata, es. 001)
     python3 strumenti/oltre_la_linea.py tutte
Le foto stanno in post-AAAA-MM/foto/ (vedi FOTO di ogni puntata); la mummia di Guaman Poma
in post-2026-12/foto/oll_mummia_guaman_poma.jpg. Se una foto manca, viene disegnato un
segnaposto grigio etichettato (bozza).
"""
import os, sys
from PIL import Image, ImageDraw, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "strumenti"))
from stile_v2 import (W, H, M, PAPER, GOLD, RED, INK, font, H_BOLD, B_MED, B_LIGHT,
                      tracked, wrap, header, footer, photo_text_slide)

RUB = "OLTRE LA LINEA"
MUMMIA = os.path.join(ROOT, "post-2026-12", "foto", "oll_mummia_guaman_poma.jpg")
CRED_MUMMIA = "Felipe Guaman Poma de Ayala, c. 1615 · pubblico dominio"

EPISODI = {
    "001": dict(
        post="014", cartella="post-2026-12", slug="endurance", data="sab 5/12/2026 18:30",
        richiamo="5 dicembre 1914 · 112 anni fa",
        titolo="L'Endurance lasciò l'ultimo porto del mondo.",
        sotto="Per diciassette mesi nessuno seppe più nulla di quei 28 uomini.",
        foto="14_endurance_hurley.jpg", ritaglio=(0, 40, 1500, 887), credito="Foto Frank Hurley, 1915 · pubblico dominio",
        s2_titolo="Grytviken, Georgia del Sud", s2_sotto="L'ultimo legame con la civiltà",
        s2_testo=("Il 5 dicembre 1914 la nave di Shackleton salpa verso l'Antartide. «Il cigolio "
                  "dell'argano spezzò per noi l'ultimo legame con la civiltà», scriverà lui. "
                  "Il ghiaccio del mare di Weddell la imprigiona e nel novembre 1915 la schiaccia. "
                  "Gli uomini restano per mesi accampati sulla banchisa."),
        s3_titolo="Stromness, 20 maggio 1916", s3_sotto="Il ritorno",
        s3_testo=("Shackleton e due compagni attraversano a piedi la Georgia del Sud e bussano alla "
                  "stazione baleniera. La prima domanda è per il direttore: «Ditemi, quando è finita "
                  "la guerra?» «La guerra non è finita. Muoiono milioni di persone. L'Europa è "
                  "impazzita. Il mondo è impazzito.»"),
        george="Era più al sicuro chi stava nel ghiaccio o chi era rimasto a casa?",
    ),
    "002": dict(
        post="015", cartella="post-2026-12", slug="amundsen", data="lun 14/12/2026 18:30",
        richiamo="14 dicembre 1911 · 115 anni fa",
        titolo="Al Polo Sud Amundsen lasciò una lettera per il suo re.",
        sotto="E chiese al suo rivale di portarla a casa.",
        foto="15_polheim_bjaaland.jpg", ritaglio=(0, 80, 1372, 855), credito="Foto Olav Bjaaland, dicembre 1911 · pubblico dominio",
        s2_titolo="Polheim, dicembre 1911", s2_sotto="La tenda lasciata al Polo Sud",
        s2_testo=("Il 14 dicembre Amundsen arriva per primo al Polo. Prima di ripartire lascia nella "
                  "tenda una lettera per re Haakon VII e un biglietto per Scott: se i norvegesi non "
                  "torneranno, sarà lui a consegnarla. Il 18 gennaio 1912 Scott scrive nel diario: "
                  "«Un biglietto di Amundsen, che conservo, mi chiede di inoltrare una lettera a re Haakon!»"),
        s3_titolo="12 novembre 1912", s3_sotto="La squadra di ricerca",
        s3_testo=("La tenda di Scott emerge dalla neve sulla Barriera di Ross. Dentro ci sono i corpi "
                  "di Scott, Wilson e Bowers, morti al ritorno dal Polo. E tra le loro carte c'è "
                  "ancora la lettera di Amundsen."),
        george="Se Amundsen non fosse tornato, chi avrebbe raccontato che aveva vinto?",
    ),
    "003": dict(
        post="016", cartella="post-2026-12", slug="kv62", data="dom 27/12/2026 18:30",
        richiamo="27 dicembre 1922 · 104 anni fa",
        titolo="Il primo oggetto uscì dalla tomba di Tutankhamon.",
        sotto="Dopo più di 3.200 anni al buio.",
        foto="16_anticamera_burton.jpg", ritaglio=(0, 60, 1008, 629), credito="Foto Harry Burton, 1922 · pubblico dominio",
        s2_titolo="Valle dei Re, l'anticamera", s2_sotto="Il diario di Howard Carter",
        s2_testo=("Il 27 dicembre 1922 Carter annota: «Primo oggetto (scatola 21) rimosso dalla tomba». "
                  "È una cassetta di legno dipinta: il giovane re, sul carro, travolge i nemici. "
                  "Viene portata nella vicina tomba di Seti II, trasformata in laboratorio."),
        s3_titolo="Da quel giorno", s3_sotto="Lo svuotamento",
        s3_testo=("Uno dopo l'altro, migliaia di oggetti lasciano la tomba: letti, carri, statue, "
                  "sandali, cibo per l'eternità. Il lavoro andrà avanti per anni. Quella porta era "
                  "stata sigillata perché nessuno la riaprisse."),
        george="Una tomba svuotata è ancora una tomba?",
    ),
    "004": dict(
        post="017", cartella="post-2027-01", slug="huascaran", data="dom 10/1/2027 18:30",
        richiamo="10 gennaio 1962 · 65 anni fa",
        titolo="Il Huascarán cancellò nove villaggi delle Ande.",
        sotto="E qualcuno disse dove avrebbe colpito la volta dopo.",
        foto="17_yungay_1980.jpg", ritaglio=(0, 0, 1452, 820), credito="Foto DB, Yungay 1980 · pubblico dominio",
        s2_titolo="Ranrahirca, Ande del Perù", s2_sotto="Il primo avvertimento",
        s2_testo=("Il 10 gennaio 1962 un pezzo del ghiacciaio sospeso del Huascarán precipita a valle: "
                  "più di 4.000 morti, circa 2.900 nella sola Ranrahirca. Mesi dopo due alpinisti "
                  "americani, David Bernays e Charles Sawyer, avvertono: la montagna minaccia anche "
                  "Yungay."),
        s3_titolo="31 maggio 1970", s3_sotto="Il secondo",
        s3_testo=("Il 27 settembre 1962 il quotidiano Expreso pubblica l'allarme. Le autorità lo "
                  "smentiscono; i due, minacciati d'arresto, lasciano il Perù. Otto anni dopo un "
                  "terremoto stacca la stessa parete e Yungay scompare in pochi minuti. La foto del "
                  "1980 mostra ciò che ne resta; sullo sfondo, la montagna."),
        george="Quante volte deve cadere una montagna perché qualcuno la ascolti?",
    ),
    "005": dict(
        post="018", cartella="post-2027-01", slug="scott", data="dom 17/1/2027 18:30",
        richiamo="17 gennaio 1912 · 115 anni fa",
        titolo="Scott arrivò al Polo Sud. Qualcuno era già passato.",
        sotto="Una bandiera nera lo aspettava.",
        foto="18_scott_polo_bowers.jpg", ritaglio=(0, 215, 2526, 1642), credito="Foto Henry Bowers, 18 gennaio 1912 · pubblico dominio",
        s2_titolo="Polo Sud, 17 gennaio 1912", s2_sotto="Il diario di Scott",
        s2_testo=("Il giorno prima, sul plateau, una macchia nera: «una bandiera nera legata a un "
                  "pattino di slitta… le tracce di cani, molti cani. I norvegesi ci hanno preceduti». "
                  "Il 17 arrivano al Polo. Scott scrive: «Gran Dio! Questo è un posto orribile»."),
        s3_titolo="La fotografia", s3_sotto="Cinque uomini",
        s3_testo=("Bowers scatta questa foto tirando un filo legato all'otturatore. Nella tenda di "
                  "Amundsen hanno trovato la lettera per re Haakon e la portano con sé. Nessuno dei "
                  "cinque uomini della fotografia tornerà alla base."),
        george="Che cosa porta a casa chi arriva secondo?",
    ),
}


def segnaposto(testo, size, rgb=(120, 120, 120)):
    im = Image.new("RGB", size, rgb)
    d = ImageDraw.Draw(im)
    f = B_MED(max(28, size[0] // 22))
    d.multiline_text((size[0] // 2, size[1] // 2), testo, font=f, fill=(240, 240, 240),
                     anchor="mm", align="center")
    return im


def drawing_on_paper(box_h):
    if os.path.exists(MUMMIA):
        im = Image.open(MUMMIA).convert("L")
        im = ImageOps.autocontrast(im, cutoff=1)
    else:
        im = segnaposto("MUMMIA DI\nGUAMAN POMA\n(in attesa)", (1500, 1952), (235, 235, 235)).convert("L")
        ImageDraw.Draw(im).rectangle([150, 150, 1350, 1800], outline=20, width=12)
    r = box_h / im.height
    im = im.resize((int(im.width * r), box_h), Image.LANCZOS)
    return Image.composite(Image.new("RGB", im.size, PAPER), Image.new("RGB", im.size, INK), im)


def slide_1(e, num):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    header(d, RUB, num)
    d.rectangle([M, 120, W - M, 121], fill=GOLD)
    dr = drawing_on_paper(560)
    img.paste(dr, ((W - dr.width) // 2, 146))
    cf = B_LIGHT(16)
    d.text(((W - d.textlength(CRED_MUMMIA, font=cf)) // 2, 712), CRED_MUMMIA, font=cf, fill=GOLD)
    y = 760
    tracked(d, M, y, e["richiamo"].upper(), B_MED(24), RED, 4)
    y += 46
    d.text((M, y), "Ricorda.", font=font("EBGaramond-Italic.ttf", 58), fill=RED)
    y += 82
    for size in (66, 60, 56):
        tf = H_BOLD(size)
        lines = wrap(d, e["titolo"].upper(), tf, W - 2 * M)
        if len(lines) <= 3:
            break
    for line in lines:
        d.text((M, y), line, font=tf, fill=INK)
        y += size + 2
    y += 14
    sf = font("EBGaramond.ttf", 40)
    for line in wrap(d, e["sotto"], sf, W - 2 * M):
        d.text((M, y), line, font=sf, fill=INK)
        y += 52
    assert y < H - 110, f"slide 1 troppo piena ({y})"
    footer(d, "1/3")
    return img


def slide_3(e, num):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    header(d, RUB, num)
    d.rectangle([M, 120, W - M, 121], fill=GOLD)
    for bsize, qsize in ((42, 46), (39, 43), (36, 40)):
        y = 190
        y += 76 + 50 + 44  # titolo, sottotitolo, filetto
        bf = font("EBGaramond.ttf", bsize)
        body = wrap(d, e["s3_testo"], bf, W - 2 * M)
        y += len(body) * int(bsize * 1.38) + 30 + 44
        qf = font("EBGaramond-Italic.ttf", qsize)
        q = wrap(d, "«" + e["george"] + "»", qf, W - 2 * M - 40)
        y += len(q) * int(qsize * 1.35)
        if y < H - 350:
            break
    y = 190
    d.text((M, y), e["s3_titolo"].upper(), font=H_BOLD(64), fill=INK)
    y += 76
    tracked(d, M, y, e["s3_sotto"].upper(), B_MED(22), GOLD, 5)
    y += 50
    d.rectangle([M, y, M + 120, y + 6], fill=RED)
    y += 44
    for line in body:
        d.text((M, y), line, font=bf, fill=INK)
        y += int(bsize * 1.38)
    y += 30
    tracked(d, M, y, "GEORGE CHIEDE", B_MED(22), GOLD, 5)
    y += 44
    for line in q:
        d.text((M, y), line, font=qf, fill=INK)
        y += int(qsize * 1.35)
    assert y < H - 340, f"slide 3 troppo piena ({y})"
    dr = drawing_on_paper(300)
    img.paste(dr, (W - M - dr.width, H - 130 - dr.height))
    d.text((M, H - 330), "Ci rivediamo", font=font("EBGaramond-Italic.ttf", 52), fill=RED)
    d.text((M, H - 266), "oltre la linea.", font=font("EBGaramond-Italic.ttf", 52), fill=RED)
    footer(d, "3/3")
    return img


def build(num):
    e = EPISODI[num]
    base = os.path.join(ROOT, e["cartella"])
    fp = os.path.join(base, "foto", e["foto"])
    if os.path.exists(fp):
        foto = Image.open(fp).convert("RGB")
    else:
        foto = segnaposto("FOTO IN ATTESA\n" + e["foto"], (1400, 1000))
    crop = e.get("ritaglio") if os.path.exists(fp) else None
    s2 = photo_text_slide(foto, crop or (0, 0, foto.width, foto.height), RUB, num,
                          e["s2_titolo"], e["s2_sotto"], e["s2_testo"], page="2/3", credit=e["credito"])
    out = []
    for i, s in enumerate([slide_1(e, num), s2, slide_3(e, num)], 1):
        p = os.path.join(base, f"{e['post']}_oll_{e['slug']}_{i}.png")
        s.save(p)
        out.append(p)
    return out


if __name__ == "__main__":
    ids = sys.argv[1:] or ["tutte"]
    if ids == ["tutte"]:
        ids = list(EPISODI)
    for n in ids:
        for p in build(n):
            print(p)
