# -*- coding: utf-8 -*-
"""One-off: turn the big portrait scans into web-size pictures for the Spanish edition.

Needs Pillow and PyMuPDF (pip install pillow pymupdf). Run from the repo root:
    python tools/es/make_images.py          # only makes pictures that are missing
    python tools/es/make_images.py --all    # remakes every picture
    python tools/es/make_images.py --thumbs # remakes only the square grid thumbnails
                                            # (after changing a focus point or zoom in book.py)
"""
import os, sys, io
from PIL import Image, ImageOps
sys.path.insert(0, os.path.dirname(__file__))
from book import SECTIONS, SCANS, CROPS, THUMB_ZOOM, THUMB_ZOOM_DEFAULT

Image.MAX_IMAGE_PIXELS = None
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "es", "img")
FULL_LONG_SIDE, THUMB_SIDE = 1600, 640

def load(path):
    if path.lower().endswith(".pdf"):
        import fitz
        page = fitz.open(path)[0]
        z = 4000 / max(page.rect.width, page.rect.height)
        im = Image.open(io.BytesIO(page.get_pixmap(matrix=fitz.Matrix(z, z)).tobytes("png")))
    else:
        im = ImageOps.exif_transpose(Image.open(path))
    return im.convert("RGB")

def trim_white(im):
    """Cut off the blank paper around a scan: rows/columns that are almost all white."""
    g = im.convert("L").resize((400, max(1, round(400 * im.height / im.width))))
    w, h = g.size; px = g.load()
    dark_col = [sum(px[x, y] < 228 for y in range(h)) / h for x in range(w)]
    dark_row = [sum(px[x, y] < 228 for x in range(w)) / w for y in range(h)]
    def edge(v):
        a = next((i for i, d in enumerate(v) if d > 0.12), 0)
        b = next((i for i, d in enumerate(reversed(v)) if d > 0.12), 0)
        return a / len(v), 1 - b / len(v)
    (l, r), (t, b) = edge(dark_col), edge(dark_row)
    if r - l < 0.5 or b - t < 0.5:      # mostly-white artwork: leave it alone
        return im
    return im.crop((round(l * im.width), round(t * im.height), round(r * im.width), round(b * im.height)))

def square_thumb(full_path, thumb_path, slug, focus):
    im = trim_white(Image.open(full_path).convert("RGB"))
    fx, fy = [float(v.strip("%")) / 100 for v in focus.split()]
    side = min(im.size) * THUMB_ZOOM.get(slug, THUMB_ZOOM_DEFAULT)
    x = min(max(fx * im.width - side / 2, 0), im.width - side)
    y = min(max(fy * im.height - side / 2, 0), im.height - side)
    t = im.crop((round(x), round(y), round(x + side), round(y + side))).resize((THUMB_SIDE, THUMB_SIDE), Image.LANCZOS)
    t.save(thumb_path, quality=78, optimize=True, progressive=True)

def main():
    redo, thumbs_only = "--all" in sys.argv, "--thumbs" in sys.argv
    os.makedirs(os.path.join(OUT, "thumbs"), exist_ok=True)
    for _, _, _, people in SECTIONS:
        for slug, _, _, scan, focus in people:
            full, thumb = os.path.join(OUT, slug + ".jpg"), os.path.join(OUT, "thumbs", slug + ".jpg")
            if not os.path.exists(full) or (redo and not thumbs_only):
                im = load(os.path.join(os.path.expanduser(SCANS), scan))
                if scan in CROPS:
                    l, t, r, b = CROPS[scan]
                    im = im.crop((int(l * im.width), int(t * im.height), int(r * im.width), int(b * im.height)))
                im.thumbnail((FULL_LONG_SIDE, FULL_LONG_SIDE), Image.LANCZOS)
                im.save(full, quality=82, optimize=True, progressive=True)
                print("full ", slug, im.size)
            if redo or thumbs_only or not os.path.exists(thumb):
                square_thumb(full, thumb, slug, focus)

if __name__ == "__main__":
    main()
