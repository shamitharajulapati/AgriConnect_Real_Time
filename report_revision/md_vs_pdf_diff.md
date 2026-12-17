# md_vs_pdf_diff.md

Comparison of `agriconnect_project_report.md` (source for wording) against the body text of
`AgriConnect_Project_Report_Final.pdf` (authoritative for figures, layout, numbering).

Method: both texts were normalised (curly quotes/`--`/hyphenation across line breaks collapsed,
whitespace collapsed), split into sentences, and every md sentence was fuzzy-matched against
every PDF sentence (rapidfuzz `token_set_ratio`). Threshold for "match" = 85.

## Summary

| Item | Result |
| :--- | :--- |
| PDF page count | 61 (A4, 595 x 842 pt) |
| Front matter (roman) | PDF pages 2-9 = i, ii, iii, iv, v, vi, vii, viii |
| Body (arabic) | PDF pages 10-48 = 1-39 (Chapters 1-10) |
| References | PDF page 49 = 40 |
| Appendices | PDF pages 50-61 = 41-52 |
| MD body sentences (Ch 1-10) | 676 |
| MD body sentences with **no** close match in PDF | **0** |
| PDF body sentences with no close match in MD | 10 (all figure captions / diagram node labels, plus one sentence) |

**Conclusion: the Chapter 1-10 body prose in the md is the same text as the PDF body.**
No material wording disagreement exists inside the edit scope. The differences below are
therefore all outside the Chapter 1-10 prose.

## Differences found

### 1. Extra sentence in section 8.3 (PDF only)
PDF page 33, section 8.3 "Module 1: Market Price Monitoring" contains one sentence that is
not in the md:

> "Screenshot figures are included later as interface evidence."

It sits between "...source observation date and source label." and "The ingestion process and the
market screen have separate responsibilities." This is a PDF-only sentence.

### 2. Figures 8.2-8.6 and 9.1 exist only in the PDF
The md contains caption lines only for Figures 7.1, 7.2, 7.3 and 8.1. The PDF also contains:

| Figure | Caption | PDF page |
| :--- | :--- | :--- |
| 8.2 | Simple market-data synchronization flow. | 34 |
| 8.3 | Simple active price-estimation flow. | 35 |
| 8.4 | Simple weighted crop-suitability flow. | 36 |
| 8.5 | Simple Profit Advisor rule flow. | 37 |
| 8.6 | Simple alert-threshold evaluation flow. | 38 |
| 9.1 | Dashboard, market-price, and price-estimation screens from the project materials. | 41 |

These have no caption line and no figure reference in the md. (Consistent with the brief:
"the md contains no image references, so figures exist only in the PDF".)

### 3. Appendices differ materially (MD is an outline, PDF is full prose)
The md appendices A-F are short bullet outlines. In the PDF the same appendices are written out
in full prose and contain extra tables. Examples:

| Appendix | MD (outline) | PDF (full prose) |
| :--- | :--- | :--- |
| A | One placeholder line | Paragraph + "Figure A.1" reserved space |
| B | One caption line | Figure B.1 (team/client photograph) |
| C | Certificate metadata bullets | Full certificate page (Figure C.1 image) |
| D | D.1-D.9 one-line bullets | ~4 pages of walkthrough prose + Table D.1 |
| E | E.1-E.4 one-line bullets | Field tables (Table E.1/E.2) + service-contract prose |
| F | F.1-F.7 one-line bullets | ~3 pages of configuration prose |

The PDF appendices are richer and include tables (e.g. Table D.1 "Demonstration record
template", Table E.2 "AgriConnect application entities and safeguards") that do not exist in the
md.

### 4. Front matter / numbering
Front matter wording matches (cover, certificate, declaration, acknowledgement, abstract). The
md "Contents" is a plain nested list; the PDF has a typeset table of contents with page numbers.
Front matter is roman-numbered; body is arabic-numbered. No wording disagreement.

### 5. Cosmetic only
PDF uses typographic quotes and en dashes where the md uses straight quotes and hyphens
(e.g. "team's"). `pH` is typeset as a LaTeX math span in the md (`$\text{pH}$`) and as "pH" in
the PDF. These are formatting, not wording.

---

## Addendum: status after the revision

The comparison above was written before the revised markdown existed. The revised build closes
the gaps it lists:

| Gap | Resolution in `agriconnect_project_report_revised.md` |
| :--- | :--- |
| PDF-only sentence in section 8.3 | Restored in the revised section 8.3. |
| Captions for Figures 8.2-8.6 and 9.1 | Added; the revised DOCX/PDF prints all twelve body figures. |
| Appendix outline vs full PDF prose | Replaced with the full PDF prose, including Tables D.1, E.1, and E.2. |
| Front matter | Unchanged, and still matches the PDF wording. |

The revised DOCX and PDF are generated from the revised markdown by
`scripts/build_docx.py` and `scripts/export_word.ps1`, so any remaining difference is
typographic (font substitution, hyphenation, and page breaks), not a difference in wording.

Final render checks:

| Item | Result |
| :--- | :--- |
| PDF page count | 60 (original 61, within the +/-10% band) |
| Front matter | cover unnumbered, then i-viii |
| Body numbering | arabic 1-38, references 39, appendices 40-51 |
| Body figures | 12, sizes matched to the original crops (see `figures_manifest.csv`) |
| Body tables | 8 numbered tables, captions below each table |
| Appendix tables | Tables D.1, E.1, E.2, captions below |
| Contents | 140 entries, page numbers checked against chapter and section starts |
| Markdown symbols left in PDF | none |
| Text outside margins | none |
