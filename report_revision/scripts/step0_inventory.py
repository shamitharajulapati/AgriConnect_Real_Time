import fitz, os, re, json, sys

ROOT = r"D:\AgriConnect_Real_Time\report_revision"
OUT = os.path.join(ROOT, "output")
os.makedirs(OUT, exist_ok=True)

doc = fitz.open(os.path.join(ROOT, "AgriConnect_Project_Report_Final.pdf"))
print("PAGES:", doc.page_count)
print("METADATA:", json.dumps({k: v for k, v in doc.metadata.items() if v}, ensure_ascii=False))

sizes = {}
for i, page in enumerate(doc):
    r = page.rect
    key = (round(r.width), round(r.height))
    sizes.setdefault(key, []).append(i + 1)
print("PAGE SIZES (w,h) -> pages:")
for k, v in sizes.items():
    print("  ", k, "->", len(v), "pages; first:", v[:5], "last:", v[-3:])

# fonts
fonts = {}
for i, page in enumerate(doc):
    for f in page.get_fonts(full=True):
        # f: xref, ext, type, basefont, name, encoding, referencer
        base = f[3]
        fonts.setdefault(base, set()).add(i + 1)
print("FONTS:")
for k in sorted(fonts):
    pgs = sorted(fonts[k])
    print("  ", k, "pages:", len(pgs), "range:", pgs[0], "-", pgs[-1])

# images
img_rows = []
for i, page in enumerate(doc):
    for img in page.get_images(full=True):
        xref = img[0]
        img_rows.append((i + 1, xref, img[2], img[3]))
print("EMBEDDED IMAGE XREFS:", len(img_rows))
for row in img_rows:
    print("   page", row[0], "xref", row[1], "w", row[2], "h", row[3])

# figure captions
cap_re = re.compile(r"Figure\s+(\d+)\.(\d+)")
caps = []
for i, page in enumerate(doc):
    txt = page.get_text("text")
    for line in txt.splitlines():
        if cap_re.search(line):
            caps.append((i + 1, line.strip()))
print("FIGURE CAPTION LINES:", len(caps))
for c in caps:
    print("   p%-3d %s" % (c[0], c[1][:120]))

# Table captions
tab_re = re.compile(r"Table\s+(\d+)\.(\d+)")
tabs = []
for i, page in enumerate(doc):
    txt = page.get_text("text")
    for line in txt.splitlines():
        if tab_re.search(line):
            tabs.append((i + 1, line.strip()))
print("TABLE CAPTION LINES:", len(tabs))
for t in tabs:
    print("   p%-3d %s" % (t[0], t[1][:120]))

# dump per-page text layout
with open(os.path.join(OUT, "pdf_layout_text.txt"), "w", encoding="utf-8") as fh:
    for i, page in enumerate(doc):
        fh.write("\n===== PAGE %d =====\n" % (i + 1))
        fh.write(page.get_text("text"))
print("wrote pdf_layout_text.txt")
