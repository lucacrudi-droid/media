"""Post 020 · Istruttoria «Il viaggio obbligatorio» (FOMO e viaggi, Machu Picchu) · stile v2, carosello 7 slide.
Creato il 05/12/2026 su via libera di Luca («predisponi, ma non pianificare ancora la pubblicazione»).
Uso: python3 build_fomo_viaggi.py <cartella foto> <cartella output>
Foto: 20_mp_bingham_1912.png, 20_mp_folla_2012.jpg, 20_mp_folla_2014.jpg. Senza una foto la slide esce su carta.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "strumenti"))
import stile_v2 as v
from PIL import Image, ImageDraw

FOTO, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
R, N, TOT = "ISTRUTTORIA", "020", 7

def foto(n):
    p = os.path.join(FOTO, n)
    return Image.open(p).convert("RGB") if os.path.exists(p) else None
def frac(img, x0, y0, x1, y1):
    if img is None: return None
    w, h = img.size
    return (int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))
def pts(photo, crop, label, sub, body, page, quote=False, credit=None):
    if photo is None:
        return v.text_slide(R, N, label, sub, body, page, quote)
    return v.photo_text_slide(photo, crop, R, N, label, sub, body, page, quote, credit)
def fonti(img, testo):
    d = ImageDraw.Draw(img); f = v.B_LIGHT(17); y = v.H - 138
    for riga in v.wrap(d, "Fonti: " + testo, f, v.W - 2 * v.M)[:2][::-1]:
        d.text((v.M, y), riga, font=f, fill=(120, 116, 108)); y -= 24
    return img

S_MC = "Ministerio de Cultura del Perú, R.M. 000080-2024-MC (gob.pe)"
S_UN = "UNESCO, Comitato del Patrimonio mondiale, decisione 48 COM 7B.65 (2026)"
S_BA = "Bansal et al., «Selfies: A boon or bane?», J Family Med Prim Care 2018 (PubMed 30234062)"
S_HA = "Hayran, Anik, Gürhan-Canli, PLoS One 2020, e0232318 (PubMed 32353059)"
S_ALL = "Ministerio de Cultura del Perú · UNESCO 48 COM 7B.65 · J Family Med Prim Care 2018 · PLoS One 2020"

bing, f12, f14 = foto("20_mp_bingham_1912.png"), foto("20_mp_folla_2012.jpg"), foto("20_mp_folla_2014.jpg")
C_BING = "Machu Picchu, 1912 · foto Hiram Bingham (National Geographic, 1913) · pubblico dominio"
C_F12 = "Machu Picchu, 2/12/2012 · foto Murray Foubister · CC BY-SA 2.0"
C_F14 = "Machu Picchu, 22/8/2014 · foto «bobistraveling» · CC BY 2.0"

s = []
s.append(fonti(v.photo_cover(bing, R, N, "Machu Picchu · 1912 / 2026",
    "Non viaggi per vedere. Viaggi per non perderti.", "E intanto ti perdi il viaggio.", C_BING, f"1/{TOT}")
    if bing is not None else v.text_slide(R, N, "Il viaggio obbligatorio", "Machu Picchu · 1912 / 2026",
    "E intanto ti perdi il viaggio.", f"1/{TOT}"), S_ALL))
s.append(fonti(pts(f12, frac(f12, 0.0, 0.12, 1.0, 0.80), "5.600 al giorno", "Carmela · la giornalista · i fatti",
    "Il Perù fa entrare nella cittadella inca fino a 4.500 persone al giorno, 5.600 in alta stagione. "
    "Nel 2026 il Comitato del Patrimonio mondiale UNESCO ha espresso di nuovo la sua preoccupazione: "
    "gli ingressi superano ancora la capacità approvata dallo studio del 2015.",
    f"2/{TOT}", credit=C_F12), S_MC + " · " + S_UN))
s.append(fonti(pts(f14, frac(f14, 0.12, 0.28, 0.92, 0.75), "259", "Carmela · la giornalista · i fatti",
    "Dall’ottobre 2011 al novembre 2017 sono morte 259 persone, in 137 incidenti, mentre si scattavano un selfie. "
    "Età media: 22,9 anni. Le cause più frequenti: annegamento, mezzi di trasporto, cadute. "
    "Gli autori chiedono «zone senza selfie» nei luoghi turistici.",
    f"3/{TOT}", credit=C_F14), S_BA))
s.append(fonti(pts(f12, frac(f12, 0.02, 0.45, 0.82, 0.85), "Teng", "il finanziatore",
    "“Ultimi posti”. “Solo oggi”. “Ci sono già stati tutti”. Non si vende un viaggio: si vende la paura di restare fuori. "
    "E quella paura non ha un numero chiuso.",
    f"4/{TOT}", quote=True, credit=C_F12), S_MC))
s.append(fonti(pts(bing, frac(bing, 0.10, 0.35, 0.90, 0.88), "George", "quello che fa domande",
    "Nel 1912 Hiram Bingham fotografò la città vuota. Oggi migliaia di persone al giorno scattano quasi la stessa foto. "
    "Andiamo a vedere un posto, o a dimostrare di esserci stati? E chi lo decide, che cosa vale la pena vedere?",
    f"5/{TOT}", quote=True, credit=C_BING), S_UN))
s.append(fonti(pts(f14, frac(f14, 0.28, 0.34, 0.72, 0.58), "Diana", "la più responsabile",
    "Restiamo sui fatti. Uno studio del 2020, in laboratorio e sul campo, mostra che sapere di un’esperienza migliore altrove "
    "riduce la voglia di ripetere quella che stai vivendo, e può fartela valutare di meno. "
    "La paura di perderti qualcosa ti fa perdere proprio quello.",
    f"6/{TOT}", quote=True, credit=C_F14), S_HA))
s.append(fonti(v.text_slide(R, N, "Che cosa ti perdi?", "Mentre pensi a quello che ti perdi",
    "Qual è l’ultimo viaggio che hai fatto per poter dire di esserci stato? Scrivilo nei commenti.\n\n"
    "La linea bianca · Saga della Linea Bianca, volume I", f"7/{TOT}"), S_ALL))

for i, im in enumerate(s, 1):
    im.save(os.path.join(OUT, f"020_fomo_viaggi_{i}.png"), optimize=True)
print("ok", len(s))
