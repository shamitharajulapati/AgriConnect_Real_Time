import fitz, os, re, csv, json
import numpy as np
from rapidfuzz import fuzz

ROOT = r"D:\AgriConnect_Real_Time\report_revision"
OUT = os.path.join(ROOT, "output")

AI_COLOR = (193, 231, 239)
PLAG_COLORS = [
    (254, 220, 231), (251, 220, 217), (214, 229, 251), (251, 225, 207),
    (236, 223, 254), (205, 235, 235), (249, 238, 203), (193, 236, 223),
    (251, 220, 233), (224, 237, 251), (216, 240, 225), (253, 230, 216),
    (240, 230, 253), (210, 238, 238), (252, 241, 214), (200, 240, 230),
]
TOL = 12

SKIP = re.compile(r"(Page\s+\d+\s+of\s+\d+|Submission ID|trn:oid|Turnitin|Integrity Overview|Cover Page)", re.I)


def page_pixels(page):
    pix = page.get_pixmap(dpi=72, colorspace=fitz.csRGB)
    arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
    return arr[:, :, :3]


def frac_color(arr, bbox, color):
    x0, y0, x1, y1 = [int(v) for v in bbox]
    x0 = max(0, x0); y0 = max(0, y0)
    x1 = min(arr.shape[1] - 1, x1); y1 = min(arr.shape[0] - 1, y1)
    if x1 <= x0 or y1 <= y0:
        return 0.0
    reg = arr[y0:y1 + 1, x0:x1 + 1].astype(int)
    d = np.abs(reg - np.array(color)).max(axis=2)
    return float((d <= TOL).mean())


def lines_of(page):
    out = []
    d = page.get_text("dict")
    for b in d.get("blocks", []):
        for l in b.get("lines", []):
            txt = "".join(s["text"] for s in l["spans"])
            out.append((l["bbox"], txt, l["spans"]))
    return out


def detect(pdf, colors, thresh):
    doc = fitz.open(os.path.join(ROOT, pdf))
    passages = []
    cur = None
    for pno in range(doc.page_count):
        page = doc[pno]
        arr = page_pixels(page)
        for bbox, txt, spans in lines_of(page):
            t = txt.strip()
            if not t or SKIP.search(t):
                continue
            if bbox[1] < 55 or bbox[3] > arr.shape[0] - 30:
                continue
            f = max(frac_color(arr, bbox, c) for c in colors)
            if f > thresh:
                if cur is None:
                    cur = {"pages": [pno + 1], "lines": [t], "fracs": [round(f, 2)]}
                else:
                    if pno + 1 not in cur["pages"]:
                        cur["pages"].append(pno + 1)
                    cur["lines"].append(t)
                    cur["fracs"].append(round(f, 2))
            else:
                if cur is not None:
                    passages.append(cur)
                    cur = None
    if cur is not None:
        passages.append(cur)
    return passages


# ---------- AI ----------
ai = detect("AgriConnect_Project_Report_Final_AI.pdf", [AI_COLOR], 0.35)
print("AI passages:", len(ai))
with open(os.path.join(OUT, "ai_passages.json"), "w", encoding="utf-8") as fh:
    json.dump(ai, fh, indent=1, ensure_ascii=False)

# ---------- PLAG ----------
plag = detect("AgriConnect_Project_Report_Final_PLAG.pdf", PLAG_COLORS, 0.35)
print("PLAG passages:", len(plag))
with open(os.path.join(OUT, "plag_passages.json"), "w", encoding="utf-8") as fh:
    json.dump(plag, fh, indent=1, ensure_ascii=False)

# chapter share summary for AI
def chapter_of(text, page):
    return text

with open(os.path.join(OUT, "ai_passage_lines.txt"), "w", encoding="utf-8") as fh:
    for i, p in enumerate(ai):
        fh.write("### AI PASSAGE %d  pages=%s  avg_frac=%.2f\n" % (i + 1, p["pages"], sum(p["fracs"]) / len(p["fracs"])))
        fh.write(" ".join(p["lines"]) + "\n\n")
with open(os.path.join(OUT, "plag_passage_lines.txt"), "w", encoding="utf-8") as fh:
    for i, p in enumerate(plag):
        fh.write("### PLAG PASSAGE %d  pages=%s  avg_frac=%.2f\n" % (i + 1, p["pages"], sum(p["fracs"]) / len(p["fracs"])))
        fh.write(" ".join(p["lines"]) + "\n\n")
print("wrote passage dumps")
