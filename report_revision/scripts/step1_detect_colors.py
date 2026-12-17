import fitz, os, collections
ROOT = r"D:\AgriConnect_Real_Time\report_revision"

def scan(name, npages=None):
    doc = fitz.open(os.path.join(ROOT, name))
    cols = collections.Counter()
    for pno in range(doc.page_count if npages is None else min(npages, doc.page_count)):
        for d in doc[pno].get_drawings():
            f = d.get("fill")
            if f:
                cols[tuple(round(c * 255) for c in f)] += 1
    print("=" * 60)
    print(name)
    for c, n in cols.most_common(25):
        print("  RGB", c, "count", n)

scan("AgriConnect_Project_Report_Final_AI.pdf")
scan("AgriConnect_Project_Report_Final_PLAG.pdf")
