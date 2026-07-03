# Requirement — AgriPulse: Automated EDA for Farm Yield Data

## 1. Who is this for
**User:** A state agriculture-department analyst (or an agri co-operative
field officer) who receives a CSV export of farm-level records every
season from district offices and needs a quick, no-code way to sanity
check and explore it before it goes into a yield-prediction model or a
policy report.

## 2. Problem
District offices send in spreadsheets that are inconsistent — some
sensors didn't log soil pH, some weather stations have rainfall gaps,
a few rows get duplicated during export, and numeric columns sometimes
contain stray text like `"NA"`. Right now the analyst opens each file
in Excel and manually eyeballs it, which is slow and error-prone and
gets redone from scratch every season. There is no reusable, repeatable
way to instantly understand a new farm-data file: its shape, quality
issues, and basic agronomic patterns (rainfall vs. yield, which crops
are under-performing, which districts need attention).

## 3. Input CSV format
A farm-record CSV where each row is one farm/plot for one crop-season.
Expected (but not strictly enforced) columns, based on the sample
dataset shipped with this app (`data/agriculture_sample.csv`, 603 rows):

| Column | Type | Meaning |
|---|---|---|
| `Farm_ID` | text | unique plot identifier |
| `State`, `District` | text | location |
| `Crop` | text | crop grown (Wheat, Rice, Cotton, Sugarcane, Soybean, Maize, Groundnut, Bajra) |
| `Season` | text | Kharif / Rabi / Annual |
| `Year` | int | harvest year |
| `Area_Hectares` | float | plot area |
| `Rainfall_mm` | float | seasonal rainfall |
| `Temperature_C` | float | average season temperature |
| `Soil_pH` | float | soil pH reading |
| `Fertilizer_kg_per_ha` | float (sometimes text `"NA"`) | fertilizer applied |
| `Irrigation_Type` | text | Drip / Sprinkler / Canal / Rainfed / Borewell |
| `Pesticide_Used` | text (Yes/No) | pesticide application flag |
| `Yield_tons_per_ha` | float | **target** — crop yield |

The app does not hard-fail on extra/missing columns — it adapts to
whatever numeric/categorical columns are present in the uploaded file,
so it also works on a differently-structured agriculture CSV.

## 4. Expected outputs
When a CSV is loaded, the app must display, without any code from the
user:
1. Dataset shape (rows × columns).
2. Full column list with inferred data type per column.
3. A missing-value table (count + % per column), sorted worst-first.
4. A numeric summary (count, mean, std, min, 25/50/75%, max) for every
   numeric column.
5. At least 3 charts relevant to agriculture analysis:
   - Average yield by crop (bar)
   - Rainfall vs. Yield (scatter, colored by crop)
   - Missing values per column (bar)
   - Yield distribution by season (or similar)
6. **Extra feature (this app's differentiator): Low-Yield Risk Flags** —
   the app automatically flags farm rows whose yield is in the bottom
   quartile *for their crop* combined with an agronomic red flag
   (rainfall < 500mm, or soil pH outside 5.5–7.5, or missing irrigation
   data), and surfaces them in a filterable "At-Risk Farms" table plus
   an auto-generated plain-English insight summary (e.g. "23 farms are
   flagged, concentrated in Solapur and Nagpur, mostly rainfed cotton").

## 5. Success criteria
- Works entirely client-side in a browser with no installation and no
  server — the analyst just double-clicks a file.
- Loads the bundled sample CSV automatically on open, and lets the
  analyst drag-and-drop/upload their own CSV to replace it.
- Correctly detects and reports missing values and mixed/dirty numeric
  columns (e.g. `"NA"` strings) rather than silently miscounting them.
- All 4 minimum tables + 3+ charts render within ~2 seconds for files
  up to ~10k rows.
- Risk-flag logic and thresholds are visible/documented in the UI (not
  a black box), so the analyst can trust and explain the output.
- Analyst can export the flagged at-risk farms as a CSV for follow-up.
