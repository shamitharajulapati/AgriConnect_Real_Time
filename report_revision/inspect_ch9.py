from docx import Document
from pathlib import Path
for path in [r'K:\AgriConnect_Project_Report_con.docx', r'D:\AgriConnect_Real_Time\report_revision\AgriConnect_Project_Report_Revised.docx']:
 d=Document(path)
 print('\nDOC',path)
 for i,p in enumerate(d.paragraphs):
  if (path.startswith('K:') and 525 <= i <= 615) or (path.startswith('D:') and 430 <= i <= 485):
   txt=p.text.replace('\n',' | ')
   if txt.strip(): print('P',i,repr(txt[:220]))
 print('TABLES',len(d.tables))
 for j,t in enumerate(d.tables):
  if (path.startswith('K:') and j>=22) or (path.startswith('D:') and j>=10):
   print('T',j,'rows',len(t.rows),'cols',len(t.columns),repr(' / '.join(c.text for c in t.rows[0].cells)[:240]))
