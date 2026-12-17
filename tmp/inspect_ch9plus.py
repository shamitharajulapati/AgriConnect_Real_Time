from docx import Document
import sys
sys.stdout.reconfigure(errors="replace")
d = Document(r"K:\AgriConnect_Project_Report_con.docx")
for i in range(532, len(d.paragraphs)):
    p=d.paragraphs[i]
    if p.text.strip():
        print(f"{i:03d} [{p.style.name}] {p.text.strip().replace(chr(10),' / ')[:240]}")
