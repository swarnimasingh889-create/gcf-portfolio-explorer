"""Compare project financing across groups (theme, modality, sector, board meeting).

For each grouping: descriptive table, boxplot (log scale), Kruskal-Wallis test,
effect size (epsilon-squared) and a Holm adjustment across all tests.

Note: in the GCF exports the column `bm` is the BOARD MEETING at which the project
was approved (for example B.14). It is not a business-model category.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "processed" / "projects_cleaned.csv"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

FINANCING = "fa_financing"          # GCF financing, USD
COMPARISONS = {                     # label -> column in the cleaned projects file
    "theme": "theme",
    "modality": "modality",
    "sector": "sector",             # Public or Private
    "board_meeting": "bm",          # approval cohort
}

df = pd.read_csv(DATA_PATH)
missing_cols = [c for c in [FINANCING, *COMPARISONS.values()] if c not in df.columns]
if missing_cols:
    raise ValueError(f"Columns not found in {DATA_PATH.name}: {missing_cols}. Available: {list(df.columns)}")

df[FINANCING] = pd.to_numeric(df[FINANCING], errors="coerce")
dropped = int(df[FINANCING].isna().sum())
analysis_df = df.dropna(subset=[FINANCING]).copy()
print(f"{len(analysis_df)} projects analysed; {dropped} dropped for missing financing.")


def compare_groups(data, column, label):
    valid = data.dropna(subset=[column]).copy()
    valid[column] = valid[column].astype(str).str.strip()

    summary = (
        valid.groupby(column)[FINANCING]
        .agg(project_count="count", total_usd="sum", mean_usd="mean",
             median_usd="median", std_usd="std")
        .sort_values("median_usd", ascending=False)
    )
    summary.to_csv(REPORTS / f"{label}_comparison.csv")

    # Boxplot on a log scale because financing is strongly right-skewed
    ax = valid.boxplot(column=FINANCING, by=column, rot=45, figsize=(10, 6))
    ax.set_yscale("log")
    plt.title(f"Project financing by {label.replace('_', ' ')}")
    plt.suptitle("")
    plt.xlabel(label.replace("_", " ").title())
    plt.ylabel("GCF financing (USD, log scale)")
    plt.tight_layout()
    plt.savefig(REPORTS / f"{label}_boxplot.png", dpi=300)
    plt.close()

    groups = [g[FINANCING].values for _, g in valid.groupby(column)]
    sizes = [len(g) for g in groups]
    result = {"comparison": label, "grouping_column": column, "n_projects": len(valid),
              "groups_tested": len(groups), "smallest_group": min(sizes),
              "groups_with_fewer_than_5": sum(s < 5 for s in sizes)}

    if len(groups) >= 2:
        H, p = stats.kruskal(*groups)
        k, n = len(groups), len(valid)
        result.update(test="Kruskal-Wallis", statistic=H, H=H, p_value=p, epsilon_squared=(H - k + 1) / (n - k))
    else:
        result.update(test="Not performed", statistic=None, H=None, p_value=None, epsilon_squared=None)

    notes = []
    if len(groups) == 2:
        notes.append("Two groups: equivalent to a Mann-Whitney test.")
    if result["groups_with_fewer_than_5"] > 0:
        notes.append("Some groups have fewer than 5 projects; interpret with caution.")
    result["note"] = " ".join(notes)

    print(f"\n{label.upper()}\n{(summary / 1).round(0).to_string()}\n{result}")
    return result


results = [compare_groups(analysis_df, col, label) for label, col in COMPARISONS.items()]
results_df = pd.DataFrame(results)

# Holm adjustment across all tests run here
tested = results_df["p_value"].notna()
reject, adjusted, _, _ = multipletests(results_df.loc[tested, "p_value"], method="holm")
results_df.loc[tested, "holm_adjusted_p"] = adjusted
results_df.loc[tested, "significant_at_5pct_after_holm"] = reject

results_df.to_csv(REPORTS / "statistical_test_results.csv", index=False)
print("\nSTATISTICAL TESTS\n", results_df[["comparison", "groups_tested", "H", "p_value",
      "epsilon_squared", "holm_adjusted_p", "significant_at_5pct_after_holm"]].to_string(index=False, float_format=lambda x: f"{x:.3g}"))
print("\nComparative analysis completed. Results saved in", REPORTS)