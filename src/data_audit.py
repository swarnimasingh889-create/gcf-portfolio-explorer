import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "raw"

files = {
    "Projects": "gcf_projects.xlsx",
    "Entities": "gcf_entities.xlsx",
    "Countries": "gcf_countries.xlsx",
    "Readiness": "gcf_readiness.xlsx"
}

for name, filename in files.items():

    print("\n" + "=" * 60)
    print(f"DATA AUDIT: {name.upper()}")
    print("=" * 60)

    df = pd.read_excel(DATA_DIR / filename)

    # 1. Dataset dimensions
    print("\n1. Dataset shape:")
    print(df.shape)

    # 2. Data types
    print("\n2. Data types:")
    print(df.dtypes)

    # 3. Missing values
    print("\n3. Missing values:")
    missing = df.isnull().sum()
    print(missing[missing > 0] if missing.sum() > 0 else "No missing values")

    # 4. Duplicate rows
    print("\n4. Duplicate rows:")
    print(df.duplicated().sum())

    # 5. Unique values
    print("\n5. Unique values:")
    print(df.nunique())

    # 6. Numerical summary
    print("\n6. Numerical summary:")
    print(df.describe().T)