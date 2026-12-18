from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"

st.set_page_config(
    page_title="GCF Portfolio Explorer",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Green Climate Fund Portfolio Explorer")
st.markdown(
    "An exploratory analysis of GCF funded activities, "
    "financing patterns and geographical distribution."
)

@st.cache_data
def load_data():
    projects = pd.read_csv(DATA / "projects_cleaned.csv")
    countries = pd.read_csv(DATA / "countries_cleaned.csv")

    projects["fa_financing"] = pd.to_numeric(
        projects["fa_financing"], errors="coerce"
    )
    countries["fa_financing"] = pd.to_numeric(
        countries["fa_financing"], errors="coerce"
    )

    return projects, countries

projects, countries = load_data()

# Sidebar filters
st.sidebar.header("Portfolio filters")

themes = sorted(projects["theme"].dropna().unique())
selected_themes = st.sidebar.multiselect(
    "Select climate theme",
    themes,
    default=themes
)

modalities = sorted(projects["modality"].dropna().unique())
selected_modalities = st.sidebar.multiselect(
    "Select modality",
    modalities,
    default=modalities
)

filtered = projects[
    projects["theme"].isin(selected_themes)
    & projects["modality"].isin(selected_modalities)
].copy()

# Key indicators
st.subheader("Portfolio overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Funded activities", f"{len(filtered):,}")
c2.metric(
    "Total financing",
    f"${filtered['fa_financing'].sum() / 1e9:.2f}B"
)
c3.metric(
    "Average financing",
    f"${filtered['fa_financing'].mean() / 1e6:.1f}M"
)
c4.metric(
    "Median financing",
    f"${filtered['fa_financing'].median() / 1e6:.1f}M"
)

st.divider()

# Theme analysis
st.subheader("Financing by climate theme")

theme_data = (
    filtered.groupby("theme", as_index=False)
    .agg(
        activities=("fa_financing", "count"),
        total_financing=("fa_financing", "sum")
    )
)

fig_theme = px.bar(
    theme_data,
    x="theme",
    y="total_financing",
    color="theme",
    title="Total financing by climate theme",
    labels={
        "theme": "Climate theme",
        "total_financing": "Financing"
    }
)

st.plotly_chart(fig_theme, width="stretch")

# Modality analysis
st.subheader("Financing by modality")

modality_data = (
    filtered.groupby("modality", as_index=False)
    .agg(
        activities=("fa_financing", "count"),
        total_financing=("fa_financing", "sum")
    )
)

fig_modality = px.bar(
    modality_data,
    x="modality",
    y="total_financing",
    color="modality",
    title="Total financing by modality"
)

st.plotly_chart(fig_theme, width="stretch")

# Regional analysis
st.subheader("Regional financing comparison")

regional_data = (
    countries.groupby("region", as_index=False)
    .agg(
        total_financing=("fa_financing", "sum"),
        country_count=("country_name", "nunique")
    )
)

fig_region = px.bar(
    regional_data,
    x="region",
    y="total_financing",
    color="region",
    title="Funded-activity financing by region",
    labels={
        "region": "Region",
        "total_financing": "Financing"
    }
)

st.plotly_chart(fig_theme, width="stretch")

# Country analysis
st.subheader("Geographical distribution")

top_countries = (
    countries.sort_values("fa_financing", ascending=False)
    .head(10)
)

fig_country = px.bar(
    top_countries,
    x="fa_financing",
    y="country_name",
    orientation="h",
    title="Top 10 countries by funded-activity financing",
    labels={
        "fa_financing": "Financing",
        "country_name": "Country"
    }
)

fig_country.update_layout(yaxis={"categoryorder": "total ascending"})

st.plotly_chart(fig_theme, width="stretch")

# Data table
st.subheader("Filtered project records")

st.plotly_chart(fig_theme, width="stretch")

st.caption(
    "Source: GCF Open Data Library. "
    "Figures represent recorded portfolio financing, "
    "not independently measured climate outcomes."
)