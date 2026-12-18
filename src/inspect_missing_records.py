import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "raw"

# Load Entities dataset
entities = pd.read_excel(DATA_DIR / "gcf_entities.xlsx")

print("\n--- ENTITIES: Missing BM records ---")

bm_missing = entities[entities["BM"].isna()]

print("Number of records:", len(bm_missing))
print(bm_missing[["Entity", "Name", "Country", "Type", "Stage", "BM"]].head(10))

print("\n--- ENTITIES: Missing Size records ---")

size_missing = entities[entities["Size"].isna()]

print(size_missing[["Entity", "Name", "Country", "Type", "Size"]])

# Load Readiness dataset
readiness = pd.read_excel(DATA_DIR / "gcf_readiness.xlsx")

print("\n--- READINESS: Missing Activity records ---")

activity_missing = readiness[readiness["Activity"].isna()]

print("Number of records:", len(activity_missing))
print(activity_missing[["Project Title", "Country", "Region", "Status"]].head(10))

import pandas as pd

df = pd.read_excel("data/raw/gcf_readiness.xlsx")

print("Status distribution for missing Activity:")
print(df[df["Activity"].isna()]["Status"].value_counts(dropna=False))

print("\nStatus distribution for non-missing Activity:")
print(df[df["Activity"].notna()]["Status"].value_counts(dropna=False))


comparison = pd.crosstab(
    df["Status"],
    df["Activity"].isna(),
    normalize="index"
) * 100

comparison.columns = ["Activity Available (%)", "Activity Missing (%)"]

print(comparison.round(2))

missing_per_row = df.isna().sum(axis=1)

print("Records with more than 1 missing value:")
print((missing_per_row > 1).sum())

print("\nRecords with more than 3 missing values:")
print((missing_per_row > 3).sum())

print("\nMissing values per row:")
print(missing_per_row.value_counts().sort_index())

print("\nMissing Value combinations:")

missing_columns = df.columns[df.isnull().any()]
print(df[missing_columns].isnull().value_counts())

missing_activity = df[df["Activity"].isna()]

print("\nMissing Activity: Project Title and Country")

print(
    missing_activity[
        ["Project Title", "Country", "Status"]
    ].head(20).to_string(index=False)
)
print(
    "Unique project titles:",
    missing_activity["Project Title"].nunique()
)

print(
    "Total missing Activity records:",
    len(missing_activity)
)