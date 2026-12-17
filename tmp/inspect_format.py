from docx import Document
d=Document(r"K:\AgriConnect_Project_Report_con.docx")
for i in [532,533,538,546,560,571,577,587,589,592,595,601,603,605,607,612,613,619,621,622,630,649,654,688]:
 p=d.paragraphs[i]
 fmt=[]
 for r in p.runs:
  fmt.append((r.text[:40],r.bold,r.italic,r.font.name,r.font.size.pt if r.font.size else None,r.font.all_caps,r.font.color.rgb if r.font.color and r.font.color.type else None))
 pf=p.paragraph_format
 print(i,repr(p.text[:80]),'align',p.alignment,'before',pf.space_before.pt if pf.space_before else None,'after',pf.space_after.pt if pf.space_after else None,'keep',pf.keep_with_next,'runs',fmt)
