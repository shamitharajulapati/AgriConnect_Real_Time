from docx import Document
import sys
sys.stdout.reconfigure(errors='replace')
d=Document(r'K:\AgriConnect_Project_Report_con.docx')
for i in range(88,106):
 p=d.paragraphs[i]
 print(i,repr(p.text))
