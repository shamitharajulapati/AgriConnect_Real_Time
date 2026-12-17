import os, re, sys, difflib

ROOT = r"D:\AgriConnect_Real_Time\report_revision"
ORIG = os.path.join(ROOT, "agriconnect_project_report.md")
REV = os.path.join(ROOT, "agriconnect_project_report_revised.md")

old = open(ORIG, encoding="utf-8").read()
new = open(REV, encoding="utf-8").read() if os.path.exists(REV) else old

def body(t):
    a = t.index("## Chapter 1: INTRODUCTION")
    b = t.index("## REFERENCES")
    return t[a:b]

ob, nb = body(old), body(new)
fails = []

# 1. protected terms
terms = [l.strip() for l in open(os.path.join(ROOT, "protected_terms.txt"), encoding="utf-8") if l.strip()]
drops = []
for t in terms:
    c = ob.count(t)
    n = nb.count(t)
    if n < c:
        drops.append((t, c, n))
print("[1] protected terms: %d checked, %d dropped" % (len(terms), len(drops)))
for d in drops:
    print("    DROP %-40s old=%d new=%d" % d)
if drops:
    fails.append("protected terms dropped")

# 2. number set
num = re.compile(r"\d+(?:\.\d+)?%?")
on, nn = set(num.findall(ob)), set(num.findall(nb))
print("[2] numbers: old=%d new=%d  missing=%s  added=%s" % (
    len(on), len(nn), sorted(on - nn)[:20], sorted(nn - on)[:20]))
if on != nn:
    fails.append("number set differs")

# 3. citations
oc = re.findall(r"\[\d+\]", ob)
nc = re.findall(r"\[\d+\]", nb)
print("[3] citations: old=%d new=%d identical=%s" % (len(oc), len(nc), sorted(oc) == sorted(nc)))
if sorted(oc) != sorted(nc):
    fails.append("citations differ")

# 4. headings / tables / code / figure captions
def headings(t):
    return [l for l in t.splitlines() if re.match(r"^#{1,6}\s", l)]
def tables(t):
    return [l for l in t.splitlines() if l.strip().startswith("|")]
def codes(t):
    return t.count("```")
def figs(t):
    return re.findall(r"Figure \d+\.\d+", t)

# Figure captions present only in the source PDF are intentionally added to the md.
ALLOWED_ADDED_FIGS = {"Figure 8.2", "Figure 8.3", "Figure 8.4", "Figure 8.5", "Figure 8.6", "Figure 9.1"}

ok4 = True
for name, fn in [("headings", headings), ("tables", tables)]:
    o, n = fn(ob), fn(nb)
    if o != n:
        ok4 = False
        print("    [4] %s differ: old=%d new=%d" % (name, len(o), len(n)))
        for x in o:
            if x not in n:
                print("        missing:", str(x)[:90])

# figure refs: all original refs must survive; only documented PDF-only captions may be added
fo, fn = figs(ob), figs(nb)
missing_figs = [x for x in fo if x not in fn]
added_figs = sorted(set(fn) - set(fo))
if missing_figs or not set(added_figs) <= ALLOWED_ADDED_FIGS:
    ok4 = False
    print("    [4] figure refs changed: old=%d new=%d missing=%s added=%s" % (
        len(fo), len(fn), missing_figs, added_figs))
else:
    print("    [4] figure refs: all originals kept; added (documented) = %s" % added_figs)
if codes(ob) != codes(nb):
    ok4 = False
    print("    [4] code fences differ")
print("[4] headings/tables/code/figure-refs identical:", ok4)
if not ok4:
    fails.append("structure differs")

# 5. paragraph length changes >30%
def sections(t):
    out = {}
    cur = None
    for l in t.splitlines():
        if re.match(r"^#{1,6}\s", l):
            cur = l.strip()
            out.setdefault(cur, [])
        elif cur is not None and l.strip():
            out[cur].append(l.strip())
    return out
so, sn = sections(ob), sections(nb)
print("[5] paragraphs with >30%% length change:")
big = 0
for sec in so:
    if sec not in sn:
        continue
    for i, p in enumerate(so[sec]):
        if i >= len(sn[sec]):
            continue
        q = sn[sec][i]
        if max(len(p), len(q)) / max(1, min(len(p), len(q))) > 1.3:
            big += 1
            if big <= 12:
                print("    %s  #%d  old=%d new=%d" % (sec[:40], i + 1, len(p), len(q)))
                print("      OLD:", p[:110])
                print("      NEW:", q[:110])
print("    total flagged paragraphs:", big)

# 6. style metrics
def prose(t):
    out = []
    for l in t.splitlines():
        s = l.strip()
        if not s or s.startswith("#") or s.startswith("|") or s.startswith("$") or s == "---":
            continue
        if s.startswith("*Table") or s.startswith("*Figure"):
            continue
        s = re.sub(r"^\s*[-*]\s+", "", s)
        s = re.sub(r"^\s*\d+\.\s+", "", s)
        s = s.replace("**", "").replace("*", "")
        out.append(s)
    return " ".join(out)
def sents(t):
    t = re.sub(r"\s+", " ", t)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"(])", t) if len(s.strip()) > 2]
def metrics(t):
    t = prose(t)
    ss = sents(t)
    lens = [len(s.split()) for s in ss]
    mean = sum(lens) / len(lens)
    sd = (sum((x - mean) ** 2 for x in lens) / len(lens)) ** 0.5
    from collections import Counter
    op = Counter(s.split()[0] for s in ss if s.split())
    top10 = sum(c for _, c in op.most_common(10)) / len(ss)
    def c(w):
        return len(re.findall(r"\b" + re.escape(w) + r"\b", t, re.I))
    return dict(n=len(ss), mean=round(mean, 1), sd=round(sd, 1), top10=round(top10, 3),
                not_=c("not"), should=c("should"), does_not=c("does not"),
                rather_than=c("rather than"), is_not=c("is not"))
mo, mn = metrics(ob), metrics(nb)
print("[6] style  old:", mo)
print("        new:", mn)
BANNED = ["deliberately separated", "appropriately bounded", "intentionally easier",
          "remain part of the work ahead", "This distinction is important", "review therefore motivates",
          "makes relevant workflows available", "foundation for additional evaluation",
          "farmer-oriented", "motivates", "demonstrable"]
print("    banned phrases old:", {b: ob.count(b) for b in BANNED if ob.count(b)})
print("    banned phrases new:", {b: nb.count(b) for b in BANNED if nb.count(b)})
print("    em dashes in new body:", nb.count("\u2014"))

print()
print("VERDICT:", "PASS" if not fails else "FAIL " + "; ".join(fails))
