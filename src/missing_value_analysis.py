import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "raw"

datasets = {
    "Entities": "gcf_entities.xlsx",
    "Readiness": "gcf_readiness.xlsx"
}

for name, filename in datasets.items():

    df = pd.read_excel(DATA_DIR / filename)

    print("\n", "=" * 50)
    print(f"MISSING VALUE ANALYSIS: {name}")
    print("=" * 50)

    missing_count = df.isnull().sum()

    missing_percentage = (
        df.isnull().mean() * 100
    )

    missing_report = pd.DataFrame({
        "Missing Count": missing_count,
        "Missing Percentage": missing_percentage
    })

    missing_report = missing_report[
        missing_report["Missing Count"] > 0
    ]

    print(missing_report.sort_values(
        by="Missing Percentage",
        ascending=False
    ))