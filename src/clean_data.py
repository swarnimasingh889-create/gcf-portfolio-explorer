"""Clean the four GCF Open Data Library exports.

Steps: standardise column names, trim text, turn blank strings into missing values,
report duplicates, missing values by column, and check that financing totals agree
between the projects and countries files. Cleaned CSVs go to data/processed/.

Raw files: put the four Excel exports in data/raw/ either as
gcf_projects.xlsx, gcf_entities.xlsx, gcf_countries.xlsx, gcf_readiness.xlsx
or with their original names (ODL-Export-projects-<number>.xlsx and so on).
"""
from pathlib import Path
import re

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

DATASETS = ["projects", "entities", "countries", "readiness"]

# Exact duplicate rows are dropped only where each row is a unique record.
# In the readiness file, identical rows can be genuine separate line items
# (for example the same partner paid the same amount twice for one country),
# so they are flagged instead of removed.
DROP_DUPLICATES = {"projects": True, "entities": True, "countries": True, "readiness": False}


def standardise_column_name(column):
    """Convert column names into consistent snake_case."""
    column = re.sub(r"[^a-z0-9]+", "_", str(column).strip().lower())
    return column.strip("_")


def find_raw_file(name):
    """Return the raw file for a dataset; fail loudly if it is missing or ambiguous."""
    exact = RAW_DIR / f"gcf_{name}.xlsx"
    if exact.exists():
        return exact
    matches = sorted(RAW_DIR.glob(f"ODL-Export-{name}-*.xlsx"))
    if len(matches) == 1:
        return matches[0]
    raise FileNotFoundError(
        f"Expected data/raw/gcf_{name}.xlsx or exactly one ODL-Export-{name}-*.xlsx "
        f"in {RAW_DIR}; found {len(matches)} matching export(s)."
    )


def clean_dataset(name):
    path = find_raw_file(name)
    df = pd.read_excel(path)
    original_rows = len(df)

    df.columns = [standardise_column_name(c) for c in df.columns]

    for col in df.select_dtypes(include=["object", "string"]).columns:
        df[col] = df[col].apply(lambda v: v.strip() if isinstance(v, str) else v)
    df = df.replace(r"^\s*$", pd.NA, regex=True)

    duplicated = df.duplicated(keep=False)
    duplicate_rows = int(df.duplicated().sum())
    if duplicated.any():
        df[duplicated].to_csv(REPORT_DIR / f"duplicate_rows_{name}.csv", index=False)

    if DROP_DUPLICATES[name]:
        df = df.drop_duplicates()
    else:
        df["is_exact_duplicate_row"] = df.duplicated(keep="first")

    df.to_csv(PROCESSED_DIR / f"{name}_cleaned.csv", index=False)

    missing = df.isna().sum()
    missing = missing[missing > 0].rename("missing_values").reset_index()
    missing.insert(0, "dataset", name)
    missing = missing.rename(columns={"index": "column"})

    summary = {
        "dataset": name,
        "source_file": path.name,
        "original_rows": original_rows,
        "rows_after_cleaning": len(df),
        "exact_duplicates_removed": duplicate_rows if DROP_DUPLICATES[name] else 0,
        "exact_duplicate_rows_found": duplicate_rows,
        "columns": len(df.columns),
        "remaining_missing_values": int(df.isna().sum().sum()),
    }
    print(f"\n{name.upper()}: {summary}")
    return summary, missing


def reconcile_totals():
    """Funded-activity financing should agree between the projects and countries files."""
    projects = pd.read_csv(PROCESSED_DIR / "projects_cleaned.csv")
    countries = pd.read_csv(PROCESSED_DIR / "countries_cleaned.csv")
    p_total = pd.to_numeric(projects["fa_financing"], errors="coerce").sum()
    c_total = pd.to_numeric(countries["fa_financing"], errors="coerce").sum()
    diff = abs(p_total - c_total)
    print(f"\nReconciliation: projects USD {p_total:,.0f} | countries USD {c_total:,.0f} | difference USD {diff:,.2f}")
    if diff > 1:
        print("WARNING: totals differ by more than USD 1. Investigate before analysing.")
    return {"projects_total_usd": p_total, "countries_total_usd": c_total, "difference_usd": diff}


def main():
    summaries, missing_tables = [], []
    for name in DATASETS:
        summary, missing = clean_dataset(name)
        summaries.append(summary)
        missing_tables.append(missing)

    pd.DataFrame(summaries).to_csv(REPORT_DIR / "cleaning_summary.csv", index=False)
    pd.concat(missing_tables).to_csv(REPORT_DIR / "missing_values_by_column.csv", index=False)
    try:
        pd.DataFrame([reconcile_totals()]).to_csv(REPORT_DIR / "financing_reconciliation.csv", index=False)
    except Exception as error:   # the check is informational; do not fail the cleaning run
        print(f"Reconciliation check skipped: {error}")

    print("\nCleaning completed. Reports written to", REPORT_DIR)


if __name__ == "__main__":
    main()