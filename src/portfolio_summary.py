from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
REPORTS = ROOT / "reports"

REPORTS.mkdir(exist_ok=True)

# Load cleaned datasets
projects = pd.read_csv(DATA / "projects_cleaned.csv")
countries = pd.read_csv(DATA / "countries_cleaned.csv")
entities = pd.read_csv(DATA / "entities_cleaned.csv")

# Convert financing columns to numeric
for df, column in [
    (projects, "fa_financing"),
    (countries, "fa_financing")
]:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Overall portfolio indicators
summary = pd.DataFrame({
    "Metric": [
        "Total funded activities",
        "Total countries",
        "Total entities",
        "Total project financing",
        "Average project financing",
        "Median project financing"
    ],
    "Value": [
        len(projects),
        countries["country_name"].nunique(),
        entities["entity"].nunique(),
        projects["fa_financing"].sum(),
        projects["fa_financing"].mean(),
        projects["fa_financing"].median()
    ]
})

summary.to_csv(REPORTS / "portfolio_summary.csv", index=False)

# Theme-level summary
theme_summary = (
    projects.groupby("theme")["fa_financing"]
    .agg(["count", "sum", "mean", "median"])
    .reset_index()
)

theme_summary.to_csv(REPORTS / "theme_summary.csv", index=False)

# Sector-level summary
sector_summary = (
    projects.groupby("bm")["fa_financing"]
    .agg(["count", "sum", "mean", "median"])
    .reset_index()
)

sector_summary.to_csv(REPORTS / "sector_summary.csv", index=False)

# Modality-level summary
modality_summary = (
    projects.groupby("modality")["fa_financing"]
    .agg(["count", "sum", "mean", "median"])
    .reset_index()
)

modality_summary.to_csv(REPORTS / "modality_summary.csv", index=False)

# Country-level summary
country_summary = (
    countries.sort_values("fa_financing", ascending=False)
    [["country_name", "region", "fa", "fa_financing"]]
)

country_summary.to_csv(REPORTS / "country_summary.csv", index=False)

print("\nPORTFOLIO SUMMARY")
print(summary.to_string(index=False))

print("\nAll summary files saved successfully.")