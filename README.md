# 📊 NYC Jobs Market Analytics Dashboard

An end-to-end data analysis project exploring job market trends, salary distributions, and experience level demands across sectors in New York City.

---

## 🔍 How These Numbers Were Checked

Every figure in this README is recomputed from `Data/NYC_Jobs.csv` by `verify.py`, in the repository root.

```bash
python3 verify.py
```

It needs Python 3.8+ and pandas, reads the CSV, rebuilds the deduplicated base, and prints each published figure next to the value it computes from the data with PASS or FAIL beside it. It ends with a summary count and exits with code 1 if any check fails, so it can gate a publish or run in CI. Nothing is written to disk.

What a reviewer gets: seven stages covering the raw file, the deduplication, pay type, sector, level, data roles and the salary summary, around fifty individual checks in all. The sector checks read `Data/sector_labels.csv`, the classification output, because sector membership comes from the NLP step rather than from arithmetic. Without that file those checks print SKIPPED and every other check still runs.

The figures below are on one row per Job ID. They replace the earlier row-level numbers, which counted the 2,148 export rows as if each were a separate posting and averaged hourly and daily rates into annual salaries.

---

## 🖥️ Dashboard Overview

![NYC Jobs Dashboard](dashboard.png)

---

## 💡 Key Metrics & Insights

* **Total job postings:** **1,116** postings, from 2,148 rows in the NYC Open Data export.
* **Paid annually:** **1,048** postings (93.9%). The other 68 are 59 hourly and 9 daily, and they are never averaged into an annual salary.
* **Salary:** mean annual **$91,256**, median **$84,028**, on the 1,048 annual postings.
* **Experience Level Distribution:** Entry-Level is **72.33%** of annual postings, Senior **15.08%**, Mid-Level **12.60%**.
* **Senior vs Entry gap:** **69.8%**, from an $80,562 entry mean to a $136,802 senior mean.
* **Top Sectors by volume:** Customer Support & Administration (453 annual postings, 43.2%), Human Resources (210), Project & Operations Management (181).
* **Top Sectors by pay:** Software & Technology ($100,455), Project & Operations Management ($94,202), Healthcare & Medicine ($93,437). Customer Support & Administration is **4th of 8** at $93,395, the largest sector and mid-pack on pay.
* **Data roles:** **19** annual postings (1.81%), mean **$93,743**. That base is thin, so read it as 19 postings rather than a market rate.

---

## 📐 Row Bases Behind These Numbers

Three row counts run through this project. Each is correct for what it measures, and this is what each covers.

* **2,148 rows** in `Data/NYC_Jobs.csv`, before any cleaning.
* **1,116 postings** after deduplication: one row per Job ID, keeping the External row where a posting appears as both External and Internal. That leaves 1,107 External and 9 Internal-only.
* **1,048 postings paid annually**, the base for every salary figure on this page.

Pay type, for the record: 1,048 annual (93.9%), 59 hourly (5.3%, median rate $25.17/hour), 9 daily (0.8%, median rate $375.00/day). Hourly and daily rates are reported as rates and are never folded into an annual average.

---

## 💰 Salary by Sector

Annual postings only, n = 1,048.

| Sector | Postings | Share | Mean annual | Median annual |
| --- | --- | --- | --- | --- |
| Software & Technology | 25 | 2.39% | $100,455 | $105,500 |
| Project & Operations Management | 181 | 17.27% | $94,202 | $93,255 |
| Healthcare & Medicine | 89 | 8.49% | $93,437 | $91,850 |
| Customer Support & Administration | 453 | 43.23% | $93,395 | $83,265 |
| Marketing & Sales | 6 | 0.57% | $92,877 | $82,500 |
| Human Resources | 210 | 20.04% | $86,112 | $78,371 |
| Finance & Banking | 20 | 1.91% | $83,043 | $78,040 |
| Education & Training | 64 | 6.11% | $80,450 | $77,983 |
| **Total** | **1,048** | **100%** | **$91,256** | **$84,028** |

A note on the sector counts: they come from the eight-label classifier in `02_clean_title_and_classify_sector.py`, so where a label boundary falls moves postings between sectors. Software & Technology holds 25 annual postings here, which is the classifier's label rather than a reading of the market; a plain keyword rule puts roughly 199 annual postings in tech at about the same mean salary. Marketing & Sales, at 6 postings, is the smallest sector by count.

---

## 📄 Reports

Four PDFs, written as portfolio pieces for this project.

* **[Mohamed_Talaat_NYC_Jobs_Analytics_Summary.pdf](Mohamed_Talaat_NYC_Jobs_Analytics_Summary.pdf)** — one-page portfolio summary of the pipeline: the posting counts, 8 sectors classified with zero-shot NLP, 100% local processing, 4 SQL-backed pipeline stages, 6 statistical safeguards.
* **[NYC_Jobs_Insights.pdf](NYC_Jobs_Insights.pdf)** — one-page salary and demand snapshot: the headline figures at a glance, plus demand versus pay across the 8 sectors.
* **[NYC_Jobs_LinkedIn Summary.pdf](NYC_Jobs_LinkedIn%20Summary.pdf)** — two pages on the five findings that survived the noise, written for a general audience: sector pay, seniority as the strongest single predictor, volume versus value, data roles, and why the $274K top job is a ranking artifact.
* **[NYC_Jobs_All_insights.pdf](NYC_Jobs_%D9%90All_insights.pdf)** — the full nine-page report: executive summary, salary by sector, seniority and executive pay gaps, most in-demand and highest-paying titles, and the data limitations with statistical recommendations.

**The PDFs predate the deduplication pass.** The counts and averages printed inside them are on the older row-level base: they show 2,148 postings, an $86K average and a 72% senior-to-entry gap, and the LinkedIn summary still calls Software & Technology the smallest sector. The figures in this README are the corrected ones, and they are the ones `verify.py` checks. Regenerating the four PDFs on the 1,048-posting base is the next job on this project.

---

## 🛠️ Tools & Technologies

* **Python:** Data Ingestion, Data Cleaning, and Sector Classification.
* **Power BI & Figma:** Interactive Visualizations and Custom Dashboard Layout Design.
* **Pandas / NumPy:** Feature Engineering and Statistical Summaries.

---

## 📁 Repository Structure

```text
├── Data/
│   ├── NYC_Jobs.csv
│   └── sector_labels.csv
├── NYC_Jobs_Project/
│   ├── 01_data_ingestion.py
│   ├── 02_clean_title_and_classify_sector.py
│   ├── 03_Feature_Engineering.py
│   ├── 04_Analysis.py
│   ├── Dashboard.pbix
│   └── Report.pptx
├── dashboard.png
├── verify.py
└── README.md
```
