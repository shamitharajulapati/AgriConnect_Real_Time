import fitz, os, re, csv, io
from PIL import Image

ROOT = r"D:\AgriConnect_Real_Time\report_revision"
FIG = os.path.join(ROOT, "figures")
RAW = os.path.join(FIG, "embedded_raw")
os.makedirs(RAW, exist_ok=True)
doc = fitz.open(os.path.join(ROOT, "AgriConnect_Project_Report_Final.pdf"))

# ---- 1. extract every embedded image ----
rows = []
for pno in range(doc.page_count):
    page = doc[pno]
    for img in page.get_images(full=True):
        xref = img[0]
        try:
            pix = fitz.Pixmap(doc, xref)
            if pix.n - pix.alpha >= 4:
                pix = fitz.Pixmap(fitz.csRGB, pix)
            name = "p%02d_x%d.png" % (pno + 1, xref)
            pix.save(os.path.join(RAW, name))
            rows.append((pno + 1, xref, pix.width, pix.height, name))
        except Exception as e:
            rows.append((pno + 1, xref, -1, -1, "ERR:%s" % e))
print("embedded images:")
for r in rows:
    print("  ", r)
with open(os.path.join(FIG, "embedded_images.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["page", "xref", "width", "height", "file"])
    w.writerows(rows)

# ---- 2. vector figures: cluster drawings above each caption ----
FIG_CAP = {
    "7.1": 29, "7.2": 30, "7.3": 30, "8.1": 32, "8.2": 34,
    "8.3": 35, "8.4": 36, "8.5": 37, "8.6": 38,
}

def caption_rect(page, label):
    hits = page.search_for("Figure " + label + ":")
    return hits[0] if hits else None

manifest = []
for label, pno in FIG_CAP.items():
    page = doc[pno - 1]
    cap = caption_rect(page, label)
    clusters = page.cluster_drawings()
    cands = []
    for c in clusters:
        r = fitz.Rect(c)
        if cap is not None and r.y1 <= cap.y0 + 2 and r.width > 60 and r.height > 40:
            cands.append((cap.y0 - r.y1, r))
    if cands:
        cands.sort(key=lambda t: t[0])
        rect = cands[0][1]
    elif clusters:
        # fallback: largest cluster on page
        rect = fitz.Rect(max(clusters, key=lambda c: fitz.Rect(c).get_area()))
    else:
        rect = None
    if rect is None:
        print("NO FIGURE REGION for", label)
        continue
    # expand to include any text blocks that overlap the diagram region (node labels)
    for b in page.get_text("blocks"):
        br = fitz.Rect(b[:4])
        if br.intersects(rect) and cap is not None and br.y1 <= cap.y0 + 2:
            rect |= br
    rect = fitz.Rect(rect.x0 - 6, rect.y0 - 6, rect.x1 + 6, rect.y1 + 6)
    pix = page.get_pixmap(clip=rect, dpi=200)
    fn = "fig_%s.png" % label.replace(".", "_")
    pix.save(os.path.join(FIG, fn))
    manifest.append((label, fn, pno, rect))
    print("figure", label, "page", pno, "rect", [round(v) for v in rect], "->", fn, pix.width, "x", pix.height)

# ---- 3. Figure 9.1 : compose the three embedded screenshots ----
imgs = []
for xref in (79, 80, 81):
    pix = fitz.Pixmap(doc, xref)
    if pix.n - pix.alpha >= 4:
        pix = fitz.Pixmap(fitz.csRGB, pix)
    imgs.append(Image.open(io.BytesIO(pix.tobytes("png"))))
h = max(i.height for i in imgs)
gap = 30
W = sum(i.width for i in imgs) + gap * (len(imgs) - 1)
canvas = Image.new("RGB", (W, h), "white")
x = 0
for i in imgs:
    canvas.paste(i, (x, 0))
    x += i.width + gap
canvas.save(os.path.join(FIG, "fig_9_1.png"))
manifest.append(("9.1", "fig_9_1.png", 41, None))
print("figure 9.1 -> fig_9_1.png", canvas.size)

# ---- 4. appendix images ----
for label, pno, xref in [("B.1", 52, 103), ("C.1", 53, 694)]:
    pix = fitz.Pixmap(doc, xref)
    if pix.n - pix.alpha >= 4:
        pix = fitz.Pixmap(fitz.csRGB, pix)
    fn = "fig_%s.png" % label.replace(".", "_")
    pix.save(os.path.join(FIG, fn))
    manifest.append((label, fn, pno, None))
    print("appendix figure", label, "->", fn, pix.width, "x", pix.height)

with open(os.path.join(FIG, "manifest_raw.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["figure", "file", "page", "rect"])
    for m in manifest:
        w.writerow([m[0], m[1], m[2], m[3]])
print("DONE")
