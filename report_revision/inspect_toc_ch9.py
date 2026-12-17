from docx import Document
p=Document(r'K:\AgriConnect_Project_Report_con.docx')
for i in range(88,101):
 print('P',i,repr(p.paragraphs[i].text))
for i in range(532,613):
 if p.paragraphs[i].text.strip():
  print('P',i,repr(p.paragraphs[i].text[:400]))
