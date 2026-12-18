GCF Climate Finance Portfolio Explorer

An interactive data analytics project exploring the Green Climate Fund (GCF) portfolio using publicly available Open Data Library datasets.

Project Overview

Climate finance plays an important role in supporting developing countries in addressing climate change. Understanding how funding is distributed across climate themes, countries, regions, and financing modalities can provide useful insights into the structure of a climate finance portfolio.

This project uses Python and data visualisation to explore the GCF funded-activity portfolio and present key findings through an interactive Streamlit dashboard.

Important: This is an independent analysis of publicly available portfolio data. It is not an official GCF evaluation or an assessment of climate impact.

Project Objectives

- Examine the distribution of GCF financing across climate themes.
- Compare financing across funding modalities.
- Analyse country-level and regional financing patterns.
- Explore differences in financing distributions using non-parametric statistical tests.
- Develop an interactive dashboard to communicate findings.

Dataset

The project uses publicly available GCF Open Data Library exports:

- Funded projects
- Accredited entities
- Countries
- Readiness activities

The main portfolio analysis focuses on funded projects and country-level financing data. The readiness dataset is treated separately.

Source: "Green Climate Fund Open Data Library" (https://data.greenclimate.fund/)

Tools and Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Plotly
- SciPy
- Streamlit
- Git and GitHub

Data Analysis Workflow

1. Data loading and initial inspection.
2. Data cleaning and standardisation.
3. Missing-value and duplicate-record assessment.
4. Exploratory data analysis.
5. Financing distribution analysis.
6. Comparative analysis by climate theme, business model category and modality.
7. Country-level and regional analysis.
8. Kruskal–Wallis statistical testing.
9. Interactive dashboard development.

Key Findings

The current project analysis covers 379 funded activities.

- Total recorded funded-activity financing is approximately 22.00 billion in the source dataset's reported units.
- The financing distribution is positively skewed, with the mean exceeding the median.
- Adaptation, cross-cutting and mitigation activities show different financing distributions.
- The Kruskal–Wallis test indicates statistically significant differences across climate themes and modalities.
- The business model category comparison does not show statistically significant differences at the 5% significance level.
- Africa has the largest regional financing total in the country-level analysis.
- Brazil and India are among the countries with the highest recorded financing.

These are descriptive portfolio findings, not evidence of climate outcomes or causal effects.

Statistical Methods

The Kruskal–Wallis H-test is used to compare financing distributions across independent groups.

A p-value below 0.05 is interpreted as evidence that at least one group distribution differs. The test does not identify which specific groups differ. Pairwise post-hoc testing would be required for that.

Statistical significance does not establish causation or practical importance.

Interactive Dashboard

The Streamlit dashboard includes:

- Portfolio overview and summary metrics
- Financing by climate theme
- Financing by modality
- Regional financing analysis
- Top 10 countries by financing
- Statistical analysis and interpretation
- Methodology and limitations
- Filtered project records

Project Structure

gcf-portfolio-explorer/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── dashboard/
│   └── app.py
│
├── src/
│   ├── clean_data.py
│   ├── eda.py
│   ├── comparative_analysis.py
│   ├── country_analysis.py
│   ├── regional_analysis.py
│   └── portfolio_summary.py
│
├── reports/
│
├── notebooks/
│
├── requirements.txt
├── README.md
└── .gitignore

How to Run the Project

Clone the repository:

git clone https://github.com/swarnimasingh889-create/gcf-portfolio-explorer.git
cd gcf-portfolio-explorer

Create and activate a virtual environment:

python -m venv .venv

On Windows PowerShell:

.venv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt

Launch the dashboard:

streamlit run dashboard/app.py

Limitations

- The analysis is based on publicly available portfolio data and reflects the exported dataset at the time of collection.
- Recorded financing should not be interpreted as actual disbursement unless the source explicitly defines it that way.
- Financing amounts alone do not measure emissions reductions, adaptation outcomes or project effectiveness.
- Differences between groups do not establish causal relationships.
- Further project-level outcome data and evaluation evidence would be needed to assess climate impact.

Future Improvements

- Analyse project-level climate outcome indicators where reliable data are available.
- Add pairwise post-hoc statistical comparisons.
- Explore relationships between financing and project characteristics.
- Integrate structured information from publicly available project evaluation documents.
- Improve dashboard interactivity and deployment.

Author

Developed as an independent data analytics portfolio project to explore climate finance, data analysis and evidence-based decision-making.