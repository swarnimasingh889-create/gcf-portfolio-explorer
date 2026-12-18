from pathlib import Path
import pandas as pd
import re

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Input datasets
FILES = {
    "projects": "gcf_projects.xlsx",
    "entities": "gcf_entities.xlsx",
    "countries": "gcf_countries.xlsx",
    "readiness": "gcf_readiness.xlsx"
}


def standardise_column_name(column):
    """Convert column names into consistent snake_case."""
    column = str(column).strip().lower()
    column = re.sub(r"[^a-z0-9]+", "_", column)
    return column.strip("_")


def clean_dataset(name, filename):
    file_path = RAW_DIR / filename

    if not file_path.exists():
        print(f"File not found: {file_path}")
        return None

    df = pd.read_excel(file_path)

    original_rows = len(df)

    # Standardise column names
    df.columns = [standardise_column_name(col) for col in df.columns]

    # Remove unnecessary whitespace from text values
    text_columns = df.select_dtypes(include=["object", "string"]).columns

    for col in text_columns:
        df[col] = df[col].apply(
            lambda value: value.strip() if isinstance(value, str) else value
        )

    # Treat empty strings as missing values
    df.replace(r"^\s*$", pd.NA, regex=True, inplace=True)

    # Remove only exact duplicate rows
    duplicate_count = int(df.duplicated().sum())
    df = df.drop_duplicates()

    # Save cleaned dataset
    output_path = PROCESSED_DIR / f"{name}_cleaned.csv"
    df.to_csv(output_path, index=False)

    # Record cleaning summary
    summary = {
        "dataset": name,
        "original_rows": original_rows,
        "rows_after_cleaning": len(df),
        "exact_duplicates_removed": duplicate_count,
        "columns": len(df.columns),
        "remaining_missing_values": int(df.isna().sum().sum())
    }

    print(f"\n{name.upper()} DATASET")
    print(summary)

    return summary


def main():
    cleaning_results = []

    for name, filename in FILES.items():
        result = clean_dataset(name, filename)

        if result is not None:
            cleaning_results.append(result)

    if cleaning_results:
        report = pd.DataFrame(cleaning_results)
        report.to_csv(REPORT_DIR / "cleaning_summary.csv", index=False)
        print("\nCleaning completed successfully.")
        print(report.to_string(index=False))


if __name__ == "__main__":
    main()