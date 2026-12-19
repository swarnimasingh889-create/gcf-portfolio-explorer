# GCF Climate Finance Portfolio Explorer

An independent, reproducible analysis of the Green Climate Fund's (GCF) approved funded-activity portfolio, with an interactive Streamlit dashboard.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-FF4B4B)
![Pandas](https://img.shields.io/badge/Data-Pandas-150458)
![Status](https://img.shields.io/badge/Project-Completed-success)

> **Scope note.** This is an independent analysis of public portfolio data. It is not an official GCF evaluation. It describes how *approved* financing is distributed. It does not measure climate impact, project effectiveness or disbursement.

**Live dashboard:** [gcf-portfolio-explorer on Streamlit](https://gcf-portfolio-explorer-ytneappmddghcwyespoxnny.streamlit.app/)

---

## Questions this project answers

1. How is approved GCF financing distributed across climate themes, approval modalities and public or private sector?
2. Which regions and countries hold the largest shares of approved financing?
3. Are differences in project financing between groups larger than chance would produce, and how large are they?
4. What can and cannot be concluded from the public data?

## Dashboard

| Portfolio overview | Financing by climate theme |
|---|---|
| ![Portfolio overview](images/portfolio-overview.png) | ![Financing by theme](images/climate-theme-analysis.png) |

| Regional distribution | Top 10 countries |
|---|---|
| ![Regional distribution](images/regional-distribution.png) | ![Top 10 countries](images/top-10-countries.png) |

**How the filters work.** The theme and modality filters change the overview figures, the theme and modality charts and the project table. The regional and country charts use GCF's country-level file, which has no theme or modality field, so they always show the full portfolio. The statistical tests also use the full portfolio.

## Data

Source: [GCF Open Data Library](https://data.greenclimate.fund/). Exports downloaded on **17 December 2026**. All financing figures are in US dollars and refer to GCF's own financing (`FA Financing`), not co-financing.

| Dataset | Rows | Used for |
|---|---|---|
| Funded activities | 379 | Portfolio analysis, statistical tests, dashboard |
| Countries | 155 | Country and regional totals, GCF region labels |
| Entities | 193 | Cleaned and saved; not used in the dashboard |
| Readiness activities | 937 | Cleaned and saved; not used in the dashboard (a separate programme) |

**What the public exports do not contain:** project-level disbursement amounts, disbursement dates, implementation dates or financial instrument. The project therefore analyses *approved* financing, not money paid out.

## Data preparation and decisions

| Decision | Reason |
|---|---|
| Column names standardised to snake_case; text trimmed; blank strings treated as missing | Consistent names and no hidden blanks |
| Exact duplicate rows removed for projects, entities and countries (none were found) | Each row there is a unique record |
| In the readiness file, 3 identical-looking rows are **flagged, not removed** (`is_exact_duplicate_row`) | They look like separate line items (same partner, amount and date for one country), so deleting them could lose real records. They are listed in `reports/duplicate_rows_readiness.csv` |
| Missing values reported per column (`reports/missing_values_by_column.csv`) | Projects and countries have none; entities have 142 and readiness 434, mostly optional fields |
| Funded-activity totals checked between files | Projects and countries files both total USD 22,004,175,947 |
| Medians and rank-based tests | Financing is strongly right-skewed (mean USD 58.1 M, median USD 34.0 M) |
| Country-level regional totals come from the Countries file | GCF attributes multi-country projects to individual countries there, so regional totals differ from regional totals built from whole projects |

## Key findings

The portfolio contains **379 funded activities** with **USD 22.00 billion** of approved GCF financing.

| Finding | Evidence |
|---|---|
| A few large projects pull the mean far above the median | Mean USD 58.1 M, median USD 34.0 M |
| Cross-cutting projects have the largest total, but mitigation projects are the largest individually | Totals: cross-cutting USD 9.67 bn, adaptation 6.27 bn, mitigation 6.06 bn. Medians: mitigation USD 52.5 M (n=77), cross-cutting 39.5 M (n=131), adaptation 25.0 M (n=171) |
| Simplified-approval (SAP) projects are much smaller than standard (PAP) ones | Median USD 10.0 M (n=69) against 39.6 M (n=310) |
| Private-sector projects are larger than public-sector ones | Median USD 52.5 M (n=87) against 29.9 M (n=292) |
| Africa has the largest regional total | USD 8.28 bn, ahead of Asia and the Pacific (6.14 bn), Latin America and the Caribbean (5.12 bn) and Eastern Europe, Central Asia and the Middle East (2.46 bn) |
| Brazil and India lead on country-level financing | USD 1.05 bn and USD 1.04 bn, then Indonesia (0.63 bn) |
| Financing does not differ clearly across board meetings | See the table below |

These describe how approved financing is distributed. They are not evidence of climate outcomes, effectiveness or cause.

## Statistical tests

Kruskal-Wallis H-tests compare financing distributions across groups. p-values are adjusted for the four tests together with the Holm method.

| Comparison | Groups | H | p-value | Effect size (epsilon-squared) | Holm-adjusted p |
|---|---|---|---|---|---|
| Climate theme | 3 | 49.5 | 1.8e-11 | 0.13 | 5.4e-11 |
| Modality (PAP vs SAP) | 2 | 110.6 | 7.1e-26 | 0.29 | 2.8e-25 |
| Sector (public vs private) | 2 | 23.1 | 1.5e-06 | 0.06 | 3.1e-06 |
| Board meeting (approval cohort) | 33 | 43.5 | 0.085 | 0.03 | 0.085 |

How to read this:

- A small p-value says at least one group differs, not which one. Pairwise comparisons are listed under future work.
- Epsilon-squared shows how large the difference is. As a rough guide, 0.01 is small, 0.06 medium and 0.14 large. Modality has a large effect, theme a moderate-to-large one, sector a medium one.
- With two groups, Kruskal-Wallis gives the same answer as a Mann-Whitney test.
- `bm` in the GCF data is the **board meeting** at which a project was approved (B.11 to B.46), not a business-model category. Four of the 33 board-meeting groups have fewer than 5 projects, so that result needs caution.
- Statistical significance does not establish cause or practical importance.

## Built with

Python, pandas, SciPy and statsmodels for analysis; Matplotlib, Seaborn and Plotly for charts; Streamlit for the dashboard; Git and GitHub for version control.

## Limitations

- Approved financing is not disbursement. The public exports contain no project-level disbursement or dates.
- Financing alone says nothing about emissions reduced, adaptation achieved or value for money.
- Group differences are descriptive. Themes, modalities, sectors and regions differ in many ways at once, so none of these differences can be read as an effect.
- The `Project Size` label in the export does not follow GCF-financing bands for about 43% of projects, so it is not used as a measure.
- Data reflects the portfolio on the download date and will change.

## Run it locally

```bash
git clone https://github.com/swarnimasingh889-create/gcf-portfolio-explorer.git
cd gcf-portfolio-explorer
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- macOS or Linux: `source .venv/bin/activate`

Run the dashboard (uses the cleaned data already in the repo):

```bash
pip install -r requirements.txt
streamlit run dashboard/app.py
```

Reproduce the analysis from the raw exports:

```bash
python src/clean_data.py
python src/comparative_analysis.py
```

Put the four Excel exports in `data/raw/`, either named `gcf_projects.xlsx`, `gcf_entities.xlsx`, `gcf_countries.xlsx` and `gcf_readiness.xlsx`, or with their original `ODL-Export-<name>-<number>.xlsx` names. The cleaning script stops with a clear error if a file is missing. The dashboard opens at <http://localhost:8501>.

## Project structure

```
gcf-portfolio-explorer/
├── data/
│   ├── raw/              original exports from the Open Data Library
│   └── processed/        cleaned tables (projects, entities, countries, readiness)
├── dashboard/app.py      Streamlit dashboard
├── images/               dashboard screenshots
├── reports/              cleaning and test outputs (summary, missing values,
│                         reconciliation, group tables, boxplots, test results)
├── src/                  cleaning, EDA, comparative, country, regional and summary scripts
├── requirements.txt      Python dependencies
└── README.md
```

## Future work

- Pairwise post-hoc comparisons (for example Dunn's test) with multiple-comparison adjustment.
- Compare Direct Access Entities with other entities, and track how the portfolio changes across board meetings.
- Analyse readiness-grant progress by approval cohort, comparing grants of similar age.
- Extract structured fields from public GCF evaluation documents and report extraction accuracy against hand-labelled examples.
- Make the regional view respond to the dashboard filters, and deploy the dashboard online.

## Author

**Swarnima Singh**, MSc Data Science. Interested in applied machine learning and data analysis for climate and geospatial problems.
GitHub: [swarnimasingh889-create](https://github.com/swarnimasingh889-create)