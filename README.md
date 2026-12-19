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
Development| VS Code, Jupyter Notebook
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
- Adaptation, cross-cutting and mitigation activities exhibit different financing distributions.
- The Kruskal–Wallis test indicates statistically significant differences across climate themes and funding modalities.
- The business model category comparison does not show statistically significant differences at the 5% significance level.
- Africa has the largest regional financing total in the country-level analysis.
- Brazil and India are among the countries with the highest recorded financing.

These findings describe portfolio financing patterns. They should not be interpreted as evidence of climate outcomes, project effectiveness or causal relationships.

📈 Statistical Methods

The Kruskal–Wallis H-test is used to compare financing distributions across independent groups.

- A p-value below 0.05 is interpreted as evidence that at least one group distribution differs.
- The test does not identify which specific groups differ.
- Pairwise post-hoc testing would be required for further group comparisons.
- Statistical significance does not establish causation or practical importance.

🚀 Running the Project Locally

1. Clone the repository

git clone https://github.com/swarnimasingh889-create/gcf-portfolio-explorer.git
cd gcf-portfolio-explorer

2. Create a virtual environment

python -m venv .venv

3. Activate the environment

Windows PowerShell:

.venv\Scripts\Activate.ps1

4. Install dependencies

pip install -r requirements.txt

5. Launch the dashboard

streamlit run dashboard/app.py

The dashboard will open in your browser, usually at "http://localhost:8501".

📂 Project Structure

gcf-portfolio-explorer/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── dashboard/
│   └── app.py
│
├── images/
│   ├── portfolio-overview.png
│   ├── climate-theme-analysis.png
│   ├── regional-distribution.png
│   └── top-10-countries.png
│
├── notebooks/
│
├── reports/
│
├── src/
│   ├── clean_data.py
│   ├── eda.py
│   ├── comparative_analysis.py
│   ├── country_analysis.py
│   ├── regional_analysis.py
│   └── portfolio_summary.py
│
├── requirements.txt
├── README.md
└── .gitignore

⚠️ Limitations

- The analysis reflects publicly available data at the time of collection.
- Recorded financing should not automatically be interpreted as actual disbursement.
- Financing amounts alone do not measure emissions reductions, adaptation outcomes or project effectiveness.
- Differences between groups do not establish causal relationships.
- Project-level outcome data and evaluation evidence would be required to assess climate impact.

🔮 Future Improvements

- Incorporate reliable project-level climate outcome indicators.
- Add pairwise post-hoc statistical comparisons.
- Explore relationships between financing and project characteristics.
- Extract structured information from publicly available project evaluation documents.
- Improve dashboard interactivity and deploy the application online.

👩‍💻 Author

Developed as an independent data analytics portfolio project focused on climate finance, statistical analysis, data visualisation and evidence-based decision-making.

GitHub Repository: "gcf-portfolio-explorer" (https://github.com/swarnimasingh889-create/gcf-portfolio-explorer)