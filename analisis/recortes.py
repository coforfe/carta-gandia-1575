"""Recortes ampliados de las páginas con cifra, en tiras solapadas, para transcribir. Uso: python3 -I analisis/recortes.py ."""
import sys
from pathlib import Path
from PIL import Image, ImageOps
R = Path(sys.argv[1]).resolve(); D = R / "datos/derivados"
# folio: (imagen, x0, x1, y0, y1)
PAG = {"603r": (521, 1780, 3230, 800, 2400), "603v": (522, 250, 1640, 60, 2400), "604r": (522, 1640, 3200, 60, 2420), "604v": (523, 180, 1640, 60, 1000),
       "612r": (530, 1780, 3160, 780, 2260), "612v": (531, 420, 1640, 60, 1100)}
ALTO, PASO, Z = 640, 560, 1.35
for f, (n, x0, x1, y0, y1) in PAG.items():
    p = ImageOps.autocontrast(Image.open(D / f"img{n}.jpeg").convert("L").crop((x0, y0, x1, y1)), cutoff=1)
    for i, y in enumerate(range(0, p.height - 80, PASO)):
        t = p.crop((0, y, p.width, min(y + ALTO, p.height)))
        t.resize((int(t.width * Z), int(t.height * Z)), Image.LANCZOS).save(D / f"recortes/{f}_{i+1}.png")
for x in sorted((D / "recortes").glob("*.png")): print(x.name, Image.open(x).size)
