"""Most Important 180: OCR each page; correct options are the green-highlighted rows."""
import sys, json, re, subprocess, io
import numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor

def tsv(img):
    b = io.BytesIO(); img.save(b, format="PNG")
    p = subprocess.run(["tesseract", "stdin", "stdout", "--psm", "4", "tsv"], input=b.getvalue(), capture_output=True)
    lines = {}
    for row in p.stdout.decode("utf-8", "replace").split("\n")[1:]:
        f = row.split("\t")
        if len(f) < 12 or not f[11].strip() or f[0] != "5": continue
        key = (int(f[2]), int(f[3]), int(f[4]))
        x, y, w, h = map(int, f[6:10])
        L = lines.setdefault(key, {"words": [], "y0": y, "y1": y + h, "x0": x})
        L["words"].append(f[11]); L["y0"] = min(L["y0"], y); L["y1"] = max(L["y1"], y + h); L["x0"] = min(L["x0"], x)
    out = sorted(lines.values(), key=lambda L: (L["y0"], L["x0"]))
    return [dict(t=" ".join(L["words"]), y=(L["y0"] + L["y1"]) // 2, y0=L["y0"], x=L["x0"]) for L in out]

def page(path):
    im = Image.open(path).convert("RGB"); a = np.asarray(im).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    green = (g > 225) & (r > 180) & (r < 225) & (b > 180) & (b < 225) & (g - r > 25)
    grow = green.sum(axis=1) > a.shape[1] * 0.15
    lines = tsv(im.convert("L"))
    return dict(page=path, lines=lines, green=[int(i) for i in np.where(grow)[0]])

if __name__ == "__main__":
    with ProcessPoolExecutor(8) as ex: res = list(ex.map(page, sys.argv[2:]))
    json.dump(res, open(sys.argv[1], "w"), ensure_ascii=False)
    print(len(res), "pages")
