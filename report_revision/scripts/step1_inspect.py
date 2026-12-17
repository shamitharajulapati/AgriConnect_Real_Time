import fitz, os, collections
ROOT = r"D:\AgriConnect_Real_Time\report_revision"
for name in ["AgriConnect_Project_Report_Final_AI.pdf", "AgriConnect_Project_Report_Final_PLAG.pdf"]:
    doc = fitz.open(os.path.join(ROOT, name))
    print("=" * 70)
    print(name, "pages:", doc.page_count, "size:", doc[0].rect)
    # count fill colors on first few pages
    for pno in range(min(3, doc.page_count)):
        page = doc[pno]
        cols = collections.Counter()
        for d in page.get_drawings():
            if d.get("fill"):
                cols[tuple(round(c, 2) for c in d["fill"])] += 1
        print("  page", pno + 1, "fill colors:", cols.most_common(8))
    # sample text of page 1 and a middle page
    for pno in [0, doc.page_count // 2]:
        print("  --- page", pno + 1, "text head ---")
        print("   " + doc[pno].get_text("text")[:400].replace("\n", " | "))
