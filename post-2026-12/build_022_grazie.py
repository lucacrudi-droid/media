"""022 · Ringraziamento dopo l'evento «Il prezzo di una scelta» (dom 13/12/2026, Acquario Studios, Torino).
Carosello 4 slide 1080×1350, stile v2, foto di Luca Crudi (inviate da lui il 14/12/2026).
1 copertina: i tavoli in gioco · 2 complimenti ai tavoli (tavolo Intuizione) · 3 grazie ad Acquario, Giulia Vola e VALE (sala allestita) · 4 grazie ai partecipanti (Luca)
Uso: python3 build_022_grazie.py <cartella output>
"""
import os, sys
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, "..", "strumenti"))
import stile_v2 as v
from PIL import Image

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
                    "Il caso è stato riaperto.", "Grazie a tutti voi.", CRED, page="1/4")
img.save(os.path.join(OUT, "022_grazie_1.png"), optimize=True)

# 2 · complimenti ai tavoli
intu = foto("22_tavolo_intuizione.jpg")           # 2576×1932
img = v.photo_text_slide(intu, (150, 350, 2350, 1600), RUB, NUM,
    "Complimenti ai tavoli", "Gli indizi erano gli stessi, le scelte no",
    "Ogni tavolo ha letto le carte, discusso, scelto. Ed è grazie alle vostre scelte "
    "che la giustizia ha potuto riaprire il caso.", page="2/4", credit=CRED)
img.save(os.path.join(OUT, "022_grazie_2.png"), optimize=True)

# 3 · grazie a chi ci ha ospitato
sala = foto("22_sala_allestita.jpg")              # 1512×2016
img = v.photo_text_slide(sala, (0, 700, 1512, 1550), RUB, NUM,
    "Grazie a chi ci ha aperto le porte", "@acquariolibri · @giuliavola_vola · @valepoloculturale",
    "Ad Acquario Studios e a Giulia Vola, per averci accolto e aver reso possibile la serata. "
    "A VALE – Polo Culturale Valentino, che ci ha voluti nella festa di apertura della nuova Biblioteca Centrale.",
    page="3/4", credit=CRED)
img.save(os.path.join(OUT, "022_grazie_3.png"), optimize=True)

# 4 · grazie ai partecipanti
luca = foto("22_luca_crudi.jpg")                  # 1932×2576
img = v.photo_text_slide(luca, (0, 250, 1932, 1340), RUB, NUM,
    "Oltre ogni aspettativa", "Grazie a ogni investigatore",
    "A chi si è seduto ai tavoli, a chi ha seguito l'indagine da osservatore, "
    "a chi ha aspettato in lista d'attesa. Questa indagine è finita. La linea bianca continua.",
    page="4/4", credit=CRED)
img.save(os.path.join(OUT, "022_grazie_4.png"), optimize=True)
print("ok")
