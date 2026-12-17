from docx import Document
from pathlib import Path
from zipfile import ZipFile
p=Path(r'D:\AgriConnect_Real_Time\report_revision\AgriConnect_Project_Report_con_Reorganized.docx')
d=Document(p)
print('Exists/size:',p.exists(),p.stat().st_size)
print('Sections:',[x.text.strip() for x in d.paragraphs if x.text.strip().startswith(('Chapter 9','9.1 ','9.2 ','9.2.1','9.2.2','9.2.3','9.2.4','9.2.5','9.3 ','9.4 ','9.5 ','9.5.1','9.5.2','9.5.3','9.6 ','9.6.1','9.6.2','9.7 ','9.8 ','9.9 ','Chapter 10'))])
for ix in (26,27,28):
 print('\nTABLE',ix)
 for row in d.tables[ix].rows: print(' | '.join(c.text for c in row.cells))
with ZipFile(p) as z:
 print('Media files:',sum(1 for n in z.namelist() if n.startswith('word/media/')))
print('TOC chapter 9:',d.paragraphs[96].text[:500])
