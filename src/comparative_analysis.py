from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

# Project paths
ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "processed" / "projects_cleaned.csv"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

# Load data
df = pd.read_csv(DATA_PATH)

# Standardise column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(r"[^a-z0-9]+", "_", regex=True)
    .str.strip("_")
)

print("Available columns:", df.columns.tolist())

# Identify required columns
aliases = {
    "financing": ["fa_financing", "project_financing", "financing"],
    "theme": ["theme"],
    "sector": ["bm", "business_model", "sector"],
    "modality": ["modality"]
}

selected = {}
for key, candidates in aliases.items():
    match = next((c for c in candidates if c in df.columns), None)
    if match is None:
        raise ValueError(
            f"Could not identify {key}. Available columns: {df.columns.tolist()}"
        )
    selected[key] = match

financing_col = selected["financing"]

# Convert financing to numeric; retain genuine zero values
df[financing_col] = pd.to_numeric(
    df[financing_col], errors="coerce"
)

# Remove rows only when financing is unavailable or invalid
analysis_df = df.dropna(subset=[financing_col]).copy()

# Descriptive comparison
def compare_groups(data, category_col, label):
    valid = data.dropna(subset=[category_col]).copy()
    valid[category_col] = valid[category_col].astype(str).str.strip()
    valid = valid[valid[category_col] != ""]

    summary = (
        valid.groupby(category_col)[financing_col]
        .agg(
            project_count="count",
            total_financing="sum",
            mean_financing="mean",
            median_financing="median",
            standard_deviation="std"
        )
        .sort_values("median_financing", ascending=False)
    )

    summary.to_csv(REPORTS / f"{label}_comparison.csv")

    # Boxplot: retain potential outliers
    plt.figure(figsize=(10, 6))
    valid.boxplot(column=financing_col, by=category_col, rot=25)
    plt.title(f"Project Financing by {label.title()}")
    plt.suptitle("")
    plt.xlabel(label.title())
    plt.ylabel("Financing (source units)")
    plt.tight_layout()
    plt.savefig(REPORTS / f"{label}_boxplot.png", dpi=300)
    plt.close()

    # Statistical test: compare distributions
    groups = [
        group[financing_col].values
        for _, group in valid.groupby(category_col)
        if len(group) >= 2
    ]

    if len(groups) >= 2:
        test = stats.kruskal(*groups)
        result = {
            "comparison": label,
            "test": "Kruskal-Wallis",
            "statistic": test.statistic,
            "p_value": test.pvalue,
            "groups_tested": len(groups)
        }
    else:
        result = {
            "comparison": label,
            "test": "Not performed",
            "statistic": None,
            "p_value": None,
            "groups_tested": len(groups)
        }

    print(f"\n{label.upper()} COMPARISON")
    print(summary.round(2))
    print("\nStatistical test:", result)

    return result


# Run three comparisons
results = []

results.append(
    compare_groups(analysis_df, selected["theme"], "theme")
)

results.append(
    compare_groups(analysis_df, selected["sector"], "sector_or_bm")
)

results.append(
    compare_groups(analysis_df, selected["modality"], "modality")
)

# Save statistical test results
pd.DataFrame(results).to_csv(
    REPORTS / "statistical_test_results.csv",
    index=False
)

print("\nComparative analysis completed successfully.")
print("Results saved in the reports folder.")