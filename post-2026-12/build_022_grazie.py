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

RED_CHIARO = (242, 98, 106)     # rosso più luminoso per testi su foto (14/12: più visibilità)
GOLD_CHIARO = (224, 192, 130)   # oro più luminoso per testi su foto

def con_ombra(img, disegna, raggio=7, forza=0.85):
    """Disegna i testi su un livello trasparente e mette sotto un'ombra sfumata scura: testi leggibili su foto."""
    W, H = img.size
    liv = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    disegna(ImageDraw.Draw(liv))
    alfa = liv.split()[3].filter(ImageFilter.GaussianBlur(raggio)).point(lambda x: min(255, int(x * forza * 1.6)))
    img.paste(Image.new("RGB", (W, H), (8, 10, 12)), (0, 0), alfa)
    img.paste(liv, (0, 0), liv)
    return img

def full_bleed(photo, kicker, title, red, page, credit, title_size=96):
    W, H, M = v.W, v.H, v.M
    img = grade_vivo(photo, (W, H))
    shade = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(shade)
    for y in range(H):
        a = int(225 * (1 - y / 230) ** 0.8) if y < 230 else 0
        if y > H - 820: a = max(a, int(252 * min(1, (y - (H - 820)) / 360) ** 0.75))
        sd.line([(0, y), (W, y)], fill=a)
    img.paste(Image.new("RGB", (W, H), v.INK), (0, 0), shade)
    tf = v.H_BOLD(title_size)
    d0 = ImageDraw.Draw(img)
    lines = v.wrap(d0, title.upper(), tf, W - 2 * M)
    y0 = H - 175 - 70 - len(lines) * title_size
    cf = v.B_REG(18); cw = d0.textlength(credit, font=cf)
    d0.rectangle((W - M - cw - 12, y0 - 154, W - M + 12, y0 - 122), fill=v.INK)
    d0.text((W - M - cw, y0 - 150), credit, font=cf, fill=(240, 238, 232))
    def testi(d):
        v.tracked(d, M, 50, RUB.upper(), v.B_MED(25), v.PAPER, 5)
        v.tracked(d, W - M - v.tw(d, NUM, v.B_MED(25), 5), 50, NUM, v.B_MED(25), v.PAPER, 5)
        y = y0
        d.rectangle([M, y - 74, M + 140, y - 64], fill=RED_CHIARO)
        if kicker:
            v.tracked(d, M, y - 46, kicker.upper(), v.B_MED(27), GOLD_CHIARO, 4)
        for line in lines:
            d.text((M, y), line, font=tf, fill=(255, 253, 248)); y += title_size
        d.text((M, y + 10), red, font=v.font("EBGaramond-Italic.ttf", 54), fill=RED_CHIARO)
        v.tracked(d, M, H - 94, "LUCA CRUDI", v.H_SEMI(28), (255, 253, 248), 7)
        d.text((W - M - d.textlength(page, font=v.B_MED(24)), H - 92), page, font=v.B_MED(24), fill=GOLD_CHIARO)
    return con_ombra(img, testi)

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
img = full_bleed(cover_src, "Torino · 13 dicembre 2026 · Acquario Studios",
                 "Il caso è stato riaperto.", "Grazie a tutti voi.", "1/3", CRED, 104)
img.save(os.path.join(OUT, "022_grazie_1.png"), optimize=True)

def grid_slide(page):
    """Slide dei tre tavoli (richiesta di Luca 14/12): per ogni tavolo la foto del segnaposto e il suo merito,
    poi i complimenti a tutti i tavoli che hanno dimostrato la tesi con le prove corrette."""
    W, H, M = v.W, v.H, v.M
    img = Image.new("RGB", (W, H), v.PAPER)
    d = ImageDraw.Draw(img)
    v.header(d, RUB, NUM)
    d.rectangle([M, 112, W - M, 113], fill=v.GOLD)
    d.text((M, 138), "COMPLIMENTI AI TAVOLI", font=v.H_BOLD(66), fill=v.INK)
    v.tracked(d, M, 216, "OGNI TAVOLO HA RICEVUTO INDIZI DIVERSI", v.B_MED(21), v.GOLD, 4)
    tavoli = [
        ("22_tavolo_conoscenza.jpg", (300, 820, 1300, 1470), "Conoscenza",
         "Ha ragionato come chi studia: ha messo in fila i fatti e, anche contro le avversità, ha difeso la sua tesi documento per documento."),
        ("22_tavolo_potere.jpg", (500, 700, 2000, 1675), "Potere",
         "Ha ragionato come chi decide: ha pesato interessi e conseguenze, e ha guardato a chi conveniva ogni versione."),
        ("22_tavolo_intuizione.jpg", (100, 250, 1300, 1030), "Intuizione",
         "Ha ragionato come chi intuisce: ha colto i segnali tra le righe e li ha trasformati in prove."),
    ]
    tw_, th_ = 390, 236
    y = 262
    tx = M + tw_ + 32; maxw = W - M - tx
    mf = v.font("EBGaramond.ttf", 31)
    for nome_file, crop, nome, merito in tavoli:
        ph = grade_vivo(foto(nome_file).crop(crop), (tw_, th_))
        img.paste(ph, (M, y))
        d.rectangle([M, y + th_ - 5, M + tw_, y + th_], fill=v.RED)
        d.text((tx, y - 4), ("Tavolo " + nome).upper(), font=v.H_BOLD(42), fill=v.INK)
        yy = y + 50
        for line in v.wrap(d, merito, mf, maxw):
            d.text((tx, yy), line, font=mf, fill=v.INK); yy += 40
        y += th_ + 22
    cf = v.B_LIGHT(16)
    d.text((M, y - 18), CRED, font=cf, fill=(120, 116, 108))
    y += 14
    d.rectangle([M, y, M + 120, y + 6], fill=v.RED); y += 24
    cl = "I miei complimenti a tutti i tavoli che sono stati in grado di dimostrare la tesi con le prove corrette."
    for line in v.wrap(d, cl, v.font("EBGaramond-Italic.ttf", 36), W - 2 * M):
        d.text((M, y), line, font=v.font("EBGaramond-Italic.ttf", 36), fill=v.RED); y += 46
    v.footer(d, page)
    return img

# 2 · complimenti ai tavoli: i tre segnaposto e i meriti di ciascun tavolo
# 14/12 ore 14:30: slide dei meriti dei tavoli TOLTA su richiesta di Luca («approfondiremo in un post successivo»); grid_slide resta qui per quel post.

# 3 · grazie a chi ci ha ospitato: i tre tavoli al lavoro (foto inviate da Luca il 14/12)
def slide_tre_tavoli(page):
    """Slide 2 (rivista 14/12 ore 14:50): i tre tavoli al lavoro in alto, poi tutti i ringraziamenti
    (VALE, Acquario Studios, Giulia Vola, partecipanti, la moglie di Luca) e l'annuncio delle foto sul sito."""
    W, H, M = v.W, v.H, v.M
    img = Image.new("RGB", (W, H), v.PAPER)
    g = 6; ph = 440
    cw_ = (W - 2 * g) // 3
    tavoli = [("22_gioco_potere.jpg", (640, 0, 2240, 1932)),
              ("22_gioco_conoscenza.jpg", (300, 60, 1900, 1932)),
              ("22_gioco_intuizione.jpg", (380, 100, 1980, 1932))]
    x = 0
    for i, (f, crop) in enumerate(tavoli):
        w = cw_ if i < 2 else W - x
        img.paste(grade_vivo(foto(f).crop(crop), (w, ph)), (x, 0))
        x += w + g
    sh = Image.new("L", (W, 210), 0); sd = ImageDraw.Draw(sh)
    for y in range(210): sd.line([(0, y), (W, y)], fill=int(225 * (1 - y / 210) ** 0.8))
    img.paste(Image.new("RGB", (W, 210), v.INK), (0, 0), sh)
    def testa(dd):
        v.tracked(dd, M, 50, RUB.upper(), v.B_MED(25), v.PAPER, 5)
        v.tracked(dd, W - M - v.tw(dd, NUM, v.B_MED(25), 5), 50, NUM, v.B_MED(25), v.PAPER, 5)
    con_ombra(img, testa)
    d = ImageDraw.Draw(img)
    cf = v.B_REG(18); cw = d.textlength(CRED, font=cf); cy = ph - 38
    d.rectangle((W - M - cw - 12, cy - 4, W - M + 12, cy + 28), fill=v.INK)
    d.text((W - M - cw, cy), CRED, font=cf, fill=(240, 238, 232))
    d.rectangle([0, ph, W, ph + 6], fill=v.RED)
    y = ph + 34
    d.text((M, y), "GRAZIE", font=v.H_BOLD(84), fill=v.INK)
    v.tracked(d, M + d.textlength("GRAZIE", font=v.H_BOLD(84)) + 26, y + 46, "A CHI HA RESO POSSIBILE LA SERATA",
              v.B_MED(21), v.GOLD, 4)
    y += 104
    righe = [   # 14/12 ore 16:15: testi rivisti da Luca (ospitalità e fiducia; partecipanti attivi)
        ("Acquario Studios, Giulia Vola e VALE – Polo Culturale",
         "per l'ospitalità e la fiducia: ci avete aperto le porte e ci avete voluti "
         "nel programma di apertura per l'inaugurazione della nuova Biblioteca Centrale"),
        ("Tutti i partecipanti", "per essere venuti, per aver partecipato attivamente e per aver indagato a fondo, "
         "ai tavoli e da osservatori"),
        ("Mia moglie Eleonora", "che mi ha sostenuto in tutto e per tutto: ha collaborato alla realizzazione "
         "del gioco e durante la serata mi ha fatto da spalla nella conduzione"),
    ]
    nf = v.H_BOLD(36); rf = v.font("EBGaramond.ttf", 29)
    tx = M + 24; maxw = W - M - tx
    for nome, perche in righe:
        d.rectangle([M, y + 12, M + 8, y + 20], fill=v.RED)
        for line in v.wrap(d, nome.upper(), nf, maxw):
            d.text((tx, y), line, font=nf, fill=v.INK); y += 40
        y += 2
        for line in v.wrap(d, perche, rf, maxw):
            d.text((tx, y), line, font=rf, fill=(60, 64, 66)); y += 37
        y += 36
    # 14/12 ore 16:15: piccola foto di Luca tolta su richiesta di Luca
    # annuncio del sito
    by = y + 24; bh = 116
    d.rectangle([M, by, W - M, by + bh], fill=v.INK)
    d.rectangle([M, by, M + 8, by + bh], fill=v.RED)
    v.tracked(d, M + 36, by + 22, "PROSSIMAMENTE SU LUCACRUDI.COM", v.B_MED(24), v.GOLD, 5)
    d.text((M + 36, by + 56), "Le foto più dettagliate della serata.", font=v.font("EBGaramond-Italic.ttf", 36), fill=v.PAPER)
    v.footer(d, page)
    return img

img = slide_tre_tavoli("2/3")
img.save(os.path.join(OUT, "022_grazie_2.png"), optimize=True)

# 4 · grazie ai partecipanti: foto intera, testo minimo (motto rivisto 14/12)
luca = foto("22_luca_crudi.jpg")                  # 1932×2576
img = full_bleed(luca, None, "Ogni scelta ha un prezzo.", "Grazie a chi ha scelto di indagare.", "3/3", CRED, 88)
img.save(os.path.join(OUT, "022_grazie_3.png"), optimize=True)
print("ok")
