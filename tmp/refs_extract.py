from pypdf import PdfReader
p=r'E:\AgriCOnnect pdfs\AgriConnect_Project_Report.pdf'
r=PdfReader(p)
for i in range(29, len(r.pages)):
 print(f'\n--- PAGE {i+1} ---\n{(r.pages[i].extract_text() or "").strip()}')
