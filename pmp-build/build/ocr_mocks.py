"""OCR each mock page by cropping the blue question box and the beige answer box separately."""
import sys, json, subprocess, os, re
import numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor

BLUE = np.array([231, 243, 245]); BEIGE = np.array([252, 239, 220])

def boxes(arr, col, tol=6):
    m = (np.abs(arr.astype(int) - col).max(axis=2) <= tol)
    rows = np.where(m.sum(axis=1) > 40)[0]; cols = np.where(m.sum(axis=0) > 40)[0]
    if len(rows) == 0: return None
    return (int(cols.min()), int(rows.min()), int(cols.max()), int(rows.max()))

def ocr(img, psm=6):
    p = subprocess.run(["tesseract", "stdin", "stdout", "--psm", str(psm)], input=img_bytes(img), capture_output=True)
    return p.stdout.decode("utf-8", "replace")

def img_bytes(img):
    import io; b = io.BytesIO(); img.save(b, format="PNG"); return b.getvalue()

def page(path):
    im = Image.open(path).convert("RGB"); a = np.asarray(im)
    qb, ab = boxes(a, BLUE), boxes(a, BEIGE)
    out = {"page": path}
    if qb:
        q = im.crop((qb[0], qb[1], qb[2] + 1, qb[3] + 1))
        # blank out any beige overlapping the blue box region
        qa = np.asarray(q).copy(); mask = (np.abs(qa.astype(int) - BEIGE).max(axis=2) <= 6); qa[mask] = 255
        if ab:  # also blank beige box area inside crop
            x0, y0 = max(ab[0] - qb[0], 0), max(ab[1] - qb[1], 0)
            x1, y1 = min(ab[2] - qb[0], qa.shape[1]), min(ab[3] - qb[1], qa.shape[0])
            if x1 > x0 and y1 > y0: qa[y0:y1, x0:x1] = 255
        out["q"] = ocr(Image.fromarray(qa).convert("L"))
    if ab:
        out["a"] = ocr(im.crop((ab[0], ab[1], ab[2] + 1, ab[3] + 1)).convert("L"))
    if not qb:
        out["full"] = ocr(im.convert("L"), 3)
    return out

if __name__ == "__main__":
    paths = sys.argv[2:]
    with ProcessPoolExecutor(8) as ex: res = list(ex.map(page, paths))
    json.dump(res, open(sys.argv[1], "w"), ensure_ascii=False, indent=0)
    print(len(res), "pages;", sum(1 for r in res if "q" in r), "with question box;", sum(1 for r in res if "a" in r), "with answer box")
