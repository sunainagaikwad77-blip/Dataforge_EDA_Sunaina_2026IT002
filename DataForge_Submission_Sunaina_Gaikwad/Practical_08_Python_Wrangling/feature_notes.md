# Feature Notes — DataForge Cleaning & Feature Engineering

**Source:** `01_data/raw/dataset_raw.csv` (9,800 rows × 18 columns)
**Output:** `01_data/processed/dataforge_cleaned.csv` (9,800 rows × 23 columns)
**Pipeline code:** `04_python/scripts/clean_dataset.py`
**Notebook:** `04_python/notebooks/08_cleaning_features.ipynb`

## 1. Duplicates
- **0 exact duplicate rows** found → nothing removed.
- 8 rows share the same `Order ID` + `Product ID`. These were **kept**,
  not removed — each has a unique `Row ID` and represents a distinct
  order line item (e.g. the same product added twice to one order).
  Dropping them would have deleted real transactions.

## 2. Date conversion
- `Order Date` and `Ship Date` were stored as **day-first** text
  (e.g. `08/11/2017` = 8 Nov 2017). Confirmed day-first because values
  above 12 appear in the first position (e.g. `31/12/2016`).
- Both parsed to proper `datetime64` columns using `%d/%m/%Y`.
- Extracted: `Order Month`, `Order Year` (from `Order Date`).

## 3. Categorical missing values
- All 12 categorical/text columns checked (`Ship Mode`, `Customer ID`,
  `Customer Name`, `Segment`, `Country`, `City`, `State`, `Region`,
  `Product ID`, `Category`, `Sub-Category`, `Product Name`).
- **None had missing values** in this raw extract.
- Rule is applied unconditionally (fills any future gaps with
  `"Unknown"`), so the pipeline stays correct if new raw data does
  contain gaps.

## 4. Numeric missing values
- Only `Postal Code` had missing values: **11 rows**, all belonging to
  **Burlington, Vermont**.
- **Method (in priority order):**
  1. Known lookup — Burlington, VT's real ZIP (`05401`), verified via
     USPS ZIP lookup, applied directly.
  2. Fallback — any other missing postal code not covered by a known
     fix is filled with the mode of `Postal Code` within the same
     `City` + `State` group.
  3. Flag — a new boolean column `Postal_Code_Was_Missing` marks which
     rows were originally missing, so downstream analysis can still
     audit or exclude them.
- `Sales` had 0 missing values; the same flag + median fallback logic
  exists in the pipeline defensively in case future extracts contain
  gaps.

## 5. New columns created

| Column | Type | Description |
|---|---|---|
| `Order Month` | int | Month extracted from `Order Date` |
| `Order Year` | int | Year extracted from `Order Date` |
| `Postal_Code_Was_Missing` | bool | Flags the 11 rows where Postal Code was originally missing |
| `Shipping Delay (Days)` | int | `Ship Date` − `Order Date`, in days — useful for logistics/SLA analysis |
| `Sales Tier` | category | `Low` / `Medium` / `High` / `Very High`, quartile bucket of `Sales` — useful for quick segmentation |

## 6. Final shape
- **Rows:** 9,800 (unchanged — no rows were dropped)
- **Columns:** 23 (18 original + 5 new)
- **Remaining missing values:** 0
