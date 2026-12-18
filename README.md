# 📊 NYC Jobs Market Analytics Dashboard

An end-to-end data analysis project exploring job market trends, salary distributions, and experience level demands across sectors in New York City.

---

## 🖥️ Dashboard Overview

![NYC Jobs Dashboard](dashboard.png)

---

## 💡 Key Metrics & Insights

* **Total Active Jobs:** 2,140 postings on the dashboard, out of 2,148 imported (see row bases below).
* **Salary Averages:** Average salary sits at **$86K**, with a median of **$82K**.
* **Experience Level Distribution:** Entry-level positions dominate the market at **74.21%**, followed by Senior (**13.22%**) and Mid-Level (**12.57%**).
* **Top Sectors:** Customer Support & Administration, Human Resources, and Project Management lead in job volume.
* **Highest Paying Sectors:** Software & Technology and Marketing & Sales lead with an average salary of **$93K**.

---

## 📐 Row Bases Behind These Numbers

Three different row counts run through this project. Each one is correct for what it measures, and this is what each covers.

* **2,148 job postings** imported from NYC Open Data.
* **2,018 of them are annual salaried.** The other 130 are 113 hourly and 17 daily postings, and those are excluded from every salary average.
* **The dashboard is built on 2,140 postings**, after 8 postings with no classifiable title were dropped.
* **Software & Technology mean annual salary is $100,455 on 50 postings.** The $93,000 average in the metrics above is computed across all pay types together, so the two will not match.
* **Entry annual mean is $80,814, and Senior annual mean is $139,145 on 283 postings.**

---

## 📄 Reports

* **[Mohamed_Talaat_NYC_Jobs_Analytics_Summary.pdf](Mohamed_Talaat_NYC_Jobs_Analytics_Summary.pdf)** — one-page portfolio summary of the pipeline: 2,148 postings processed, 8 sectors classified with zero-shot NLP, 100% local processing, 4 SQL-backed pipeline stages, 6 statistical safeguards.
* **[NYC_Jobs_Insights.pdf](NYC_Jobs_Insights.pdf)** — one-page salary and demand snapshot: the headline figures at a glance, plus demand versus pay across the 8 sectors.
* **[NYC_Jobs_LinkedIn Summary.pdf](NYC_Jobs_LinkedIn%20Summary.pdf)** — two pages on the five findings that survived the noise, written for a general audience: the smallest sector pays most, seniority beats sector, volume is not value, data roles already pay like a mid-tier sector, and why the $274K top job is a ranking artifact.
* **[NYC_Jobs_All_insights.pdf](NYC_Jobs_%D9%90All_insights.pdf)** — the full nine-page report: executive summary, salary by sector, seniority and executive pay gaps, most in-demand and highest-paying titles, and the data limitations with statistical recommendations.

---

## 🛠️ Tools & Technologies

* **Python:** Data Ingestion, Data Cleaning, and Sector Classification.
* **Power BI & Figma:** Interactive Visualizations and Custom Dashboard Layout Design.
* **Pandas / NumPy:** Feature Engineering and Statistical Summaries.

---

## 📁 Repository Structure

```text
├── Data/
│   └── NYC_Jobs.csv
├── NYC_Jobs_Project/
│   ├── 01_data_ingestion.py
│   ├── 02_clean_title_and_classify_sector.py
│   ├── 03_Feature_Engineering.py
│   ├── 04_Analysis.py
│   ├── Dashboard.pbix
│   └── Report.pptx
├── dashboard.png
└── README.md
