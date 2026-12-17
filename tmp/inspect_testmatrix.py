from docx import Document
import sys
sys.stdout.reconfigure(errors="replace")
d=Document(r"D:\AgriConnect_Real_Time\report_revision\AgriConnect_Project_Report_Revised.docx")
for i,p in enumerate(d.paragraphs):
 if 435 <= i <= 475 and p.text.strip(): print(i,repr(p.text[:220]))
print("TABLES")
for ti,t in enumerate(d.tables):
 if 9 <= ti <= 14:
  print("T",ti,len(t.rows),len(t.columns),[" | ".join(c.text.strip()[:100] for c in row.cells) for row in t.rows[:3]])
