from copy import deepcopy
from docx import Document
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
from docx.table import Table
from pathlib import Path

SRC = Path(r'K:\AgriConnect_Project_Report_con.docx')
REF = Path(r'D:\AgriConnect_Real_Time\report_revision\AgriConnect_Project_Report_Revised.docx')
OUT = Path(r'D:\AgriConnect_Real_Time\report_revision\AgriConnect_Project_Report_con_Reorganized.docx')

doc = Document(SRC)
ref = Document(REF)
body = doc.element.body
p_nodes = {}
t_nodes = {}
pi = ti = 0
for node in list(body):
    if node.tag == qn('w:p'):
        p_nodes[pi] = node
        pi += 1
    elif node.tag == qn('w:tbl'):
        t_nodes[ti] = node
        ti += 1

# A paragraph clone keeps the report's existing typography and spacing.
def clone_text(source_node, text):
    node = deepcopy(source_node)
    ppr = node.find(qn('w:pPr'))
    for child in list(node):
        if child is not ppr:
            node.remove(child)
    run = node.add_r()
    source_run = next((r for r in source_node.findall(qn('w:r'))), None)
    if source_run is not None:
        rpr = source_run.find(qn('w:rPr'))
        if rpr is not None:
            run.append(deepcopy(rpr))
    t = run.add_t(text)
    if text[:1].isspace() or text[-1:].isspace():
        t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    return node

def set_text(node, text):
    p = Paragraph(node, doc)
    # Keep paragraph formatting; preserve first run formatting.
    first = next((r for r in node.findall(qn('w:r'))), None)
    rpr = deepcopy(first.find(qn('w:rPr'))) if first is not None and first.find(qn('w:rPr')) is not None else None
    p.text = text
    run = p.runs[0] if p.runs else p.add_run()
    if rpr is not None:
        run._r.insert(0, rpr)
    return node

def P(i, text=None):
    node = p_nodes[i]
    return set_text(node, text) if text is not None else node

def caption(text):
    return clone_text(p_nodes[573], text)

def heading(text):
    return clone_text(p_nodes[560], text)

def bodypara(text):
    return clone_text(p_nodes[561], text)

# Correct stale or combined headings and factual statements.
set_text(p_nodes[546], '9.5 Quantitative Forecast Results')
set_text(p_nodes[550], 'For each eligible crop–state series, candidate methods were compared using validation forecasts. The method with the lowest validation RMSE was selected for that series. Across 100 series, the selected methods were: 7-day moving average (36), ARIMA (28), persistence (25), linear drift (9), and weekly seasonal naive (2).')
set_text(p_nodes[565], 'Table 9.4: Overall seven-day forecast results')
set_text(p_nodes[566], 'The selected methods lowered macro-averaged MAPE by approximately 18.1% relative to the persistence baseline: (7.34 − 6.01) ÷ 7.34 × 100. This is a comparison of forecast error, not classification accuracy.')
set_text(p_nodes[571], '9.6 Literature Comparison and Discussion')
set_text(p_nodes[572], '9.6.1 Comparison with Literature')
set_text(p_nodes[573], 'Table 9.6: MAPE comparison for overlapping crops')
set_text(p_nodes[577], '9.6.2 Discussion')
set_text(p_nodes[588], 'Forecast accuracy was evaluated offline using chronological expanding-window validation. For each eligible crop–state series, candidate methods generated seven-day forecasts from earlier observations, and forecasts were compared with actual modal prices. The evaluation covered 100 series and 2,093 validation observations from CEDA data dated 1 January to 30 October 2025. Macro-averaged MAPE was 6.01%, compared with 7.34% for the persistence baseline. Because the same validation folds were used to select methods and calculate the summary, these results are exploratory rather than an independent final test.')
set_text(p_nodes[595], '9.4 Implementation Status and Remaining Work')
set_text(p_nodes[602], '')
set_text(p_nodes[603], '9.7 Project Stage and Funding')
set_text(p_nodes[604], 'The project has been self-funded to date; no external grant or sponsor is documented. AgriConnect remains an academic prototype. The offline historical forecast evaluation reported in this chapter is a research analysis and does not mean that a trained model has been deployed in the live app.')
set_text(p_nodes[605], '9.8 Limitations')
set_text(p_nodes[606], 'The market feed depends on external publication, API credentials, server configuration, and connectivity, so continuous updates are not guaranteed. The offline evaluation used district-aggregated CEDA price history through 30 October 2025 and excluded 53 series that did not meet the minimum data requirement. The same expanding validation folds were used for method selection and reporting, which may make the reported errors optimistic. These results do not measure the app’s live prediction service. Forecast uncertainty, market volatility, source coverage, and crop-specific sample sizes also limit interpretation. The active app forecast and offline research models are separate implementations.')
set_text(p_nodes[607], '9.9 Risks and Mitigation')
# Remove unsupported hard-coded page-number artifacts and the obsolete statement that no metrics were measured.
for i in (544, 558, 598, 609):
    set_text(p_nodes[i], '')

# Split the combined validation heading and prose into separate paragraphs.
combined = Paragraph(p_nodes[568], doc).text
parts = combined.split('\n', 1)
validation_evidence_text = parts[1].strip() if len(parts) > 1 else ''
validation_evidence_heading = heading('9.2.3 Validation Evidence and Reporting')
validation_evidence_body = bodypara(validation_evidence_text)

# Build clear subsection captions and insert the omitted reproducible test tables.
test_status_caption = caption('Table 9.1: Validation status based on implementation and supplied review evidence.')
test_matrix_heading = heading('9.2.2 Test Case Matrix')
test_matrix_caption = caption('Table 9.2: Reproducible test matrix. These cases are a plan; record actual results after execution.')
section_951 = heading('9.5.1 Dataset and Evaluation Method')
data_caption = caption('Table 9.3: Data and evaluation procedure')
section_952 = heading('9.5.2 Overall Forecast Results')
section_953 = heading('9.5.3 Crop-Level Forecast Results')
crop_caption = caption('Table 9.5: Crop-level MAPE compared with the persistence baseline')

# Paragraph and table nodes from the reference report are the missing validation evidence.
status_table = deepcopy(ref.tables[11]._tbl)
case_table = deepcopy(ref.tables[12]._tbl)

# Keep figure/image nodes with the prototype section, and pair each table with its caption.
ordered = [
    P(532), P(533), P(534), P(535), P(536),
    P(538), P(539), test_status_caption, status_table,
    P(560), P(561), P(562),
    test_matrix_heading, test_matrix_caption, case_table,
    validation_evidence_heading, validation_evidence_body,
    P(587, '9.2.4 Forecast Accuracy Validation'), P(588),
    P(589), P(590), P(591),
    P(592), P(593), P(594),
    P(595), P(596),
    P(546), section_951, data_caption, t_nodes[23], P(550),
    section_952, P(565), t_nodes[24], P(566),
    section_953, crop_caption, t_nodes[25], P(569),
    P(571), P(572), P(573), t_nodes[26], P(574), P(575), P(576),
    P(577), P(578), P(579), P(580),
    P(603), P(604), P(605), P(606), P(607), P(608),
]

# Replace only Chapter 9 body nodes; Chapter 8 and Chapter 10 onward remain in place.
start = p_nodes[532]
end = p_nodes[612]
all_nodes = list(body)
start_i = all_nodes.index(start)
end_i = all_nodes.index(end)
for node in all_nodes[start_i:end_i]:
    body.remove(node)
for offset, node in enumerate(ordered):
    end.addprevious(node)

# Update the manual Chapter 9 contents entry so it matches the new hierarchy. Page numbers are
# intentionally omitted here because Word must paginate the expanded tables after opening.
toc_text = (
    '9 RESULTS AND DISCUSSION\t[update page]\n'
    '9.1 Prototype Screens\n'
    '9.2 Testing and Validation\n'
    '9.2.1 Validation Strategy\n'
    '9.2.2 Test Case Matrix\n'
    '9.2.3 Validation Evidence and Reporting\n'
    '9.2.4 Forecast Accuracy Validation\n'
    '9.2.5 User, Security, and Operational Validation\n'
    '9.3 Usefulness, Interpretation, and Responsible Use\n'
    '9.4 Implementation Status and Remaining Work\n'
    '9.5 Quantitative Forecast Results\n'
    '9.5.1 Dataset and Evaluation Method\n'
    '9.5.2 Overall Forecast Results\n'
    '9.5.3 Crop-Level Forecast Results\n'
    '9.6 Literature Comparison and Discussion\n'
    '9.6.1 Comparison with Literature\n'
    '9.6.2 Discussion\n'
    '9.7 Project Stage and Funding\n'
    '9.8 Limitations\n'
    '9.9 Risks and Mitigation'
)
set_text(p_nodes[96], toc_text)

# Normalize metric table labels to ASCII-safe units and standardize the comparison caption.
for table_index in (24, 25):
    t = Table(t_nodes[table_index], doc)
    for row in t.rows:
        for cell in row.cells:
            if '₹/quintal' in cell.text:
                cell.text = cell.text.replace('₹/quintal', 'INR/quintal')

# Use safe ASCII for corrupt glyphs in the new forecast material.
for i in (550, 566, 569, 574, 575, 576, 578, 579, 580, 588, 606):
    text = Paragraph(p_nodes[i], doc).text
    text = text.replace('AgriConnect�s', "AgriConnect's").replace('crop�state', 'crop-state')
    text = text.replace('₹/quintal', 'INR/quintal').replace('−', '-')
    if text != Paragraph(p_nodes[i], doc).text:
        set_text(p_nodes[i], text)

# Add chapter/table captions as normal, readable report text and save a new copy.
doc.save(OUT)
print(OUT)
print('Chapter 9 node count:',len(ordered),'Tables:',len(doc.tables),'Paragraphs:',len(doc.paragraphs))



