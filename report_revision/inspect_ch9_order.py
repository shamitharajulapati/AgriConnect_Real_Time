from docx import Document
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
from docx.table import Table
paths=[r'K:\AgriConnect_Project_Report_con.docx',r'D:\AgriConnect_Real_Time\report_revision\AgriConnect_Project_Report_Revised.docx']
for path in paths:
 d=Document(path); pi=ti=0
 print('\n',path)
 for n,node in enumerate(d.element.body):
  if node.tag==qn('w:p'):
   i=pi;pi+=1;p=Paragraph(node,d);txt=p.text.strip().replace('\n','|')
   if path.startswith('K:') and 532<=i<=612: print(n,'P',i,repr(txt[:150]))
   if path.startswith('D:') and 439<=i<=474: print(n,'P',i,repr(txt[:120]))
  elif node.tag==qn('w:tbl'):
   i=ti;ti+=1;t=Table(node,d)
   if path.startswith('K:') and i>=23: print(n,'T',i,len(t.rows),len(t.columns),repr(t.cell(0,0).text))
   if path.startswith('D:') and i in [11,12]: print(n,'T',i,len(t.rows),len(t.columns),repr(t.cell(0,0).text))
d=Document(paths[1])
for ix in (11,12):
 print('\nSOURCE TABLE',ix)
 for row in d.tables[ix].rows: print([c.text for c in row.cells])
