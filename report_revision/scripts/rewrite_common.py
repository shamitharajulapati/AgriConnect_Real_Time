import os, sys, io

ROOT = r"D:\AgriConnect_Real_Time\report_revision"
ORIG = os.path.join(ROOT, "agriconnect_project_report.md")
REV = os.path.join(ROOT, "agriconnect_project_report_revised.md")


def apply_pairs(pairs, label=""):
    text = open(REV, encoding="utf-8").read()
    miss = []
    for old, new in pairs:
        if old not in text:
            miss.append(old[:80])
            continue
        if text.count(old) > 1:
            miss.append("AMBIGUOUS: " + old[:80])
            continue
        text = text.replace(old, new)
    open(REV, "w", encoding="utf-8").write(text)
    if miss:
        print("!! %s : %d pairs NOT applied:" % (label, len(miss)))
        for m in miss:
            print("     ", m)
    else:
        print("OK %s : applied %d pairs" % (label, len(pairs)))
