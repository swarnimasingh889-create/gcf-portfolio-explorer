from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
REPORTS = ROOT / "reports"

REPORTS.mkdir(exist_ok=True)

# Load country dataset
countries = pd.read_csv(DATA / "countries_cleaned.csv")

countries["fa_financing"] = pd.to_numeric(
    countries["fa_financing"], errors="coerce"
)

# Regional analysis
regional_summary = (
    countries.groupby("region", dropna=False)
    .agg(
        country_count=("country_name", "nunique"),
        total_financing=("fa_financing", "sum"),
        average_financing=("fa_financing", "mean"),
        median_financing=("fa_financing", "median")
    )
    .reset_index()
    .sort_values("total_financing", ascending=False)
)

# Calculate each region's share of total financing
total = regional_summary["total_financing"].sum()

regional_summary["financing_share_pct"] = (
    regional_summary["total_financing"] / total * 100
)

# Save results
regional_summary.to_csv(
    REPORTS / "regional_summary.csv",
    index=False
)

# Visualisation
plot_data = regional_summary.sort_values(
    "total_financing", ascending=True
)

plt.figure(figsize=(10, 6))
plt.barh(
    plot_data["region"].astype(str),
    plot_data["total_financing"] / 1e9
)

plt.xlabel("Funded-activity financing (USD billions)")
plt.ylabel("Region")
plt.title("GCF Financing Distribution Across Regions")
plt.tight_layout()

plt.savefig(
    REPORTS / "regional_financing.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nREGIONAL FINANCING ANALYSIS")
print(regional_summary.to_string(index=False))

print("\nRegional analysis completed successfully.")