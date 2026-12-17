from pypdf import PdfReader
p=r'E:\AgriCOnnect pdfs\AgriConnect_Project_Report.pdf'
r=PdfReader(p)
for i in range(20, len(r.pages)):
 t=(r.pages[i].extract_text() or '').strip()
 print(f'\n--- REPORT PAGE {i+1} ---\n{t[:3200]}')
