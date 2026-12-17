from docx import Document
p=r'D:\AgriConnect_Real_Time\report_revision\AgriConnect_Project_Report_con_Reorganized.docx'
d=Document(p)
for i,x in enumerate(d.paragraphs):
 t=x.text.strip()
 if i>=640 and t: print(i,repr(t))
