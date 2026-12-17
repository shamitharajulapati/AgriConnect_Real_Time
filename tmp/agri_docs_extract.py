from pypdf import PdfReader
from pathlib import Path
base = Path(r'E:\AgriCOnnect pdfs')
files = ['AgriConnect_Implementation_Process.pdf', 'AgriConnect_Project_Guide.pdf', 'AgriConnect_Project_Report.pdf', 'AgriConnect_Workbook_Filled_Final_.pdf']
for name in files:
    reader = PdfReader(str(base / name))
    print(f'\n### {name} | {len(reader.pages)} pages')
    for i, page in enumerate(reader.pages):
        text = (page.extract_text() or '').strip()
        if text:
            print(f'\n--- PAGE {i+1} ---\n{text[:5000]}')
