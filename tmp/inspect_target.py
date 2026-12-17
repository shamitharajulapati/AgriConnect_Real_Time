from docx import Document
p = r"K:\AgriConnect_Project_Report_con.docx"
d = Document(p)
print("paragraphs", len(d.paragraphs), "tables", len(d.tables))
for i, x in enumerate(d.paragraphs):
    s = x.text.strip()
    if s and (x.style.name.startswith("Heading") or s.upper().startswith(("CHAPTER", "RESULTS AND DISCUSSION", "CONCLUSION", "REFERENCES", "APPENDIX"))):
        print(i, x.style.name, repr(s[:180]))
