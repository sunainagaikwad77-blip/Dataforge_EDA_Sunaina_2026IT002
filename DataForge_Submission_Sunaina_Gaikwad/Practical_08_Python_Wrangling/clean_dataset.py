"""
clean_dataset.py
=================
Reusable cleaning pipeline for the DataForge sales dataset
(01_data/raw/dataset_raw.csv -> 01_data/processed/dataforge_cleaned.csv).

Usage (from anywhere):
    python clean_dataset.py
    python clean_dataset.py --input path/to/raw.csv --output path/to/cleaned.csv

Can also be imported:
    from clean_dataset import clean_pipeline
    df_clean, report = clean_pipeline("dataset_raw.csv")
"""

import argparse
import os
import pandas as pd
import numpy as np

# ---------------------------------------------------------------------------
# Config: known, documented fixes specific to this dataset
# ---------------------------------------------------------------------------

# Columns that hold dates as text (day-first format, e.g. 08/11/2017 = 8 Nov 2017)
DATE_COLUMNS = ["Order Date", "Ship Date"]

# Columns treated as categorical/text -> missing values become "Unknown"
CATEGORICAL_COLUMNS = [
    "Ship Mode", "Customer ID", "Customer Name", "Segment", "Country",
    "City", "State", "Region", "Product ID", "Category",
    "Sub-Category", "Product Name",
]

# Numeric columns that may contain missing values
NUMERIC_COLUMNS = ["Postal Code", "Sales"]

# Documented, known correct value for the only missing-postal-code city in
# this dataset (Burlington, VT). Verified against USPS ZIP lookup.
# If new data introduces other missing postal codes for cities not listed
# here, they fall back to a generic per-City/State mode, and if that is
# not available either, they are left as NaN but flagged.
KNOWN_POSTAL_FIXES = {
    ("Burlington", "Vermont"): 5401,
}


# ---------------------------------------------------------------------------
# Pipeline steps
# ---------------------------------------------------------------------------

def load_data(path: str) -> pd.DataFrame:
    """Load the raw CSV."""
    return pd.read_csv(path)


def remove_duplicates(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """
    Remove fully duplicated rows. Also checks (and reports, but does NOT
    remove) rows that share the same Order ID + Product ID, since a single
    order can legitimately contain the same product more than once
    (e.g. reordered at a different quantity/price) -- removing those would
    silently destroy real transactions.
    """
    report = {}

    exact_dupes = df.duplicated().sum()
    report["exact_duplicate_rows_removed"] = int(exact_dupes)
    df = df.drop_duplicates().reset_index(drop=True)

    if "Row ID" in df.columns:
        row_id_dupes = df["Row ID"].duplicated().sum()
        report["duplicate_row_ids_found"] = int(row_id_dupes)

    if {"Order ID", "Product ID"}.issubset(df.columns):
        combo_dupes = df.duplicated(subset=["Order ID", "Product ID"]).sum()
        report["order_product_combo_repeats_kept"] = int(combo_dupes)
        report["order_product_combo_note"] = (
            "These rows share Order ID + Product ID but were NOT removed: "
            "each row has a unique Row ID and represents a distinct line "
            "item (e.g. same product added twice to one order), so they "
            "are legitimate, not duplicate, records."
        )

    return df, report


def convert_dates(df: pd.DataFrame, date_cols=None) -> tuple[pd.DataFrame, dict]:
    """
    Convert date columns (stored as day-first text, e.g. 08/11/2017) to
    real datetime64 columns, and extract Month/Year helper columns from
    Order Date.
    """
    date_cols = date_cols or DATE_COLUMNS
    report = {}

    for col in date_cols:
        if col not in df.columns:
            continue
        before_na = df[col].isna().sum()
        df[col] = pd.to_datetime(df[col], format="%d/%m/%Y", errors="coerce")
        after_na = df[col].isna().sum()
        report[f"{col}_unparseable_rows"] = int(after_na - before_na)

    if "Order Date" in df.columns:
        df["Order Month"] = df["Order Date"].dt.month
        df["Order Year"] = df["Order Date"].dt.year

    return df, report


def fill_categorical(df: pd.DataFrame, cat_cols=None) -> tuple[pd.DataFrame, dict]:
    """Fill missing values in categorical/text columns with 'Unknown'."""
    cat_cols = cat_cols or CATEGORICAL_COLUMNS
    report = {}

    for col in cat_cols:
        if col not in df.columns:
            continue
        n_missing = df[col].isna().sum()
        if n_missing > 0:
            df[col] = df[col].fillna("Unknown")
        report[col] = int(n_missing)

    return df, report


def fill_numeric(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """
    Fill/flag missing numeric values.

    Method (documented):
    - Postal Code: filled using a known City/State -> ZIP lookup where
      available (KNOWN_POSTAL_FIXES). Any remaining missing postal codes
      are filled with the mode of Postal Code for that City/State group;
      if a group has no known value at all, the row is left as NaN but
      flagged via a new '<col>_was_missing' indicator column so it can be
      audited/excluded downstream instead of silently guessed.
    - Sales: had no missing values in the source data, but the same
      flag-and-median strategy is applied defensively in case future
      raw extracts contain gaps, so the pipeline stays correct if the
      input changes.
    """
    report = {}

    for col in NUMERIC_COLUMNS:
        if col not in df.columns:
            continue

        n_missing = int(df[col].isna().sum())
        report[f"{col}_missing_before"] = n_missing

        if n_missing == 0:
            continue

        flag_col = f"{col.replace(' ', '_')}_Was_Missing"
        df[flag_col] = df[col].isna()

        if col == "Postal Code" and {"City", "State"}.issubset(df.columns):
            # 1) apply known documented fixes first
            for (city, state), zip_code in KNOWN_POSTAL_FIXES.items():
                mask = (
                    df[col].isna()
                    & (df["City"] == city)
                    & (df["State"] == state)
                )
                df.loc[mask, col] = zip_code

            # 2) fall back to per City/State group mode for anything left
            still_missing = df[col].isna()
            if still_missing.any():
                group_mode = (
                    df.groupby(["City", "State"])[col]
                    .transform(lambda s: s.mode().iloc[0] if not s.mode().empty else np.nan)
                )
                df.loc[still_missing, col] = group_mode[still_missing]
        else:
            # Generic numeric fallback: fill with column median
            df[col] = df[col].fillna(df[col].median())

        report[f"{col}_missing_after"] = int(df[col].isna().sum())

    return df, report


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Add new, useful derived columns:
      1. Shipping Delay (Days) - time between Order Date and Ship Date;
         useful for logistics / SLA analysis.
      2. Sales Tier - Low/Medium/High/Very High bucket based on Sales
         quartiles; useful for quick segmentation without re-computing
         thresholds every time.
    """
    if {"Order Date", "Ship Date"}.issubset(df.columns):
        df["Shipping Delay (Days)"] = (df["Ship Date"] - df["Order Date"]).dt.days

    if "Sales" in df.columns:
        df["Sales Tier"] = pd.qcut(
            df["Sales"],
            q=[0, 0.25, 0.5, 0.75, 1.0],
            labels=["Low", "Medium", "High", "Very High"],
        )

    return df


def clean_pipeline(input_path: str, output_path: str | None = None):
    """Run the full pipeline and optionally write the cleaned CSV to disk."""
    report = {}

    df = load_data(input_path)
    report["initial_shape"] = df.shape

    df, dup_report = remove_duplicates(df)
    report["duplicates"] = dup_report

    df, date_report = convert_dates(df)
    report["dates"] = date_report

    df, cat_report = fill_categorical(df)
    report["categorical_fill"] = cat_report

    df, num_report = fill_numeric(df)
    report["numeric_fill"] = num_report

    df = engineer_features(df)
    report["final_shape"] = df.shape

    if output_path:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        df.to_csv(output_path, index=False)
        report["saved_to"] = output_path

    return df, report


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Clean the DataForge sales dataset.")
    parser.add_argument(
        "--input", default="../../01_data/raw/dataset_raw.csv",
        help="Path to raw CSV (default: ../../01_data/raw/dataset_raw.csv)",
    )
    parser.add_argument(
        "--output", default="../../01_data/processed/dataforge_cleaned.csv",
        help="Path to write cleaned CSV (default: ../../01_data/processed/dataforge_cleaned.csv)",
    )
    args = parser.parse_args()

    df, report = clean_pipeline(args.input, args.output)

    print("Cleaning complete.")
    for k, v in report.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
