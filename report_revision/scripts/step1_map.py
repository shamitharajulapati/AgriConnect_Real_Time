import os, re, json, csv
from rapidfuzz import fuzz

ROOT = r"D:\AgriConnect_Real_Time\report_revision"
OUT = os.path.join(ROOT, "output")
md = open(os.path.join(ROOT, "agriconnect_project_report.md"), encoding="utf-8").read().splitlines()

ai = json.load(open(os.path.join(OUT, "ai_passages.json"), encoding="utf-8"))
plag = json.load(open(os.path.join(OUT, "plag_passages.json"), encoding="utf-8"))
ai_text = [" ".join(p["lines"]) for p in ai]
plag_text = [" ".join(p["lines"]) for p in plag]

def norm(t):
    t = t.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    t = t.replace("\u2013", "-").replace("\u2014", "-").replace("\u00ad", "")
    t = re.sub(r"-\s+", "", t)
    t = re.sub(r"[^a-z0-9 ]", " ", t.lower())
    return re.sub(r"\s+", " ", t).strip()

ai_n = [norm(t) for t in ai_text]
plag_n = [norm(t) for t in plag_text]

def sents(t):
    t = re.sub(r"\s+", " ", t)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"(])", t)
    return [p.strip() for p in parts if len(p.strip()) > 20]

def flagged_frac(para, corpus):
    ss = sents(para)
    if not ss:
        return 0.0, ""
    hit = 0
    best_src = ""
    for s in ss:
        sn = norm(s)
        best = 0; bs = ""
        for i, c in enumerate(corpus):
            sc = fuzz.token_set_ratio(sn, c)
            if sc > best:
                best = sc; bs = corpus[i]
            if best >= 95:
                break
        if best >= 80:
            hit += 1
            if not best_src:
                best_src = ai_text[i][:90] if corpus is ai_n else plag_text[i][:90]
    return hit / len(ss), best_src

rows = []
section = ""
pid = 0
for i, line in enumerate(md, 1):
    if re.match(r"^#{1,6}\s", line):
        section = re.sub(r"^#+\s*", "", line).strip()
        continue
    if i < 223 or i > 744:
        continue
    s = line.strip()
    if not s or s.startswith("|") or s == "---" or s.startswith("*Table") or s.startswith("*Figure") or s.startswith("$$") or s.startswith("$"):
        continue
    pid += 1
    af, asrc = flagged_frac(s, ai_n)
    pf, psrc = flagged_frac(s, plag_n)
    rows.append([section, "P%03d" % pid, "Y" if af >= 0.3 else "N", "Y" if pf >= 0.3 else "N", psrc])

with open(os.path.join(ROOT, "flagged_map.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["section", "paragraph_id", "ai_flag", "plag_flag", "matched_source"])
    w.writerows(rows)

aiy = sum(1 for r in rows if r[2] == "Y")
ply = sum(1 for r in rows if r[3] == "Y")
print("paragraphs:", len(rows), "ai_flagged:", aiy, "plag_flagged:", ply)
