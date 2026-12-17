from docx import Document
from docx.oxml.ns import qn
import sys
sys.stdout.reconfigure(errors="replace")
d=Document(r"K:\AgriConnect_Project_Report_con.docx")
body=d.element.body
pidx=0; tidx=0; active=False
for el in body.iterchildren():
    if el.tag == qn("w:p"):
        p=d.paragraphs[pidx]; pidx+=1
        t=p.text.strip().replace(chr(10)," / ")
        if t.startswith("Chapter 9"): active=True
        if t.startswith("Chapter 10"): active=False
        if active and t: print(f"P{pidx-1:03d}: {p.style.name}: {t[:160]}")
    elif el.tag == qn("w:tbl"):
        t=d.tables[tidx]; tidx+=1
        if active:
            vals=[" | ".join(c.text.strip().replace(chr(10)," / ") for c in row.cells) for row in t.rows[:3]]
            print(f"T{tidx-1:02d}: {len(t.rows)}x{len(t.columns)}: "+ " // ".join(vals))
    else:
        if active: print("OTHER",el.tag.split("}")[-1])
