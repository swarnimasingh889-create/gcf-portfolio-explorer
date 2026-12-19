🌍 GCF Climate Finance Portfolio Explorer

An interactive data analytics project exploring the Green Climate Fund's funded-activity portfolio.

""Python" (https://img.shields.io/badge/Python-3.10%2B-blue)" (https://www.python.org/)
""Streamlit" (https://img.shields.io/badge/Dashboard-Streamlit-FF4B4B)" (https://streamlit.io/)
""Pandas" (https://img.shields.io/badge/Data-Pandas-150458)" (https://pandas.pydata.org/)
""Status" (https://img.shields.io/badge/Project-Completed-success)"

---

📌 Project Overview

Climate finance plays an important role in helping developing countries address climate change. Understanding how funding is distributed across climate themes, countries, regions and financing modalities can provide valuable insights into the structure of climate finance portfolios.

The GCF Climate Finance Portfolio Explorer is an independent data analytics project that examines publicly available data from the Green Climate Fund (GCF) Open Data Library.

Using Python, statistical analysis and interactive visualisation, the project explores portfolio financing patterns and presents key findings through a Streamlit dashboard.

«Disclaimer: This is an independent analysis of publicly available portfolio data. It is not an official GCF evaluation and does not measure the climate impact or effectiveness of funded projects.»

🎯 Project Objectives

- Examine the distribution of GCF financing across climate themes.
- Compare financing across funding modalities.
- Analyse country-level and regional financing patterns.
- Investigate differences in financing distributions using non-parametric statistical tests.
- Build an interactive dashboard to communicate portfolio insights.

📊 Dashboard Preview

1. Portfolio Overview

An overview of the funded-activity portfolio, including the number of activities, total financing, average financing and median financing.

"Portfolio Overview" (images/portfolio-overview.png)

2. Financing by Climate Theme

Explores how recorded financing is distributed across adaptation, cross-cutting and mitigation activities.

"Financing by Climate Theme" (images/climate-theme-analysis.png)

3. Geographical Distribution

Compares funded-activity financing across GCF regions to identify geographical patterns in the portfolio.

"Geographical Distribution" (images/regional-distribution.png)

4. Top 10 Countries by Financing

Highlights the ten countries with the highest recorded funded-activity financing in the country-level dataset.

"Top 10 Countries by Financing" (images/top-10-countries.png)

📁 Dataset

The project uses publicly available exports from the Green Climate Fund Open Data Library.

Datasets used:

- Funded projects
- Accredited entities
- Countries
- Readiness activities

The main portfolio analysis focuses on funded projects and country-level financing data. The readiness dataset is treated separately because it represents a different programme activity.

Data source: "Green Climate Fund Open Data Library" (https://data.greenclimate.fund/)

🛠️ Tools and Technologies

Category| Tools
Programming| Python
Data manipulation| Pandas, NumPy
Data visualisation| Matplotlib, Seaborn, Plotly
Statistical analysis| SciPy
Interactive dashboard| Streamlit
Development| VS Code
Version control| Git, GitHub

⚙️ Data Analysis Workflow

1. Data loading and initial inspection.
2. Data cleaning and column standardisation.
3. Missing-value and duplicate-record assessment.
4. Exploratory data analysis.
5. Financing distribution analysis.
6. Comparative analysis by climate theme, business model category and modality.
7. Country-level and regional analysis.
8. Kruskal–Wallis statistical testing.
9. Interactive dashboard development.

🔍 Key Findings

The current project analysis covers 379 funded activities.

- Total recorded funded-activity financing is approximately 22.00 billion in the source dataset's reported units.
- Financing is positively skewed, with the mean exceeding the median.
- Adaptation, cross-cutting and mitigation activities exhibit different financing