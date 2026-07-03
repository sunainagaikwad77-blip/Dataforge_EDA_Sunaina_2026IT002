# AgriPulse — Automated EDA for Farm Yield Data

An automated exploratory-data-analysis app for agriculture/farm CSV
data. See `requirement.md` for the full requirement definition.

## Stack

**Plain HTML + JavaScript**, no build step, no server.

- [PapaParse](https://www.papaparse.com/) (via CDN) — CSV parsing
- [Chart.js](https://www.chartjs.org/) (via CDN) — charts
- Everything else (type inference, stats, missing-value detection,
  risk-flag logic) is hand-written vanilla JS in `index.html`

This stack was chosen over Streamlit/Flask because the requirement
(§5, success criteria) calls for something a non-technical analyst can
just double-click and use, with zero installation and zero data ever
leaving their machine — a static HTML file satisfies that directly,
whereas Streamlit/Flask need a running Python process and a browser
pointed at `localhost`.

## How to run it

1. Open `index.html` in any modern browser (Chrome, Edge, Firefox) —
   double-click the file, no server or install required.
2. It loads automatically with a **bundled sample dataset**
   (`data/agriculture_sample.csv`, 603 synthetic Indian farm records —
   also embedded directly inside `index.html` so the app works even if
   opened from a folder with nothing else in it).
3. To analyze your own data, click **Upload CSV** (or drag-and-drop a
   `.csv` file anywhere on the page). The dashboard re-computes
   instantly — nothing is uploaded to any server.
4. Click **Export At-Risk Farms** to download the flagged rows as
   `at_risk_farms.csv`.

## What it automates

| Section | What it shows |
|---|---|
| Overview | Row/column counts, numeric vs. categorical column counts, total missing cells (%), exact-duplicate row count |
| Columns & Data Types | Every column with an auto-detected type (numeric/categorical), unique value count, and a sample value |
| Missing Values | Table + bar chart of missing count and % per column, worst first. Numeric columns also count non-numeric junk (e.g. a stray `"NA"` string) as missing, not just blanks |
| Numeric Summary | count / mean / std / min / 25% / 50% / 75% / max for every detected numeric column |
| Agronomic Charts | (1) Avg. yield by crop, (2) Rainfall vs. yield scatter colored by crop, (3) Avg. yield by season (or irrigation type, if season isn't present) |
| **Low-Yield Risk Flags** (extra feature) | Flags farms whose yield sits in the **bottom 25% for their specific crop** *and* has at least one agronomic red flag — rainfall < 500mm, soil pH outside 5.5–7.5, or a missing irrigation record. Produces an auto-generated plain-English insight (count, top affected districts/states, top affected crop) plus a filterable table and CSV export |

Column detection is name-based and fuzzy (e.g. any column containing
"yield", "crop", "rain", "ph", "irrigation", "district"/"state"), so
the app degrades gracefully — charts and risk flags that need a
column they can't find are simply hidden with an explanation, rather
than crashing, if you load a differently-structured agriculture CSV.

## Limitations

- **Client-side only, in-memory**: nothing is saved between sessions;
  refreshing the page resets to the bundled sample data.
- **Type inference is heuristic** (≥85% of non-blank values in a
  column must parse as numbers to call it numeric) — a column that's
  genuinely mixed (e.g. "12", "high", "7") may be mis-classified.
- **Risk-flag thresholds are fixed and domain-general** (rainfall
  500mm, pH 5.5–7.5), not tuned per crop or per region; a real
  deployment should let the analyst adjust them, or source them from
  an agronomy reference table per crop.
- **Large files**: everything runs in the browser's main thread with
  no pagination/virtualization, so very large CSVs (rough guide:
  above ~50k rows) will slow the page down; there's no chunked/
  streaming parser or Web Worker offload yet.
- **No persistence/versioning**: it doesn't save analysis history or
  let you compare two seasons' files side by side — each load is a
  clean slate.
- **Duplicate detection is exact-row only** (mirrors `clean_dataset.py`'s
  approach for the DataForge dataset) — it doesn't detect the
  "same Farm_ID + Crop repeated with different values" case the way a
  more thorough pipeline might.
