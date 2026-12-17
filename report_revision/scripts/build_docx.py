import os, re, csv
from docx import Document
from docx.shared import Pt, Cm, Mm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_BREAK, WD_TAB_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from PIL import Image

ROOT = r"D:\AgriConnect_Real_Time\report_revision"
MD = os.path.join(ROOT, "agriconnect_project_report_revised.md")
OUT = os.path.join(ROOT, "AgriConnect_Project_Report_Revised.docx")
FIGDIR = os.path.join(ROOT, "figures")
ASSETS = r"D:\AgriConnect_Real_Time\report-assets\AgriConnect_Project_Report_LaTeX\figures"

BODY_W = 16.0  # cm
FIG_WIDTH_MM = {
    "7.1": 55.0, "7.2": 85.0, "7.3": 149.0,
    "8.1": 151.0, "8.2": 158.0, "8.3": 130.0,
    "8.4": 65.0, "8.5": 160.0, "8.6": 160.0,
    "9.1": 160.0, "B.1": 141.0, "C.1": 136.0,
}
FIG_FILE = {
    "7.1": "fig_7_1.png", "7.2": "fig_7_2.png", "7.3": "fig_7_3.png",
    "8.1": "fig_8_1.png", "8.2": "fig_8_2.png", "8.3": "fig_8_3.png",
    "8.4": "fig_8_4.png", "8.5": "fig_8_5.png", "8.6": "fig_8_6.png",
    "9.1": "fig_9_1.png", "B.1": "fig_B_1.png", "C.1": "fig_C_1.png",
}
FIG_CAPTION = {
    "7.1": "Representative farmer workflow through AgriConnect modules.",
    "7.2": "Market-price request sequence. Forecast calculations additionally call the configured Flask service.",
    "7.3": "Feature behavior when data is present or unavailable.",
    "8.1": "AgriConnect components and principal data paths. External sync requires server configuration.",
    "8.2": "Simple market-data synchronization flow.",
    "8.3": "Simple active price-estimation flow.",
    "8.4": "Simple weighted crop-suitability flow.",
    "8.5": "Simple Profit Advisor rule flow.",
    "8.6": "Simple alert-threshold evaluation flow.",
    "9.1": "Dashboard, market-price, and price-estimation screens from the project materials.",
    "A.1": "Space reserved for the genuine AgriConnect report similarity result.",
    "B.1": "AgriConnect project team with the client.",
    "C.1": "Certificate of Satisfaction issued by the client for the AgriConnect EPICS project.",
}

# ---------- low-level helpers ----------

def set_run_font(run, name="Times New Roman", size=None, bold=None, italic=None, color=None):
    run.font.name = name
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts'); rPr.append(rFonts)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rFonts.set(qn(a), name)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color is not None:
        run.font.color.rgb = color


def add_field(par, instr, result='', size=12):
    r = par.add_run()
    fld = OxmlElement('w:fldChar'); fld.set(qn('w:fldCharType'), 'begin'); r._r.append(fld)
    r2 = par.add_run()
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = instr; r2._r.append(it)
    r3 = par.add_run()
    sep = OxmlElement('w:fldChar'); sep.set(qn('w:fldCharType'), 'separate'); r3._r.append(sep)
    r4 = par.add_run(result)
    r5 = par.add_run()
    end = OxmlElement('w:fldChar'); end.set(qn('w:fldCharType'), 'end'); r5._r.append(end)
    for rr in (r, r2, r3, r4, r5):
        set_run_font(rr, size=size)


def add_tc(par, text, level):
    # TC fields are non-printing; they supply exact TOC wording.
    add_field(par, ' TC "%s" \\l %d ' % (text.replace('"', "'"), level), '', size=1)


def add_toc(par):
    add_field(par, r' TOC \f C \h \z ', 'Table of contents will appear when fields are updated.', size=12)


def add_bookmark(par, name, bid):
    start = OxmlElement('w:bookmarkStart'); start.set(qn('w:id'), str(bid)); start.set(qn('w:name'), name)
    end = OxmlElement('w:bookmarkEnd'); end.set(qn('w:id'), str(bid))
    par._p.insert(0, start)
    par._p.append(end)


def set_pgnum(section, fmt, start):
    sectPr = section._sectPr
    pg = sectPr.find(qn('w:pgNumType'))
    if pg is None:
        pg = OxmlElement('w:pgNumType'); sectPr.append(pg)
    pg.set(qn('w:fmt'), fmt)
    pg.set(qn('w:start'), str(start))


def clear_footer(section):
    section.footer.is_linked_to_previous = False
    for p in list(section.footer.paragraphs):
        p._element.getparent().remove(p._element)


def add_page_footer(section, size=11):
    clear_footer(section)
    p = section.footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    add_field(p, ' PAGE ', '1', size=size)


def set_cell_margins(cell, top=30, bottom=30, left=70, right=70):
    tcPr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement('w:tcMar')
    for side, val in (('top', top), ('bottom', bottom), ('start', left), ('end', right),
                      ('left', left), ('right', right)):
        el = OxmlElement('w:' + side); el.set(qn('w:w'), str(val)); el.set(qn('w:type'), 'dxa')
        mar.append(el)
    tcPr.append(mar)


def set_table_borders(table, top_sz=12, bottom_sz=12, header_sz=6, inside_h=False):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    def b(tag, sz, color='000000', val='single'):
        el = OxmlElement('w:' + tag)
        el.set(qn('w:val'), val); el.set(qn('w:sz'), str(sz)); el.set(qn('w:space'), '0'); el.set(qn('w:color'), color)
        borders.append(el)
    b('top', top_sz)
    b('left', 0, val='nil')
    b('bottom', bottom_sz)
    b('right', 0, val='nil')
    b('insideH', header_sz if inside_h else 0, val=('single' if inside_h else 'nil'))
    b('insideV', 0, val='nil')
    tblPr.append(borders)


def set_header_bottom_border(row):
    for cell in row.cells:
        tcPr = cell._tc.get_or_add_tcPr()
        borders = OxmlElement('w:tcBorders')
        el = OxmlElement('w:bottom'); el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), '6')
        el.set(qn('w:space'), '0'); el.set(qn('w:color'), '000000')
        borders.append(el)
        tcPr.append(borders)


def set_row_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement('w:cantSplit'); trPr.append(el)


def set_repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement('w:tblHeader'); trPr.append(el)


def set_cell_width(cell, cm):
    tcPr = cell._tc.get_or_add_tcPr()
    tcW = tcPr.find(qn('w:tcW'))
    if tcW is None:
        tcW = OxmlElement('w:tcW'); tcPr.append(tcW)
    tcW.set(qn('w:w'), str(int(cm * 567)))
    tcW.set(qn('w:type'), 'dxa')


def set_col_widths(table, widths_cm):
    table.autofit = False
    tblPr = table._tbl.tblPr
    tblW = tblPr.find(qn('w:tblW'))
    if tblW is None:
        tblW = OxmlElement('w:tblW'); tblPr.append(tblW)
    tblW.set(qn('w:w'), str(int(sum(widths_cm) * 567))); tblW.set(qn('w:type'), 'dxa')
    grid = table._tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn('w:gridCol'))):
        gc.set(qn('w:w'), str(int(widths_cm[i] * 567)))
    for row in table.rows:
        for i, cell in enumerate(row.cells):
            set_cell_width(cell, widths_cm[i])


def cell_text(cell):
    return "".join(p.text for p in cell.paragraphs)

# ---------- rich text / math ----------

def _math_parts(expr):
    """Return list of (text, kind) where kind is normal/italic/sub/sup."""
    expr = expr.strip().strip('$')
    expr = expr.replace('\\left', '').replace('\\right', '')
    expr = expr.replace('\\,', ' ').replace('\\;', ' ').replace('\\ ', ' ')
    expr = expr.replace('\\!', '')
    expr = expr.replace('\\rightarrow', '→').replace('\\to', '→')
    expr = expr.replace('\\times', '×').replace('\\cdot', '·')
    expr = expr.replace('\\pm', '±').replace('\\le', '≤').replace('\\ge', '≥')
    expr = expr.replace('\\%', '%')
    out = []
    i = 0
    def flush_text(t):
        # split plain text into italic letters and upright others
        buf = ''
        kind = None
        for ch in t:
            k = 'italic' if (ch.isalpha() and ord(ch) < 128) else 'normal'
            if kind is None:
                kind = k
            if k != kind:
                out.append((buf, kind)); buf = ''; kind = k
            buf += ch
        if buf:
            out.append((buf, kind))

    while i < len(expr):
        if expr.startswith('\\text{', i):
            j = expr.index('}', i + 6)
            out.append((expr[i + 6:j].replace('-', '-'), 'normal'))
            i = j + 1
        elif expr.startswith('\\hat{', i):
            j = expr.index('}', i + 5)
            out.append((expr[i + 5:j] + '\u0302', 'italic'))
            i = j + 1
        elif expr.startswith('\\frac{', i):
            # find balanced braces
            def group(pos):
                assert expr[pos] == '{'
                depth = 0
                for k in range(pos, len(expr)):
                    if expr[k] == '{': depth += 1
                    elif expr[k] == '}':
                        depth -= 1
                        if depth == 0:
                            return expr[pos + 1:k], k + 1
                raise ValueError('unbalanced frac')
            a, p = group(i + 5)
            b, p2 = group(p)
            # render as (a)/(b) with nested parsing
            out.append(('(', 'normal'))
            out.extend(_math_parts(a))
            out.append((')/(', 'normal'))
            out.extend(_math_parts(b))
            out.append((')', 'normal'))
            i = p2
        elif expr[i] == '_' and i + 1 < len(expr):
            i += 1
            if expr[i] == '{':
                j = expr.index('}', i)
                out.append((expr[i + 1:j], 'sub')); i = j + 1
            else:
                out.append((expr[i], 'sub')); i += 1
        elif expr[i] == '^' and i + 1 < len(expr):
            i += 1
            if expr[i] == '{':
                j = expr.index('}', i)
                out.append((expr[i + 1:j], 'sup')); i = j + 1
            else:
                out.append((expr[i], 'sup')); i += 1
        elif expr[i] == '{':
            j = expr.index('}', i)
            flush_text(expr[i + 1:j]); i = j + 1
        elif expr[i] == '}':
            i += 1
        else:
            # accumulate until next special
            j = i
            while j < len(expr) and expr[j] not in '\\_^{}':
                j += 1
            if j == i:
                out.append((expr[i], 'normal')); i += 1
            else:
                flush_text(expr[i:j]); i = j
    return out


def add_math(par, expr, size=12):
    for text, kind in _math_parts(expr):
        r = par.add_run(text)
        set_run_font(r, size=size, italic=(kind in ('italic', 'sub', 'sup')))
        if kind == 'sub':
            r.font.subscript = True
        elif kind == 'sup':
            r.font.superscript = True


TOKEN_RE = re.compile(r'(\*\*.+?\*\*|\*[^*]+?\*|\$[^$]+\$)')


def add_rich(par, text, size=12, bold=False, italic=False):
    for tok in TOKEN_RE.split(text):
        if not tok:
            continue
        if tok.startswith('**') and tok.endswith('**') and len(tok) > 4:
            r = par.add_run(tok[2:-2]); set_run_font(r, size=size, bold=True, italic=italic)
        elif tok.startswith('*') and tok.endswith('*') and len(tok) > 2:
            r = par.add_run(tok[1:-1]); set_run_font(r, size=size, bold=bold, italic=True)
        elif tok.startswith('$') and tok.endswith('$') and len(tok) > 2:
            add_math(par, tok, size=size)
        else:
            r = par.add_run(tok); set_run_font(r, size=size, bold=bold, italic=italic)

# ---------- styles ----------

def setup_styles(doc):
    st = doc.styles
    normal = st['Normal']
    normal.font.name = 'Times New Roman'
    normal.font.size = Pt(12)
    rPr = normal.element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts'); rPr.append(rFonts)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rFonts.set(qn(a), 'Times New Roman')
    pf = normal.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(3)
    pf.line_spacing = Pt(14.5)
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # Body
    s = st.add_style('BodyText2', 1)
    s.base_style = normal
    s.font.name = 'Times New Roman'; s.font.size = Pt(12)
    s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    s.paragraph_format.first_line_indent = Pt(15)
    s.paragraph_format.space_after = Pt(3)
    s.paragraph_format.line_spacing = Pt(14.5)

    s = st.add_style('ChapterLabel', 1)
    s.base_style = normal
    s.font.bold = True; s.font.size = Pt(12)
    s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    s.paragraph_format.space_before = Pt(0); s.paragraph_format.space_after = Pt(2)
    s.paragraph_format.line_spacing = Pt(14.5)

    # Headings (used for TOC outline + direct formatting)
    for name, size, before, after in (('Heading 1', 17.2, 0, 14), ('Heading 2', 17.2, 20, 8), ('Heading 3', 14.3, 16, 6), ('Heading 4', 12, 12, 4)):
        s = st[name]
        s.font.name = 'Times New Roman'; s.font.size = Pt(size); s.font.bold = True
        s.font.color.rgb = RGBColor(0, 0, 0)
        s.paragraph_format.space_before = Pt(before)
        s.paragraph_format.space_after = Pt(after)
        s.paragraph_format.line_spacing = Pt(max(14.5, size + 3))
        s.paragraph_format.keep_with_next = True
        s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        # remove inherited blue/italic from template
        rPr = s.element.get_or_add_rPr()
        rf = rPr.find(qn('w:rFonts'))
        if rf is None:
            rf = OxmlElement('w:rFonts'); rPr.append(rf)
        for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
            rf.set(qn(a), 'Times New Roman')

    s = st.add_style('Caption2', 1)
    s.base_style = normal
    s.font.size = Pt(10); s.font.italic = False
    s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    s.paragraph_format.first_line_indent = Pt(0)
    s.paragraph_format.space_before = Pt(3); s.paragraph_format.space_after = Pt(10)
    s.paragraph_format.line_spacing = Pt(12)

    s = st.add_style('TableText2', 1)
    s.base_style = normal
    s.font.size = Pt(9.5)
    s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    s.paragraph_format.first_line_indent = Pt(0)
    s.paragraph_format.space_before = Pt(0); s.paragraph_format.space_after = Pt(0)
    s.paragraph_format.line_spacing = Pt(11.5)

    s = st.add_style('TOCHeading', 1)
    s.base_style = normal
    s.font.size = Pt(16); s.font.bold = True
    s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    s.paragraph_format.space_after = Pt(12)

    for nm, ind in (('TOC 1', 0.0), ('TOC 2', 0.55), ('TOC 3', 1.1), ('TOC 4', 1.65)):
        try:
            s = st[nm]
        except KeyError:
            s = st.add_style(nm, 1)
            s.base_style = normal
        s.font.name = 'Times New Roman'; s.font.size = Pt(12)
        s.paragraph_format.space_before = Pt(0); s.paragraph_format.space_after = Pt(2)
        s.paragraph_format.left_indent = Cm(ind)
        s.paragraph_format.line_spacing = Pt(14)


def setup_page(doc):
    sec = doc.sections[0]
    sec.page_width = Mm(210); sec.page_height = Mm(297)
    sec.top_margin = Mm(25); sec.bottom_margin = Mm(25)
    sec.left_margin = Mm(25); sec.right_margin = Mm(25)
    sec.header_distance = Mm(12); sec.footer_distance = Mm(12)

# ---------- front matter ----------

def cover(doc):
    def cov(text, size, bold=False, before=0.0, after=0.0):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Pt(0)
        p.paragraph_format.space_before = Pt(before)
        p.paragraph_format.space_after = Pt(after)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(text)
        set_run_font(r, size=size, bold=bold)
        return p

    # Vertical gaps below reproduce the original LaTeX title page (25 mm margins).
    cov('AgriConnect: Real-Time Market Intelligence and Direct Market Access System for Farmers', 17.2, True, before=46)
    cov('EPICS report submitted in partial fulfilment of the requirements for the\nAward of the Degree of', 10.9, before=26.6)
    cov('BACHELOR OF TECHNOLOGY', 14.4, True, before=20.8)
    cov('In', 12, before=8.5)
    cov('COMPUTER SCIENCE AND ENGINEERING', 14.4, True, before=7.8)
    cov('by', 12, before=17)

    t = doc.add_table(rows=3, cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    names = [('Rajulapati Shamitha', '24EU04178'),
             ('Veeramachineni Venkata Navya Sree', '24EU04192'),
             ('Dasari Sri Himaja', '24EU04143')]
    for i, (nm, sid) in enumerate(names):
        c0, c1 = t.rows[i].cells
        c0.width = Cm(10.0); c1.width = Cm(3.2)
        for c in (c0, c1):
            c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.LEFT
            c.paragraphs[0].paragraph_format.space_before = Pt(11.3 if i == 0 else 0)
            c.paragraphs[0].paragraph_format.space_after = Pt(0)
            c.paragraphs[0].paragraph_format.line_spacing = Pt(17.2)
        r = c0.paragraphs[0].add_run(nm); set_run_font(r, size=12, bold=True)
        c1.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r = c1.paragraphs[0].add_run(sid); set_run_font(r, size=12, bold=True)
    set_col_widths(t, [10.0, 3.2])

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(20.3); p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(); r.add_picture(os.path.join(ASSETS, 'sahe_logo.png'), height=Mm(29))

    cov('Under the Guidance of', 12, before=25.3)
    cov('Dr. Ghousia Anjum Shaik', 14.4, True, before=10.8)
    cov('Assistant Professor, Department of Computer Science and Engineering', 12, before=2.8)
    cov('DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING', 10.9, True, before=20.4)
    cov('VELAGAPUDI RAMAKRISHNA SIDDHARTHA SCHOOL OF ENGINEERING', 10.9, True, before=0)
    cov('SIDDHARTHA ACADEMY OF HIGHER EDUCATION', 10.9, True, before=1)
    cov('(Deemed to be a University)\nVijayawada, Andhra Pradesh', 10.9, before=4.2)
    cov('November 2026', 12, before=10.8)
    cov('EPICS Course Code: 23CS5554', 12, before=9.3)
    cov('Academic Year 2026-27', 12, before=3.7)
    cov('Project funding to date: Self-funded', 12, before=3.6)


def front_heading(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(14)
    r = p.add_run(text); set_run_font(r, size=17.2, bold=True)


def front_para(doc, text, size=12, after=6):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.space_after = Pt(after)
    add_rich(p, text, size=size)


def signature_table(doc, left_lines, right_lines, gap_after=Pt(9)):
    t = doc.add_table(rows=3, cols=2)
    t.autofit = False
    for i in range(3):
        c0, c1 = t.rows[i].cells
        c0.width = Cm(8.0); c1.width = Cm(8.0)
        c0.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.LEFT
        c1.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for c in (c0, c1):
            pf = c.paragraphs[0].paragraph_format
            pf.space_before = Pt(0)
            pf.space_after = Pt(26 if i < 2 else 0)
            pf.line_spacing = Pt(14.4)
        r = c0.paragraphs[0].add_run(left_lines[i] if i < len(left_lines) else '')
        set_run_font(r, size=12)
        r = c1.paragraphs[0].add_run(right_lines[i] if i < len(right_lines) else '')
        set_run_font(r, size=12)
    set_col_widths(t, [8.0, 8.0])
    return t


def certificate(doc):
    def cp(text, size, bold=False, before=0.0, after=0.0):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Pt(0)
        p.paragraph_format.space_before = Pt(before)
        p.paragraph_format.space_after = Pt(after)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(text); set_run_font(r, size=size, bold=bold)
        return p

    cp('SIDDHARTHA ACADEMY OF HIGHER EDUCATION', 14.4, True)
    cp('VELAGAPUDI RAMAKRISHNA SIDDHARTHA\nSCHOOL OF ENGINEERING', 14.4, True)
    cp('(Deemed to be a University)', 10.9)
    cp('Department of Computer Science and Engineering', 12, True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(26); p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(); r.add_picture(os.path.join(ASSETS, 'sahe_logo.png'), height=Mm(28))

    cp('CERTIFICATE', 17.2, True, before=21.2)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.space_before = Pt(32); p.paragraph_format.space_after = Pt(0)
    add_rich(p, 'This is to certify that the EPICS report entitled **"AgriConnect: Real-Time Market Intelligence and Direct Market Access System for Farmers"** is submitted by the following students as a record of their project work:', size=12)

    t = doc.add_table(rows=3, cols=2); t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
    for i, (nm, sid) in enumerate([('Rajulapati Shamitha', '24EU04178'), ('Veeramachineni Venkata Navya Sree', '24EU04192'), ('Dasari Sri Himaja', '24EU04143')]):
        c0, c1 = t.rows[i].cells
        c0.paragraphs[0].add_run(nm).bold = True
        c1.paragraphs[0].add_run(sid).bold = True
        c1.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for c in (c0, c1):
            c.paragraphs[0].paragraph_format.space_before = Pt(18 if i == 0 else 0)
            c.paragraphs[0].paragraph_format.space_after = Pt(0)
            c.paragraphs[0].paragraph_format.line_spacing = Pt(20.1)
            set_run_font(c.paragraphs[0].runs[0], size=12)
    set_col_widths(t, [9.5, 3.5])

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(0)
    add_rich(p, 'The project work was carried out in partial fulfilment of the requirements for the award of the Bachelor of Technology degree in Computer Science and Engineering at Siddhartha Academy of Higher Education during the academic year 2026-27, under the guidance of Dr. Ghousia Anjum Shaik, Assistant Professor, Department of Computer Science and Engineering.', size=12)

    t = doc.add_table(rows=3, cols=2); t.autofit = False
    data = [('Dr. Ghousia Anjum Shaik', 'Head of the Department'),
            ('Assistant Professor & Guide', 'Professor & HOD, CSE'),
            ('Signature', 'Signature')]
    for i, (a, b) in enumerate(data):
        c0, c1 = t.rows[i].cells
        c0.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        c1.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        c0.paragraphs[0].add_run(a); c1.paragraphs[0].add_run(b)
        for c in (c0, c1):
            c.paragraphs[0].paragraph_format.space_before = Pt(70.1 if i == 0 else (45 if i == 2 else 0))
            c.paragraphs[0].paragraph_format.space_after = Pt(0)
            c.paragraphs[0].paragraph_format.line_spacing = Pt(20.1)
            set_run_font(c.paragraphs[0].runs[0], size=12)
    set_col_widths(t, [8.0, 8.0])

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(54)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.tab_stops.add_tab_stop(Cm(16.0), WD_TAB_ALIGNMENT.RIGHT)
    r = p.add_run('Place: Vijayawada'); set_run_font(r, size=12)
    r = p.add_run('\tDate: ____________________'); set_run_font(r, size=12)


def declaration(doc):
    front_heading(doc, 'DECLARATION')
    front_para(doc, 'We hereby declare that the EPICS report entitled **"AgriConnect: Real-Time Market Intelligence and Direct Market Access System for Farmers"** is a record of the project work carried out by us as part of the Bachelor of Technology programme in Computer Science and Engineering at Siddhartha Academy of Higher Education. The work presented in this report was completed by our team under the guidance of Dr. Ghousia Anjum Shaik, Assistant Professor, Department of Computer Science and Engineering.')
    front_para(doc, 'We have acknowledged the research papers, public data resources, software documentation, and other materials used in preparing this report. The implementation status and results are described to the best of our knowledge. We have not represented unmeasured forecast accuracy, guaranteed farm profit, or continuous live-data availability as established outcomes.')
    p = doc.add_paragraph(); p.paragraph_format.space_before = Mm(17); p.paragraph_format.space_after = Pt(0)
    signature_table(doc, ['Place: Vijayawada', 'Date: ____________________', ''],
                    ['Rajulapati Shamitha (24EU04178)', 'Veeramachineni Venkata Navya Sree (24EU04192)', 'Dasari Sri Himaja (24EU04143)'])


def acknowledgement(doc):
    front_heading(doc, 'ACKNOWLEDGEMENT')
    front_para(doc, 'We express our sincere gratitude to our guide, **Dr. Ghousia Anjum Shaik**, Assistant Professor, Department of Computer Science and Engineering, for her guidance, encouragement, and constructive feedback throughout the AgriConnect project.')
    front_para(doc, 'We thank Siddhartha Academy of Higher Education, Velagapudi Ramakrishna Siddhartha School of Engineering, and the Department of Computer Science and Engineering for providing the academic environment and resources required to carry out this EPICS work.')
    front_para(doc, 'We are grateful to the farmers and agricultural stakeholders who shared their information needs during the exploratory project work. Their perspectives helped us focus the application on market-price access, crop planning, and farmer-oriented decision support. We also acknowledge the authors of the twelve research papers reviewed in EPICS Review 2, the maintainers of the Agmarknet open-data resource, and the teams who provide the software frameworks and documentation used in this project.')
    front_para(doc, 'Finally, we thank our teammates for their cooperation in planning, implementation, integration, and preparation of this report. The project has been self-funded by the team to date.')
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(0)
    signature_table(doc, ['Place: Vijayawada', 'Date: ____________________', ''],
                    ['Rajulapati Shamitha (24EU04178)', 'Veeramachineni Venkata Navya Sree (24EU04192)', 'Dasari Sri Himaja (24EU04143)'])


def abstract(doc, paras, keywords):
    front_heading(doc, 'ABSTRACT')
    for t in paras:
        front_para(doc, t)
    p = doc.add_paragraph(); p.paragraph_format.first_line_indent = Pt(0)
    r = p.add_run('Keywords: '); set_run_font(r, size=12, bold=True)
    add_rich(p, keywords, size=12)


def contents(doc):
    p = doc.add_paragraph(style='TOCHeading')
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run('Contents'); set_run_font(r, size=17.2, bold=True)
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Pt(0)
    add_toc(p)

# ---------- body ----------

def para(doc, text, indent=True, size=12, after=3, keep=False):
    p = doc.add_paragraph(style='BodyText2')
    p.paragraph_format.first_line_indent = Pt(15) if indent else Pt(0)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.keep_with_next = keep
    add_rich(p, text, size=size)
    return p


def bullet(doc, text, level=0):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.75 + 0.65 * level)
    p.paragraph_format.first_line_indent = Cm(-0.55)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = Pt(14.5)
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    mark = '•' if level == 0 else '–'
    r = p.add_run(mark + '\t'); set_run_font(r, size=11)
    add_rich(p, text, size=12)
    # tab stop at hanging position
    pPr = p._p.get_or_add_pPr()
    tabs = OxmlElement('w:tabs')
    tab = OxmlElement('w:tab'); tab.set(qn('w:val'), 'left'); tab.set(qn('w:pos'), str(int((0.75 + 0.65 * level) * 567)))
    tabs.append(tab); pPr.append(tabs)


def numbered(doc, text, num):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.9)
    p.paragraph_format.first_line_indent = Cm(-0.7)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = Pt(14.5)
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run('%d.\t' % num); set_run_font(r, size=12)
    add_rich(p, text, size=12)


def chapter_heading(doc, label, title, toc_text, first=False):
    p = doc.add_paragraph(style='ChapterLabel')
    p.paragraph_format.page_break_before = not first
    r = p.add_run(label); set_run_font(r, size=12, bold=True)
    p2 = doc.add_paragraph(style='Heading 1')
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_before = Pt(0); p2.paragraph_format.space_after = Pt(14)
    add_tc(p2, toc_text, 1)
    r = p2.add_run(title); set_run_font(r, size=17.2, bold=True)
    return p2


def section_heading(doc, text, level, toc_text):
    style = 'Heading 2' if level == 2 else 'Heading 3'
    p = doc.add_paragraph(style=style)
    add_tc(p, toc_text, level)
    r = p.add_run(text); set_run_font(r, size=(17.2 if level == 2 else 14.3), bold=True)
    return p


def caption(doc, text, keep_with_next=False):
    p = doc.add_paragraph(style='Caption2')
    p.paragraph_format.keep_with_next = keep_with_next
    m = re.match(r'^(Figure|Table)\s+([A-Z0-9]+\.\d+):\s*(.*)$', text)
    if m:
        r = p.add_run('%s %s:' % (m.group(1), m.group(2))); set_run_font(r, size=10, bold=True)
        r = p.add_run(' ' + m.group(3)); set_run_font(r, size=10)
    else:
        add_rich(p, text, size=10)
    return p


def equation(doc, expr):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.space_before = Pt(3); p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = Pt(16)
    add_math(p, expr, size=12)


def figure(doc, num, caption_text):
    if num == 'A.1':
        t = doc.add_table(rows=1, cols=1)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_col_widths(t, [BODY_W])
        tblPr = t._tbl.tblPr
        borders = OxmlElement('w:tblBorders')
        for tag in ('top', 'left', 'bottom', 'right'):
            el = OxmlElement('w:' + tag)
            el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), '6')
            el.set(qn('w:space'), '0'); el.set(qn('w:color'), '000000')
            borders.append(el)
        tblPr.append(borders)
        cell = t.rows[0].cells[0]
        cell.width = Cm(BODY_W)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        trPr = t.rows[0]._tr.get_or_add_trPr()
        h = OxmlElement('w:trHeight'); h.set(qn('w:val'), str(int(12.1 * 567))); h.set(qn('w:hRule'), 'exact')
        trPr.append(h)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Pt(0)
        r = p.add_run('Official plagiarism/similarity report to be inserted here.')
        set_run_font(r, size=10.9, italic=True)
        caption(doc, 'Figure A.1: ' + caption_text, keep_with_next=False)
        return
    path = os.path.join(FIGDIR, FIG_FILE[num])
    wmm = FIG_WIDTH_MM.get(num, 150.0)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.keep_with_next = True
    r = p.add_run()
    r.add_picture(path, width=Mm(wmm))
    caption(doc, 'Figure %s: %s' % (num, caption_text), keep_with_next=False)


def table(doc, rows, caption_text=None):
    ncols = max(len(r) for r in rows)
    rows = [r + [''] * (ncols - len(r)) for r in rows]
    if ncols > 4:
        ncols = 4
        rows = [r[:4] for r in rows]
    t = doc.add_table(rows=len(rows), cols=ncols)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t, top_sz=12, bottom_sz=12, header_sz=6, inside_h=False)
    def clean(s):
        return re.sub(r'[*$]', '', s)
    maxlen = [0] * ncols
    wordlen = [0] * ncols
    for r in rows:
        for i, c in enumerate(r):
            txt = clean(c)
            maxlen[i] = max(maxlen[i], len(txt))
            for w in re.findall(r"[A-Za-z0-9][A-Za-z0-9./&-]*", txt):
                wordlen[i] = max(wordlen[i], len(w))
    # Minimum width that avoids splitting a word (mm), then share the rest by content weight.
    minw = [min(46.0, max(13.0, w * 1.72 + 3.0)) for w in wordlen]
    avail = BODY_W * 10
    if sum(minw) > avail:
        k = avail / sum(minw)
        minw = [m * k for m in minw]
    extra = avail - sum(minw)
    weights = [max(4.0, min(50.0, (x ** 0.62))) for x in maxlen]
    tw = sum(weights)
    widths_mm = [minw[i] + extra * weights[i] / tw for i in range(ncols)]
    widths = [w / 10.0 for w in widths_mm]  # cm
    keep_together = len(rows) <= 13
    for i, r in enumerate(rows):
        row = t.rows[i]
        set_row_cant_split(row)
        if i == 0:
            set_repeat_header(row)
        for j, text in enumerate(r):
            cell = row.cells[j]
            cell.width = Cm(widths[j])
            set_cell_margins(cell)
            p = cell.paragraphs[0]
            p.style = doc.styles['TableText2']
            p.paragraph_format.first_line_indent = Pt(0)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = Pt(12)
            p.paragraph_format.keep_with_next = keep_together or (i == len(rows) - 1)
            add_rich(p, text, size=10, bold=(i == 0))
    set_col_widths(t, widths)
    set_header_bottom_border(t.rows[0])
    if caption_text:
        caption(doc, caption_text, keep_with_next=False)
    return t

# ---------- parse markdown ----------

def parse_table(lines, i):
    block = []
    while i < len(lines) and lines[i].strip().startswith('|'):
        block.append(lines[i].strip()); i += 1
    rows = []
    for k, line in enumerate(block):
        if k == 1 and re.match(r'^\|[\s:|-]+\|$', line):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        rows.append(cells)
    return rows, i


def looks_like_table_caption(line):
    return bool(re.match(r'^\*Table\s+[A-Z0-9]+\.\d+:', line.strip()))


def looks_like_figure_caption(line):
    return bool(re.match(r'^\*Figure\s+[A-Z0-9]+\.\d+:', line.strip()))


def caption_text_from_line(line):
    s = line.strip()
    if s.startswith('*') and s.endswith('*'):
        s = s[1:-1]
    return s


def build_body(doc, body_lines):
    i = 0
    first_chapter = True
    chapter_no = 1
    appendix_mode = False
    after_heading = True
    while i < len(body_lines):
        raw = body_lines[i]
        line = raw.strip()
        if not line or line == '---':
            i += 1
            continue

        if line == '*Official plagiarism/similarity report to be inserted here.*':
            # Placed inside the reserved box by figure('A.1').
            i += 1
            continue

        # chapter
        m = re.match(r'^##\s+Chapter\s+(\d+):\s*(.+)$', line)
        if m:
            chapter_no = int(m.group(1)); title = m.group(2).strip()
            chapter_heading(doc, 'Chapter %d' % chapter_no, title, '%d %s' % (chapter_no, title), first=first_chapter)
            first_chapter = False
            after_heading = True
            i += 1
            continue

        # appendix main
        m = re.match(r'^###\s+Appendix\s+([A-F]):\s*(.+)$', line)
        if m:
            let = m.group(1); title = m.group(2).strip()
            chapter_heading(doc, 'Appendix %s' % let, title, '%s %s' % (let, title), first=False)
            appendix_mode = True
            after_heading = True
            i += 1
            continue

        # section / subsection
        m = re.match(r'^###\s+([0-9A-F]+(?:\.[0-9A-Z]+)*)\s+(.+)$', line)
        if m and not line.startswith('####'):
            num = m.group(1); title = m.group(2).strip()
            section_heading(doc, '%s %s' % (num, title), 2, '%s %s' % (num, title))
            after_heading = True
            i += 1
            continue
        m = re.match(r'^####\s+(.+)$', line)
        if m:
            text = m.group(1).strip()
            lvl = 2 if appendix_mode else 3
            section_heading(doc, text, lvl, text)
            after_heading = True
            i += 1
            continue

        # table
        if line.startswith('|'):
            rows, j = parse_table(body_lines, i)
            cap = None
            k = j
            while k < len(body_lines) and not body_lines[k].strip():
                k += 1
            if k < len(body_lines) and looks_like_table_caption(body_lines[k]):
                cap = caption_text_from_line(body_lines[k]); k += 1
            table(doc, rows, cap)
            after_heading = False
            i = k
            continue

        # figure caption
        if looks_like_figure_caption(line):
            text = caption_text_from_line(line)
            m = re.match(r'^Figure\s+([A-Z0-9]+\.\d+):\s*(.*)$', text)
            if m:
                num = m.group(1); cap = m.group(2)
                figure(doc, num, cap)
            else:
                caption(doc, text)
            after_heading = False
            i += 1
            continue

        # display equation
        if line.startswith('$$') and line.endswith('$$'):
            equation(doc, line)
            after_heading = False
            i += 1
            continue

        # lists
        m = re.match(r'^(\s*)[-*]\s+(.*)$', raw)
        if m:
            indent = len(m.group(1))
            level = 0 if indent <= 0 else (1 if indent <= 2 else 2)
            bullet(doc, m.group(2).strip(), level)
            after_heading = False
            i += 1
            continue
        m = re.match(r'^\s*(\d+)\.\s+(.*)$', raw)
        if m:
            numbered(doc, m.group(2).strip(), int(m.group(1)))
            after_heading = False
            i += 1
            continue

        # paragraph: gather until blank / special
        parts = []
        while i < len(body_lines):
            l = body_lines[i]
            s = l.strip()
            if not s or s == '---' or s.startswith('#') or s.startswith('|') or looks_like_figure_caption(s) or looks_like_table_caption(s) or s.startswith('$$'):
                break
            if re.match(r'^(\s*)[-*]\s+', l) or re.match(r'^\s*\d+\.\s+', l):
                break
            parts.append(s)
            i += 1
        if parts:
            para(doc, ' '.join(parts), indent=not after_heading)
            after_heading = False
        else:
            i += 1


def build_references(doc, lines):
    for line in lines:
        s = line.strip()
        if not s or s == '---':
            continue
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.8)
        p.paragraph_format.first_line_indent = Cm(-0.8)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = Pt(13.5)
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        add_rich(p, s, size=11)


def appendices_divider(doc):
    p = doc.add_paragraph(style='ChapterLabel')
    p.paragraph_format.page_break_before = True
    p.paragraph_format.space_before = Pt(0)
    r = p.add_run(''); set_run_font(r, size=12)
    p2 = doc.add_paragraph(style='Heading 1')
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_tc(p2, 'APPENDICES', 1)
    r = p2.add_run('APPENDICES'); set_run_font(r, size=17.2, bold=True)
    p2.paragraph_format.space_after = Pt(16)
    items = [
        ('A', 'Report Plagiarism'),
        ('B', 'Project Team and Client Photograph'),
        ('C', 'Client Satisfaction Report'),
        ('D', 'User Guide and Demonstration Workflow'),
        ('E', 'Data Dictionary and Service Contracts'),
        ('F', 'Technology Configuration and Operations'),
    ]
    for k, (let, title) in enumerate(items, 1):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.6)
        p.paragraph_format.first_line_indent = Cm(-0.6)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run('%d.\tAppendix %s: %s' % (k, let, title))
        set_run_font(r, size=12)


# ---------- main ----------

def main():
    text = open(MD, encoding='utf-8').read()
    lines = text.splitlines()

    # locate sections
    i_ch1 = next(i for i, l in enumerate(lines) if l.startswith('## Chapter 1:'))
    i_refs = next(i for i, l in enumerate(lines) if l.strip() == '## REFERENCES')
    i_app = next(i for i, l in enumerate(lines) if l.strip() == '## APPENDICES')

    # front matter
    i_cert = next(i for i, l in enumerate(lines) if l.strip() == '## CERTIFICATE')
    i_decl = next(i for i, l in enumerate(lines) if l.strip() == '## DECLARATION')
    i_ack = next(i for i, l in enumerate(lines) if l.strip() == '## ACKNOWLEDGEMENT')
    i_abs = next(i for i, l in enumerate(lines) if l.strip() == '## ABSTRACT')
    i_contents = next(i for i, l in enumerate(lines) if l.strip() == '## Contents')

    def section_lines(a, b):
        out = []
        for l in lines[a + 1:b]:
            if l.strip() == '---':
                continue
            out.append(l)
        return out

    # abstract paragraphs
    abs_lines = section_lines(i_abs, i_contents)
    abs_paras = []
    keywords = ''
    cur = []
    for l in abs_lines:
        s = l.strip()
        if not s:
            if cur:
                abs_paras.append(' '.join(cur)); cur = []
            continue
        if s.startswith('**Keywords:**'):
            keywords = s.replace('**Keywords:**', '').strip()
            continue
        cur.append(s)
    if cur:
        abs_paras.append(' '.join(cur))

    doc = Document()
    setup_styles(doc)
    setup_page(doc)
    sec0 = doc.sections[0]
    clear_footer(sec0)
    set_pgnum(sec0, 'decimal', 1)

    cover(doc)

    # front matter section
    sec1 = doc.add_section(WD_SECTION.NEW_PAGE)
    sec1.page_width = Mm(210); sec1.page_height = Mm(297)
    sec1.top_margin = Mm(25); sec1.bottom_margin = Mm(25)
    sec1.left_margin = Mm(25); sec1.right_margin = Mm(25)
    set_pgnum(sec1, 'lowerRoman', 1)
    add_page_footer(sec1)

    certificate(doc)
    doc.add_page_break()
    declaration(doc)
    doc.add_page_break()
    acknowledgement(doc)
    doc.add_page_break()
    abstract(doc, abs_paras, keywords)
    doc.add_page_break()
    contents(doc)

    # body section
    sec2 = doc.add_section(WD_SECTION.NEW_PAGE)
    sec2.page_width = Mm(210); sec2.page_height = Mm(297)
    sec2.top_margin = Mm(25); sec2.bottom_margin = Mm(25)
    sec2.left_margin = Mm(25); sec2.right_margin = Mm(25)
    set_pgnum(sec2, 'decimal', 1)
    add_page_footer(sec2)

    build_body(doc, lines[i_ch1:i_refs])

    # references: custom heading (no label)
    p = doc.add_paragraph(style='Heading 1')
    p.paragraph_format.page_break_before = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_tc(p, 'REFERENCES', 1)
    r = p.add_run('REFERENCES'); set_run_font(r, size=17.2, bold=True)
    build_references(doc, lines[i_refs + 1:i_app])

    appendices_divider(doc)
    build_body(doc, lines[i_app + 1:])

    # update fields on open
    settings = doc.settings.element
    uf = OxmlElement('w:updateFields'); uf.set(qn('w:val'), 'true'); settings.append(uf)

    # core properties
    cp = doc.core_properties
    cp.title = 'AgriConnect: Real-Time Market Intelligence and Direct Market Access System for Farmers'
    cp.author = 'Rajulapati Shamitha; Veeramachineni Venkata Navya Sree; Dasari Sri Himaja'
    cp.subject = 'EPICS project report'
    cp.keywords = 'AgriConnect, Flutter, Supabase, Agmarknet, market prices, crop suitability, decision support'

    doc.save(OUT)
    print('saved', OUT)


if __name__ == '__main__':
    main()
