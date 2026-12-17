from docx import Document
import sys
sys.stdout.reconfigure(errors="replace")
d=Document(r"K:\AgriConnect_Project_Report_con.docx")
for i,p in enumerate(d.paragraphs[:113]):
 s=p.text.strip()
 if any(k in s for k in ["9.","10.","REFERENCES","APPENDICES","CONTENTS","Table"]): print(i,repr(s[:220]))
