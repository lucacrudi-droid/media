#!/usr/bin/env python3
"""019 · Curiosità disturbante «Isole Rat» (extra di tendenza, 30/11/2026, Trial Reel).
Grafiche 1080x1350 in stile v2; il Reel si monta con strumenti/build_reel.py.
Uso: python3 post-2026-11/build_isole_rat.py   (dalla radice del repository)
"""
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "strumenti"))
from stile_v2 import photo_cover, photo_text_slide, text_slide  # noqa: E402

OUT = ROOT / "post-2026-11"
FOTO = OUT / "foto"
RUB, NUM = "Curiosità disturbante", "019"

spartan = Image.open(FOTO / "19_cannikin_spartan.jpg")
stills_p = FOTO / "19_cannikin_stills.jpg"
stills = Image.open(stills_p) if stills_p.exists() else None

CRED_S = "Cannikin, Amchitka 1971 · U.S. Atomic Energy Commission · pubblico dominio"
CRED_F = "Cannikin, 6/11/1971: il suolo si solleva · U.S. DOE · pubblico dominio"

s1 = photo_cover(
    spartan, RUB, NUM,
    "Alaska · 30 novembre 2026",
    "Terremoto di magnitudo 7,4 alle isole Rat.",
    "Lì, nel 1971, facemmo esplodere quasi 5 megatoni.",
    CRED_S, page="1/3",
)
s1.save(OUT / "19_isole_rat_1.png")

if stills is not None:
    s2 = photo_text_slide(
        stills, (0, 0, stills.width, stills.height), RUB, NUM,
        "Il fatto", "USGS · DOE",
        "Stanotte alle 4:07 (ora italiana) un terremoto di magnitudo 7,4 ha colpito "
        "le isole Rat, nelle Aleutine, a 10 km di profondità. Allerta tsunami, poi revocata; "
        "danni improbabili. Su Amchitka, una di queste isole, il 6 novembre 1971 gli Stati Uniti "
        "fecero esplodere Cannikin: meno di 5 megatoni, a 1.790 metri sotto terra.",
        page="2/3", credit=CRED_F,
    )
else:
    s2 = text_slide(
        RUB, NUM, "Il fatto", "USGS · DOE",
        "Stanotte alle 4:07 (ora italiana) un terremoto di magnitudo 7,4 ha colpito "
        "le isole Rat, nelle Aleutine, a 10 km di profondità. Allerta tsunami, poi revocata; "
        "danni improbabili. Su Amchitka, una di queste isole, il 6 novembre 1971 gli Stati Uniti "
        "fecero esplodere Cannikin: meno di 5 megatoni, a 1.790 metri sotto terra.",
        page="2/3",
    )
s2.save(OUT / "19_isole_rat_2.png")

s3 = text_slide(
    RUB, NUM, "La domanda", "Febbraio 1965 · novembre 1971",
    "Sei anni prima, a 123 km da lì, un terremoto di magnitudo 8,7 aveva mandato uno "
    "tsunami attraverso il Pacifico. Il più grande test nucleare sotterraneo degli Stati Uniti "
    "fu fatto proprio lì. Chi decide dove si può oltrepassare la linea?",
    page="3/3",
)
s3.save(OUT / "19_isole_rat_3.png")
print("ok")
