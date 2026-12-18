import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Load country dataset
countries = pd.read_csv(
    ROOT / "data" / "processed" / "countries_cleaned.csv"
)

# Select top 10 countries by funded activity financing
top_countries = (
    countries
    .sort_values("fa_financing", ascending=False)
    .head(10)
)

print("\nTOP 10 COUNTRIES BY FUNDED ACTIVITY FINANCING")
print(
    top_countries[
        ["country_name", "region", "fa", "fa_financing"]
    ].to_string(index=False)
)

# Regional financing summary
regional_summary = (
    countries.groupby("region")
    .agg(
        country_count=("country_name", "count"),
        total_financing=("fa_financing", "sum"),
        mean_financing=("fa_financing", "mean"),
        median_financing=("fa_financing", "median")
    )
    .sort_values("total_financing", ascending=False)
)

print("\nREGIONAL FINANCING SUMMARY")
print(regional_summary)

# Plot top 10 countries
plt.figure(figsize=(12, 7))

sns.barplot(
    data=top_countries,
    x="fa_financing",
    y="country_name",
    hue="country_name",
    palette="viridis",
    legend=False
)

plt.title("Top 10 Countries by GCF Funded Activity Financing")
plt.xlabel("Funded Activity Financing")
plt.ylabel("Country")
plt.tight_layout()

output = ROOT / "reports" / "top_10_countries.png"
plt.savefig(output, dpi=300)
plt.close()

print(f"\nChart saved to: {output}")

print("\nDATA QUALITY CHECK")

print("\nMissing values:")
print(countries.isnull().sum())

print("\nDuplicate rows:")
print(countries.duplicated().sum())

print("\nNon-eligible countries:")
print(
    countries.loc[
        countries["region"] == "Non-Eligible",
        ["country_name", "region", "fa", "fa_financing"]
    ]
)

print("\nFinancing summary:")
print(countries["fa_financing"].describe())
print("\nSCRIPT COMPLETED SUCCESSFULLY")