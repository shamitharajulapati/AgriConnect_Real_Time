from docx import Document
from pathlib import Path
p = Path(r"report_revision\AgriConnect_Chapter_9_Results_Updates.docx")
d = Document(p)
def clean(par):
    for run in par.runs:
        run.text = run.text.replace("\u2013", "-").replace("\u2014", "-").replace("\u2212", "-")
for par in d.paragraphs:
    clean(par)
for t in d.tables:
    for row in t.rows:
        for cell in row.cells:
            for par in cell.paragraphs:
                clean(par)
d.save(p)
d = Document(p)
print("paragraphs", len(d.paragraphs), "tables", len(d.tables), "shapes", [(len(t.rows),len(t.columns)) for t in d.tables])
print("bytes", p.stat().st_size)
print("captions", [x.text for x in d.paragraphs if x.text.startswith("Table 9.")])
print("headings", [x.text for x in d.paragraphs if x.style.name.startswith("Heading")])
assert len(d.tables) == 5
assert all(any(x.text.startswith(f"Table 9.{i}:") for x in d.paragraphs) for i in [3,4,5,6,7])

