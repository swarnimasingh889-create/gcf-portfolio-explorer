from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px
from scipy.stats import kruskal


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"

st.set_page_config(
    page_title="GCF Portfolio Explorer",
    page_icon="🌍",
    layout="wide"
)


# --------------------------------------------------
# 2. LOAD AND PREPARE DATA
# --------------------------------------------------

@st.cache_data
def load_data():

    projects = pd.read_csv(
        DATA / "projects_cleaned.csv"
    )

    countries = pd.read_csv(
        DATA / "countries_cleaned.csv"
    )

    # Convert financing columns to numeric
    projects["fa_financing"] = pd.to_numeric(
        projects["fa_financing"],
        errors="coerce"
    )

    countries["fa_financing"] = pd.to_numeric(
        countries["fa_financing"],
        errors="coerce"
    )

    return projects, countries


projects, countries = load_data()


# --------------------------------------------------
# 3. TITLE AND DESCRIPTION
# --------------------------------------------------

st.title("🌍 Green Climate Fund Portfolio Explorer")

st.markdown(
    """
    An exploratory data analysis of the Green Climate Fund's
    funded activities, financing patterns and geographical
    distribution.

    **Data source:** GCF Open Data Library
    """
)


# --------------------------------------------------
# 4. SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Portfolio Filters")

themes = sorted(
    projects["theme"].dropna().unique().tolist()
)

selected_themes = st.sidebar.multiselect(
    "Select climate theme",
    options=themes,
    default=themes
)

modalities = sorted(
    projects["modality"].dropna().unique().tolist()
)

selected_modalities = st.sidebar.multiselect(
    "Select modality",
    options=modalities,
    default=modalities
)

# Apply filters
filtered = projects[
    projects["theme"].isin(selected_themes)
    & projects["modality"].isin(selected_modalities)
].copy()


# --------------------------------------------------
# 5. PORTFOLIO OVERVIEW
# --------------------------------------------------

st.header("Portfolio Overview")

col1, col2, col3, col4 = st.columns(4)

total_activities = len(filtered)

total_financing = filtered["fa_financing"].sum()

average_financing = filtered["fa_financing"].mean()

median_financing = filtered["fa_financing"].median()

col1.metric(
    "Funded Activities",
    f"{total_activities:,}"
)

col2.metric(
    "Total Financing",
    f"${total_financing / 1e9:.2f}B"
)

col3.metric(
    "Average Financing",
    f"${average_financing / 1e6:.1f}M"
)

col4.metric(
    "Median Financing",
    f"${median_financing / 1e6:.1f}M"
)


st.divider()


# --------------------------------------------------
# 6. FINANCING BY CLIMATE THEME
# --------------------------------------------------

st.header("Financing by Climate Theme")

theme_data = (
    filtered.groupby("theme", as_index=False)
    .agg(
        activities=("fa_financing", "size"),
        total_financing=("fa_financing", "sum")
    )
)

if not theme_data.empty:

    fig_theme = px.bar(
        theme_data,
        x="theme",
        y="total_financing",
        color="theme",
        title="Total Financing by Climate Theme",
        labels={
            "theme": "Climate Theme",
            "total_financing": "Financing (USD)"
        }
    )

    st.plotly_chart(
        fig_theme,
        width="stretch",
        key="theme_chart"
    )

else:
    st.info("No data available for the selected filters.")


# --------------------------------------------------
# 7. FINANCING BY MODALITY
# --------------------------------------------------

st.header("Financing by Modality")

modality_data = (
    filtered.groupby("modality", as_index=False)
    .agg(
        activities=("fa_financing", "size"),
        total_financing=("fa_financing", "sum")
    )
)

if not modality_data.empty:

    fig_modality = px.bar(
        modality_data,
        x="modality",
        y="total_financing",
        color="modality",
        title="Total Financing by Modality",
        labels={
            "modality": "Modality",
            "total_financing": "Financing (USD)"
        }
    )

    st.plotly_chart(
        fig_modality,
        width="stretch",
        key="modality_chart"
    )

else:
    st.info("No modality data available.")


# --------------------------------------------------
# 8. REGIONAL FINANCING ANALYSIS
# --------------------------------------------------

st.divider()

st.header("Geographical Distribution")

regional_data = (
    countries.groupby("region", as_index=False)
    .agg(
        country_count=("country_name", "nunique"),
        total_financing=("fa_financing", "sum")
    )
    .sort_values(
        "total_financing",
        ascending=False
    )
)

fig_region = px.bar(
    regional_data,
    x="region",
    y="total_financing",
    color="region",
    title="Funded-Activity Financing by Region",
    labels={
        "region": "Region",
        "total_financing": "Financing (USD)"
    }
)

st.plotly_chart(
    fig_region,
    width="stretch",
    key="regional_chart"
)

st.subheader("Regional Summary")

st.dataframe(
    regional_data,
    width="stretch",
    hide_index=True
)


# --------------------------------------------------
# 9. TOP 10 COUNTRIES
# --------------------------------------------------

st.subheader("Top 10 Countries by Financing")

top_countries = (
    countries.sort_values(
        "fa_financing",
        ascending=False
    )
    .head(10)
    .copy()
)

fig_country = px.bar(
    top_countries,
    x="fa_financing",
    y="country_name",
    orientation="h",
    title="Top 10 Countries by Funded-Activity Financing",
    labels={
        "fa_financing": "Financing (USD)",
        "country_name": "Country"
    }
)

fig_country.update_layout(
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(
    fig_country,
    width="stretch",
    key="country_chart"
)


# --------------------------------------------------
# 10. STATISTICAL ANALYSIS
# --------------------------------------------------

st.divider()

st.header("Statistical Analysis")

st.markdown(
    """
    The Kruskal–Wallis H-test is used to examine whether
    financing distributions differ across independent groups.

    It is a non-parametric alternative to one-way ANOVA.
    """
)


def perform_kruskal_test(data, column):

    test_data = data[[column, "fa_financing"]].dropna()

    groups = [
        group["fa_financing"].values
        for _, group in test_data.groupby(column)
        if len(group) > 0
    ]

    if len(groups) < 2:
        return None, None, len(groups)

    statistic, p_value = kruskal(*groups)

    return statistic, p_value, len(groups)


comparisons = {
    "Climate Theme": "theme",
    "Board meeting (approval cohort)": "bm",
    "Modality": "modality"
}

results = []

for label, column in comparisons.items():

    statistic, p_value, group_count = perform_kruskal_test(
        projects,
        column
    )

    if p_value is not None:

        results.append({
            "Comparison": label,
            "Number of Groups": group_count,
            "H Statistic": statistic,
            "P-value": p_value,
            "Significant at 5%": (
                "Yes" if p_value < 0.05 else "No"
            )
        })

    else:

        results.append({
            "Comparison": label,
            "Number of Groups": group_count,
            "H Statistic": None,
            "P-value": None,
            "Significant at 5%": "Not available"
        })


statistical_results = pd.DataFrame(results)

st.dataframe(
    statistical_results,
    width="stretch",
    hide_index=True
)

st.markdown(
    """
    **Interpretation**

    - A p-value below 0.05 indicates evidence that at least
      one group's financing distribution differs.
    - A p-value above 0.05 means there is insufficient
      evidence to reject the null hypothesis at the 5% level.
    - The test does not identify which specific groups differ.
    - Statistical significance does not establish causation
      or practical importance.

    Pairwise post-hoc testing would be needed to identify
    specific group differences.
    """
)


# --------------------------------------------------
# 11. METHODOLOGY AND LIMITATIONS
# --------------------------------------------------

st.divider()

st.header("Methodology and Data Limitations")

with st.expander("View methodology and limitations"):

    st.markdown(
        """
        ### Data source

        GCF Open Data Library datasets covering funded
        activities, entities, countries and readiness.

        ### Data preparation

        - Standardised column names.
        - Removed exact duplicate records.
        - Converted blank text values into missing values.
        - Preserved missing values rather than filling them
          without justification.
        - Converted financing fields to numeric values.

        ### Analytical methods

        - Descriptive statistics.
        - Financing distribution analysis.
        - Climate theme comparisons.
        - Modality comparisons.
        - Country-level and regional analysis.
        - Kruskal–Wallis statistical testing.
        - Interactive visualisation using Plotly and Streamlit.

        ### Limitations

        - Financing is an input indicator, not a direct
          measure of climate impact.
        - Portfolio-level comparisons do not establish causality.
        - Differences in project size, context and implementation
          can influence financing patterns.
        - Statistical significance does not imply practical
          significance.
        - Further project-level outcome data would be required
          to assess climate effectiveness.
        """
    )


# --------------------------------------------------
# 12. FILTERED PROJECT RECORDS
# --------------------------------------------------

st.divider()

st.header("Filtered Project Records")

st.write(
    f"Showing {len(filtered):,} activities "
    "based on the selected filters."
)

st.dataframe(
    filtered,
    width="stretch",
    hide_index=True
)


# --------------------------------------------------
# 13. FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "GCF Portfolio Explorer | Independent exploratory "
    "data analysis using publicly available GCF data."
)

st.caption(
    "Financing figures represent recorded funded-activity "
    "financing and should not be interpreted as measured "
    "climate outcomes or disbursements."
)