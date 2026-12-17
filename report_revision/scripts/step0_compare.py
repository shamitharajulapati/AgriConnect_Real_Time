import re, os, difflib
from rapidfuzz import fuzz

ROOT = r"D:\AgriConnect_Real_Time\report_revision"
OUT = os.path.join(ROOT, "output")

md = open(os.path.join(ROOT, "agriconnect_project_report.md"), encoding="utf-8").read().splitlines()
# md body = Chapter 1 .. end of Chapter 10 (line 223 .. 744 in 1-based)
body = md[222:744]

def strip_md(lines):
    out = []
    for l in lines:
        s = l
        s = re.sub(r"^\s*#{1,6}\s*", "", s)
        s = re.sub(r"^\s*[-*]\s+", "", s)
        s = re.sub(r"^\s*\d+\.\s+", "", s)
        s = s.replace("**", "").replace("*", "").replace("$", "").replace("\\", "")
        s = s.replace("---", " ")
        out.append(s)
    return "\n".join(out)

md_text = strip_md(body)

pdf = open(os.path.join(OUT, "pdf_layout_text.txt"), encoding="utf-8").read()
pages = re.split(r"===== PAGE (\d+) =====", pdf)
pg = {}
it = iter(pages[1:])
for num, b in zip(it, it):
    pg[int(num)] = b
pdf_body = "\n".join(pg[i] for i in range(10, 49))

def norm(t):
    t = t.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    t = t.replace("\u2013", "-").replace("\u2014", "-").replace("\u00ad", "")
    t = re.sub(r"-\s*\n\s*", "", t)          # de-hyphenate line breaks
    t = re.sub(r"\s+", " ", t)
    return t

def sentences(t):
    t = norm(t)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"(])", t)
    return [p.strip() for p in parts if len(p.strip()) > 15]

md_s = sentences(md_text)
pdf_s = sentences(pdf_body)
print("md sentences:", len(md_s), " pdf sentences:", len(pdf_s))

# For each md sentence, best fuzzy match in pdf
pdf_norm = [re.sub(r"[^a-z0-9 ]", "", s.lower()) for s in pdf_s]
unmatched = []
for s in md_s:
    sn = re.sub(r"[^a-z0-9 ]", "", s.lower())
    best = 0
    for pn in pdf_norm:
        sc = fuzz.token_set_ratio(sn, pn)
        if sc > best:
            best = sc
        if best >= 97:
            break
    if best < 85:
        unmatched.append((round(best), s))

print("\nMD sentences with NO close match in PDF body (%d):" % len(unmatched))
for sc, s in unmatched:
    print("  [%d] %s" % (sc, s[:200]))

# reverse: pdf sentences not in md
md_norm = [re.sub(r"[^a-z0-9 ]", "", s.lower()) for s in md_s]
extra = []
for s in pdf_s:
    sn = re.sub(r"[^a-z0-9 ]", "", s.lower())
    best = 0
    for mn in md_norm:
        sc = fuzz.token_set_ratio(sn, mn)
        if sc > best:
            best = sc
        if best >= 97:
            break
    if best < 85:
        extra.append((round(best), s))
print("\nPDF body sentences with NO close match in MD (%d):" % len(extra))
for sc, s in extra:
    print("  [%d] %s" % (sc, s[:200]))
