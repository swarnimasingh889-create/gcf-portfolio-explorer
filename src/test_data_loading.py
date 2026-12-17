import pandas as pd
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Location of raw datasets
DATA_DIR = PROJECT_ROOT / "data" / "raw"

files = {
    "Projects": "gcf_projects.xlsx",
    "Entities": "gcf_entities.xlsx",
    "Countries": "gcf_countries.xlsx",
    "Readiness": "gcf_readiness.xlsx"
}

for dataset_name, filename in files.items():

    file_path = DATA_DIR / filename

    try:
        df = pd.read_excel(file_path)

        print(f"\n{'=' * 50}")
        print(f"Dataset: {dataset_name}")
        print(f"Shape: {df.shape}")
        print(f"Columns: {list(df.columns)}")
        print("First 3 rows:")
        print(df.head(3))

    except Exception as error:
        print(f"Error loading {dataset_name}: {error}")