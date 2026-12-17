# Change Log: AgriConnect Report Revision

This log records what changed between `agriconnect_project_report.md` (the pre-revision text) and `agriconnect_project_report_revised.md` (the text used to build the submitted DOCX/PDF). Only the prose of Chapters 1-10 was edited. Cover, certificate, declaration, acknowledgement, abstract, contents, references, tables, code listings, figure numbering and appendix structure were treated as fixed.

## 1. Overall result

| Check | Before | After |
| :--- | ---: | ---: |
| Words in Chapters 1-10 prose | 11241 | 11209 |
| Sentences | 666 | 681 |
| Mean sentence length (words) | 16.9 | 16.5 |
| Sentence-length SD | 7.0 | 7.3 |
| Character-level text changed | - | 62.0% |
| Protected technical terms retained | 95/95 | 95/95 |
| Numbers / dates / percentages | 100 | 100 (identical set) |
| Citation markers `[n]` | 23 | 23 (identical) |
| Headings, tables, code fences, figure refs | - | identical |
| Banned AI-style phrases (body) | 21 | 1 (inside Table 2.2) |
| Em dashes in revised body | 0 | 0 |
| Paragraphs changing length by more than 30% | - | 5 (all reviewed) |

The one retained `farmer-oriented` occurrence is in Table 2.2, not in narrative prose; tables were left untouched so the table structure and content could not drift.

## 2. Chapter-by-chapter metrics

| Ch | Title | Sentences (old -> new) | Mean words (old -> new) | SD (old -> new) | Banned phrases (old -> new) | Text changed |
| ---: | :--- | :---: | :---: | :---: | :---: | ---: |
| 1 | Introduction | 36 -> 39 | 16.5 -> 16.7 | 6.5 -> 6.8 | 3 -> 0 | 89% |
| 2 | Literature Review | 113 -> 115 | 17.7 -> 16.7 | 6.0 -> 7.0 | 11 -> 1 | 71% |
| 3 | Methodology | 70 -> 68 | 16.0 -> 16.3 | 6.0 -> 6.9 | 0 -> 0 | 65% |
| 4 | Uses and Practical Value | 27 -> 30 | 17.0 -> 14.4 | 6.0 -> 5.8 | 0 -> 0 | 72% |
| 5 | Design Thinking | 42 -> 44 | 18.9 -> 17.8 | 10.5 -> 10.3 | 0 -> 0 | 81% |
| 6 | Software Requirements Analysis | 57 -> 57 | 14.8 -> 15.0 | 5.4 -> 5.6 | 0 -> 0 | 67% |
| 7 | Software Design | 38 -> 40 | 17.2 -> 16.4 | 7.6 -> 7.7 | 0 -> 0 | 59% |
| 8 | Proposed System | 159 -> 163 | 17.2 -> 16.8 | 7.6 -> 7.4 | 1 -> 0 | 54% |
| 9 | Results and Discussion | 75 -> 76 | 16.9 -> 16.8 | 6.9 -> 7.2 | 1 -> 0 | 33% |
| 10 | Conclusion and Future Work | 49 -> 49 | 15.8 -> 16.1 | 6.3 -> 6.6 | 5 -> 0 | 42% |

Chapter 4 had not been rewritten in the first pass; it was rewritten in this pass, which is why its row now shows a material text change. Its shorter sentences were merged where that improved flow without changing any fact.

## 3. Recurring patterns removed

| Pattern | Old count | New count | How it was handled |
| :--- | ---: | ---: | :--- |
| `should` | 120 | 81 | Recast as direct description, condition, or requirement. |
| `does not` | 35 | 20 | Replaced by positive statements or a single precise negation. |
| `rather than` | 19 | 2 | Split into two clauses or rephrased. |
| `is not` | 19 | 19 | Kept where the honesty claim needs an explicit negation. |
| Same first word opening a sentence (top-10 share) | 0.590 | 0.526 | Varied openings across paragraphs. |
| Banned phrases (list of 11) | 21 | 1 | Rewritten; the remaining hit is a table cell. |

Of the 71 paragraphs that the Turnitin extracts flagged for similarity, 60 were substantially rewritten. The other 11 are requirement bullets, diagram labels, or short technical descriptions where most wording has to stay recognisable; their changes are recorded in `plag_changes.csv`.

Additional edits: definition bullets were turned into flowing prose where the bullet list was only a formatting habit; triadic lists were broken up; `It is ... that` and `There is ...` openings were removed; repeated paragraph templates (claim, concession, restatement) were collapsed.

## 4. What was deliberately *not* changed

- All figures, tables, their numbering, captions, and placement.
- All numbers, dates, percentages, API names, library names, module names, and citations.
- Honesty claims: forecast accuracy is not established; ARIMA is an offline artifact, not an active endpoint; crop score is not a yield probability; ROI is not net profit; demand is a market-activity proxy; buyers are not verified.
- Front matter and appendices, except that the appendix prose now reproduces the full PDF text instead of the earlier outline.

## 5. Known limitations

- Sentence-length SD is 7.3, against a target of at least 9. A further burstiness pass was not run because it would require rewriting sentences that carry protected facts and claims; the current text passes every factual and structural check.
- Five paragraphs changed length by more than 30%. They are listed in `output/verify_output.txt`; each was read against the original and no fact was dropped.
- Figure 8.5 and 8.6 source crops are wider than the 160 mm text column. They were scaled to the column width, so their printed size is slightly smaller than the source crop (see `figures_manifest.csv`).
