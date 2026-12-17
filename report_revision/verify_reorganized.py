from docx import Document
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
from docx.table import Table
p=r'D:\AgriConnect_Real_Time\report_revision\AgriConnect_Project_Report_con_Reorganized.docx'
d=Document(p)
pi=ti=0
print('TABLES',len(d.tables),'PARAGRAPHS',len(d.paragraphs))
for node in d.element.body:
 if node.tag==qn('w:p'):
  txt=Paragraph(node,d).text.strip().replace('\n',' | ')
  if txt.startswith(('Chapter 9','9.')) or txt.startswith('Table 9.') or txt.startswith('Figure 9.'):
   print('P',pi,txt[:180])
  pi+=1
 elif node.tag==qn('w:tbl'):
  t=Table(node,d); print('T',ti,len(t.rows),'x',len(t.columns),repr(t.cell(0,0).text),'->',repr(t.cell(1,0).text if len(t.rows)>1 else ''))
  ti+=1
