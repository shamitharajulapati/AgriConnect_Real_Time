from docx import Document
import sys
sys.stdout.reconfigure(errors="replace")
d=Document(r"K:\AgriConnect_Project_Report_con.docx")
for i,p in enumerate(d.paragraphs[:113]):
 s=p.text.strip()
 if any(x in s.lower() for x in ["list of table","list of figure","table 9.","figure 9.","test case matrix"]): print(i,repr(s[:500]))
