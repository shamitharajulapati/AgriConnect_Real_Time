from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.section import WD_SECTION
from pathlib import Path

out = Path(r"D:\AgriConnect_Real_Time\report_revision\AgriConnect_Chapter_9_Results_Updates.docx")
doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(0.72)
sec.bottom_margin = Inches(0.72)
sec.left_margin = Inches(0.78)
sec.right_margin = Inches(0.78)

styles = doc.styles
normal = styles["Normal"]
normal.font.name = "Times New Roman"
normal._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman")
normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
normal.font.size = Pt(10.5)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.08
for nm, size, color in [("Title", 20, "1F3763"), ("Heading 1", 15, "1F3763"), ("Heading 2", 12, "1F3763"), ("Heading 3", 11, "405A7A")]:
    st = styles[nm]
    st.font.name = "Times New Roman"
    st._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman")
    st._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = RGBColor.from_string(color)
    st.paragraph_format.keep_with_next = True

def para(text="", style=None, bold_prefix=None):
    p = doc.add_paragraph(style=style)
    if bold_prefix and text.startswith(bold_prefix):
        p.add_run(bold_prefix).bold = True
        p.add_run(text[len(bold_prefix):])
    else:
        p.add_run(text)
    return p

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = tcPr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tcPr.append(shd)
    shd.set(qn("w:fill"), fill)

def set_cell_text(cell, text, header=False):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.0
    if header:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(str(text))
    r.font.name = "Times New Roman"
    r._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman")
    r._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
    r.font.size = Pt(8.5 if header else 8.4)
    r.bold = header
    r.font.color.rgb = RGBColor(255,255,255) if header else RGBColor(30,35,42)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    if header:
        shade(cell, "1F3763")

def add_table(caption, headers, rows, widths=None):
    cp = doc.add_paragraph()
    cp.paragraph_format.keep_with_next = True
    cp.paragraph_format.space_before = Pt(5)
    cp.paragraph_format.space_after = Pt(3)
    rr = cp.add_run(caption)
    rr.bold = True
    rr.font.name = "Times New Roman"
    rr.font.size = Pt(9.5)
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"
    t.autofit = False
    trPr = t.rows[0]._tr.get_or_add_trPr()
    tblHeader = OxmlElement("w:tblHeader")
    tblHeader.set(qn("w:val"), "true")
    trPr.append(tblHeader)
    for i,h in enumerate(headers):
        set_cell_text(t.rows[0].cells[i], h, True)
    for row in rows:
        cells = t.add_row().cells
        for i,val in enumerate(row):
            set_cell_text(cells[i], val)
        trPr = t.rows[-1]._tr.get_or_add_trPr()
        cant = OxmlElement("w:cantSplit")
        trPr.append(cant)
    if widths:
        for row in t.rows:
            for cell,w in zip(row.cells,widths):
                cell.width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(1)
    return t

# Title and brief replacement instructions
p = doc.add_paragraph(style="Title")
p.add_run("Chapter 9 Results and Discussion Updates")
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
r = p.add_run("Ready-to-insert replacement sections for the revised AgriConnect report")
r.italic = True
r.font.color.rgb = RGBColor(90,100,112)
para("Use this document to replace Sections 9.2.4, 9.4, 9.5, and 9.7 in the current report. Keep Sections 9.1, 9.2.1–9.2.3, 9.2.5, 9.3, 9.6, and 9.8 unless they are revised separately. The reported forecast metrics below are from an offline historical-data experiment; they do not measure the live app.")

doc.add_heading("9.2.4 Forecast Accuracy Validation", level=3)
para("Forecast accuracy was evaluated using a chronological expanding-window procedure on historical CEDA Agmarknet price data. Each validation fold used only earlier observations to generate a seven-day forecast, which was then compared with the observed prices. Up to three folds were evaluated for each eligible crop–state series. Candidate methods were compared with a persistence forecast, which carries the latest observed price forward. The experiment included 100 eligible crop–state series and 2,093 validation observations.")
para("Mean absolute error (MAE) is the mean absolute difference between predicted and observed prices, expressed here in rupees per quintal. Root mean squared error (RMSE) gives greater weight to larger errors. Mean absolute percentage error (MAPE) expresses absolute error relative to the observed price; lower MAPE indicates lower percentage error. MAPE is undefined when the actual value is zero and can be unstable when actual values are close to zero. The reported values are macro-averages: each crop–state series contributes equally to the summary, rather than each raw observation receiving equal weight.")
para("The folds were also used to select the candidate method for each series. Therefore, these results are exploratory and may be optimistic. An independent final estimate should be calculated on a later, untouched date range. This evaluation does not measure the live prediction endpoint or establish real-time accuracy.")

doc.add_heading("9.4 Implementation Status and Remaining Work", level=2)
para("AgriConnect remains a mobile academic prototype with market, crop-advisory, profit-estimation, alert, and communication features. An offline forecast evaluation has now been conducted using historical CEDA Agmarknet data. The resulting model files are research outputs and have not been connected to the app's live prediction service. Remaining work includes validating platform-specific authentication and deployed database policies, running end-to-end tests, evaluating forecasts on an untouched later period, and integrating and monitoring a verified forecasting service before making claims about live performance.")

doc.add_heading("9.5 Performance Metrics and Accuracy", level=2)
para("An offline experiment assessed seven-day market-price forecasts for eight crop categories: tomato, onion, potato, wheat, rice, cotton, chillies, and soybean. Daily district-aggregated prices were grouped by crop, state, and date. The selected method for each eligible series was the candidate with the lowest validation RMSE. Results were compared with a persistence baseline.")

add_table("Table 9.3: Dataset and evaluation design for the offline forecast experiment.", 
["Item", "Description", "Value"],
[
["Source and period", "CEDA Agmarknet historical daily prices; coverage varies by crop and state", "1 Jan–30 Oct 2025"],
["Crop coverage", "Tomato, onion, potato, wheat, rice, cotton, chillies, soybean", "8 crop categories"],
["Series evaluated", "One series per crop and state with sufficient, continuous observations", "100 crop–state series"],
["Validation sample", "Seven-day expanding-window walk-forward evaluation, up to three folds per series", "2,093 observations"],
["Candidate methods", "Persistence, 7-day moving average, linear drift, weekly seasonal naive, and ARIMA candidates", "5 method families"],
["Selection rule", "Lowest validation RMSE for each crop–state series", "One selected method per series"],
["Baseline", "Carry forward the last observed price", "Persistence"],
["Aggregation", "Unweighted mean of each series-level metric", "Macro-average"],
], [1.35, 4.45, 1.15])

para("Table 9.4 reports macro-averaged errors for the selected method in each series and for the persistence baseline. The selected methods reduced MAPE from 7.34% to 6.01%, a decrease of 1.33 percentage points, or approximately 18.1% relative to the baseline. Seventy-five of the 100 series had a lower RMSE than the persistence baseline. In 25 series, persistence itself was selected as the best candidate.")
add_table("Table 9.4: Overall seven-day forecast results across 100 crop–state series.", 
["Method", "MAE (₹/quintal)", "RMSE (₹/quintal)", "MAPE"],
[
["Persistence baseline", "203.35", "261.88", "7.34%"],
["Selected method per series", "171.14", "222.93", "6.01%"],
["Difference from baseline", "−32.21", "−38.95", "−1.33 percentage points"],
], [2.35, 1.55, 1.45, 1.55])
para("The 6.01% MAPE is an error rate, not a classification accuracy score. It should not be described as “93.99% accuracy.” The summary is an average across crop–state series; individual series and crops have different errors.")

add_table("Table 9.5: Crop-level macro-averaged MAPE and number of evaluated crop–state series.", 
["Crop", "Series (n)", "Selected method MAPE", "Persistence MAPE", "Change"],
[
["Wheat", "7", "2.41%", "3.39%", "−0.98 pp"],
["Rice", "6", "2.58%", "3.43%", "−0.85 pp"],
["Soybean", "6", "2.65%", "3.00%", "−0.35 pp"],
["Cotton", "3", "3.60%", "4.87%", "−1.27 pp"],
["Potato", "21", "4.90%", "5.63%", "−0.73 pp"],
["Onion", "19", "5.51%", "6.31%", "−0.80 pp"],
["Tomato", "19", "6.57%", "8.15%", "−1.58 pp"],
["Chillies", "19", "11.02%", "13.89%", "−2.87 pp"],
["All evaluated series", "100", "6.01%", "7.34%", "−1.33 pp"],
], [1.35, 0.95, 1.6, 1.5, 1.5])
para("pp = percentage points. Crop-level figures are averages across the eligible crop–state series for that crop. Cotton, rice, soybean, and wheat have fewer evaluated series than tomato, onion, potato, and chillies, so their crop-level averages are based on smaller samples.")

doc.add_heading("9.5.1 Comparison with the Literature Survey", level=3)
para("The literature survey describes different approaches to agricultural price forecasting. Sun et al. [4] review forecasting methods across agricultural products, and Theofilou et al. [5] systematically review studies focused on wheat, corn, and rice. Zhang et al. [6] evaluate a LightGBM boosting ensemble for fresh products. Li and Lian [7] study residual correction for wholesale-price forecasts, while Wang et al. [8] propose a hybrid decomposition and optimization framework. The papers use different commodities, locations, data frequencies, horizons, and validation procedures; their scores are not a common benchmark.")
para("For the two crops that overlap with a numerical result summarized in the literature survey, AgriConnect's measured MAPE is lower in this experiment. One study summarized by Theofilou et al. [5] reports wheat MAPE of 5.37% and rice MAPE of 6.87%. AgriConnect's corresponding crop-level macro-averages are 2.41% and 2.58%. The numerical gaps are 2.96 and 4.29 percentage points, respectively. This is an encouraging descriptive comparison, but it does not establish a controlled performance advantage because the underlying datasets and evaluation setups differ.")

add_table("Table 9.6: Method and data-scope comparison with the literature survey.", 
["Study", "Data or research scope", "Approach", "Relation to AgriConnect"],
[
["Sun et al. [4]", "Agricultural product price-forecasting literature", "Review of forecasting methods", "Provides background for model selection; it is a review, not a single benchmark score."],
["Theofilou et al. [5]", "Studies of wheat, corn, and rice price forecasting", "Systematic review of machine-learning and time-series studies", "Includes the wheat and rice MAPE values compared in Table 9.7; underlying studies use varied data and protocols."],
["Zhang et al. [6]", "Daily prices of bananas, beef, and crucian carp in China", "LightGBM boosting compared with ARIMA and other ML methods", "Different commodities and market context; reported scores are descriptive context."],
["Li and Lian [7]", "Wholesale-market agricultural-price forecasting", "Combined residual correction", "Different study data and model design; no shared test set for direct ranking."],
["Wang et al. [8]", "Agricultural-product price forecasting", "Hybrid decomposition and optimization framework", "Different model framework and evaluation data; useful direction for future comparison."],
["AgriConnect (this study)", "CEDA district-aggregated daily prices for eight crop categories, grouped by crop, state, and date", "Seven-day forecasts selected from persistence, moving average, linear drift, weekly seasonal naive, and ARIMA candidates", "Offline evaluation on 100 eligible crop-state series; compared with a persistence baseline."],
], [0.85, 2.0, 1.8, 2.25])
para("Table 9.6 shows why the published studies provide context rather than a common leaderboard. AgriConnect differs in source, geography, commodity coverage, aggregation level, forecast horizon, and evaluation design. The numerical comparison below is limited to the overlapping wheat and rice crops.")
add_table("Table 9.7: Descriptive MAPE comparison for crops appearing in both evaluations.", 
["Crop", "AgriConnect offline MAPE", "Value reported in a study summarized by [5]", "Numerical difference"],
[
["Wheat", "2.41%", "5.37%", "2.96 pp lower for AgriConnect"],
["Rice", "2.58%", "6.87%", "4.29 pp lower for AgriConnect"],
], [1.0, 1.65, 2.25, 2.0])
para("The comparison is indicative, not a head-to-head benchmark: the crop names overlap, but the place, time period, price source, forecast horizon, and validation design are not established as identical. Zhang et al. [6] report LightGBM MAPE values of 1.5234% for bananas, 0.1849% for beef, and 0.5686% for crucian carp. Those commodities do not match AgriConnect's evaluated crop set, so the values are useful as literature context but cannot establish that either model is superior.")
para("The main result within a common evaluation is the comparison against AgriConnect's own persistence baseline: selected methods achieved 6.01% macro-averaged MAPE versus 7.34% for persistence. This baseline comparison uses the same crop–state series and validation folds and is therefore more informative about the value of method selection in this experiment than cross-paper score comparisons.")

doc.add_heading("9.5.2 Discussion", level=3)
para("The experiment shows that historical CEDA data supported seven-day exploratory forecasts for a subset of crop–state series. Error varied across crops: wheat and rice had lower measured crop-level MAPE in this evaluation, while chillies had higher MAPE. The results suggest that a single method is not best for every series: the moving average was selected most often, while ARIMA and baseline methods were selected for other series.")
para("The crop-level differences should not be interpreted as evidence that some crops are inherently easier to forecast. They may reflect data continuity, price volatility, coverage, or sample size. Further analysis using an untouched test period and per-series diagnostics is required to assess these factors.")

doc.add_heading("9.7 Limitations", level=2)
para("The forecast scores are from an offline experiment using CEDA Agmarknet daily district-aggregated prices, grouped to crop–state–date. The data used here covers dates through 30 October 2025 and does not establish current or real-time performance. These data and model outputs are not yet connected to the app's live prediction endpoint. Consequently, the reported 6.01% MAPE must not be presented as the accuracy of the production app.")
para("The evaluation used up to three expanding-window folds, and those folds were used both to select candidate methods and to summarize performance. This can make the scores optimistic. A later untouched test period is needed for independent validation. Fifty-three crop–state series were excluded because they lacked sufficient continuous observations; the reported results therefore apply only to the 100 eligible series. District-aggregated observations also do not represent individual mandi-level forecasts.")
para("The literature comparison is descriptive because the cited studies use different datasets, commodities, time periods, forecast horizons, and evaluation procedures. The numerical MAPE differences for wheat and rice should not be interpreted as proof of universal model superiority. Finally, MAPE is undefined when actual prices are zero and unstable near zero, so future reporting should include MAE and RMSE alongside MAPE.")

doc.add_heading("Reference addition", level=2)
para("Keep the existing bibliography entries [4]–[8]. Add the following data-source entry as [17] if it is not already present:")
p = doc.add_paragraph()
p.paragraph_format.left_indent = Inches(0.25)
p.paragraph_format.first_line_indent = Inches(-0.25)
r = p.add_run("[17] Centre for Economic Data and Analysis (CEDA), Ashoka University. Agri-Market Data Tool. https://agmarknet.ceda.ashoka.edu.in/ (accessed 7 December 2026).")
r.font.name = "Times New Roman"
r.font.size = Pt(10)

# page footer
footer = sec.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
fr = footer.add_run("AgriConnect | Chapter 9 update")
fr.font.name = "Times New Roman"
fr.font.size = Pt(8)
fr.font.color.rgb = RGBColor(110,110,110)

doc.core_properties.title = "AgriConnect Chapter 9 Results and Discussion Updates"
doc.core_properties.subject = "Ready-to-insert forecast results and literature comparison"
doc.core_properties.author = ""
doc.save(out)
print(out)
