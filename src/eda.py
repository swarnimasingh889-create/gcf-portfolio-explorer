from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "processed" / "projects_cleaned.csv"
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH)

# Convert financing and project size to numeric
for col in ["fa_financing", "project_size"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Descriptive statistics
print("\nPROJECT FINANCING SUMMARY")
print(df["fa_financing"].describe())

print("\nMean:", df["fa_financing"].mean())
print("Median:", df["fa_financing"].median())
print("Skewness:", df["fa_financing"].skew())

# Histogram
plt.figure(figsize=(9, 5))
sns.histplot(df["fa_financing"].dropna(), bins=30, kde=True)
plt.title("Distribution of GCF Project Financing")
plt.xlabel("Project Financing")
plt.ylabel("Number of Projects")
plt.tight_layout()
plt.savefig(REPORT_DIR / "financing_distribution.png", dpi=300)
plt.close()

# Boxplot
plt.figure(figsize=(10, 4))
sns.boxplot(x=df["fa_financing"].dropna())
plt.title("Project Financing: Potential Outliers")
plt.xlabel("Project Financing")
plt.tight_layout()
plt.savefig(REPORT_DIR / "financing_boxplot.png", dpi=300)
plt.close()