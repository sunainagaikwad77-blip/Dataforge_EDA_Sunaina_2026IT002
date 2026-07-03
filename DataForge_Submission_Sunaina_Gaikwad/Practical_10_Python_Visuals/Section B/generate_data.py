"""
generate_data.py
Generates a synthetic, realistic Indian farm-level agriculture dataset
for the EDA automation app (06_app). Includes intentional missing
values and mixed types so the app has something real to detect.
"""

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

N = 600

states_districts = {
    "Maharashtra": ["Nashik", "Pune", "Nagpur", "Solapur", "Kolhapur"],
    "Punjab": ["Ludhiana", "Amritsar", "Patiala"],
    "Uttar Pradesh": ["Lucknow", "Meerut", "Kanpur", "Varanasi"],
    "Karnataka": ["Belagavi", "Mysuru", "Hubballi"],
    "Madhya Pradesh": ["Indore", "Bhopal", "Jabalpur"],
    "Tamil Nadu": ["Coimbatore", "Madurai", "Thanjavur"],
}

crops_info = {
    "Wheat":     {"season": "Rabi",   "base_yield": 3.2, "water_need": "Medium"},
    "Rice":      {"season": "Kharif", "base_yield": 3.8, "water_need": "High"},
    "Cotton":    {"season": "Kharif", "base_yield": 1.6, "water_need": "Medium"},
    "Sugarcane": {"season": "Annual", "base_yield": 68.0, "water_need": "High"},
    "Soybean":   {"season": "Kharif", "base_yield": 1.9, "water_need": "Medium"},
    "Maize":     {"season": "Kharif", "base_yield": 2.9, "water_need": "Medium"},
    "Groundnut": {"season": "Kharif", "base_yield": 1.4, "water_need": "Low"},
    "Bajra":     {"season": "Kharif", "base_yield": 1.7, "water_need": "Low"},
}

irrigation_types = ["Drip", "Sprinkler", "Canal", "Rainfed", "Borewell"]

rows = []
for i in range(1, N + 1):
    state = rng.choice(list(states_districts.keys()))
    district = rng.choice(states_districts[state])
    crop = rng.choice(list(crops_info.keys()))
    info = crops_info[crop]

    area = round(rng.uniform(0.5, 12.0), 2)
    rainfall = round(rng.normal(850, 300), 1)
    rainfall = max(rainfall, 50)
    temperature = round(rng.normal(27, 4.5), 1)
    soil_ph = round(rng.normal(6.7, 0.7), 2)
    fertilizer = round(rng.normal(120, 40), 1)
    fertilizer = max(fertilizer, 5)
    irrigation = rng.choice(irrigation_types, p=[0.15, 0.1, 0.25, 0.3, 0.2])

    # yield depends loosely on rainfall/fertilizer/soil_ph with noise
    water_factor = {"Low": 0.9, "Medium": 1.0, "High": 1.15}[info["water_need"]]
    rain_effect = np.clip(rainfall / 850, 0.5, 1.4)
    ph_effect = 1 - abs(soil_ph - 6.5) * 0.08
    fert_effect = np.clip(fertilizer / 120, 0.6, 1.3)
    noise = rng.normal(1, 0.12)

    yield_per_ha = round(
        info["base_yield"] * rain_effect * ph_effect * fert_effect * water_factor * noise, 2
    )
    yield_per_ha = max(yield_per_ha, 0.1)

    pesticide_used = rng.choice(["Yes", "No"], p=[0.65, 0.35])
    year = int(rng.choice([2021, 2022, 2023, 2024]))

    rows.append({
        "Farm_ID": f"FARM{i:04d}",
        "State": state,
        "District": district,
        "Crop": crop,
        "Season": info["season"],
        "Year": year,
        "Area_Hectares": area,
        "Rainfall_mm": rainfall,
        "Temperature_C": temperature,
        "Soil_pH": soil_ph,
        "Fertilizer_kg_per_ha": fertilizer,
        "Irrigation_Type": irrigation,
        "Pesticide_Used": pesticide_used,
        "Yield_tons_per_ha": yield_per_ha,
    })

df = pd.DataFrame(rows)

# ---- Introduce realistic messiness ----

# 1. Missing Soil_pH for ~4% of rows (sensor not available)
missing_ph_idx = rng.choice(df.index, size=int(0.04 * N), replace=False)
df.loc[missing_ph_idx, "Soil_pH"] = np.nan

# 2. Missing Rainfall_mm for ~3% of rows (weather station gap)
missing_rain_idx = rng.choice(df.index, size=int(0.03 * N), replace=False)
df.loc[missing_rain_idx, "Rainfall_mm"] = np.nan

# 3. Missing Irrigation_Type for ~2% (not recorded)
missing_irr_idx = rng.choice(df.index, size=int(0.02 * N), replace=False)
df.loc[missing_irr_idx, "Irrigation_Type"] = np.nan

# 4. A few Fertilizer_kg_per_ha stored as text "NA" (bad data entry) -> becomes NaN on load in pandas but
#    kept literally as string here to simulate a real messy export; the app should still handle it.
messy_fert_idx = rng.choice(df.index, size=6, replace=False)
df["Fertilizer_kg_per_ha"] = df["Fertilizer_kg_per_ha"].astype(object)
df.loc[messy_fert_idx, "Fertilizer_kg_per_ha"] = "NA"

# 5. Duplicate a couple of rows (data export glitch)
dup_rows = df.sample(3, random_state=1)
df = pd.concat([df, dup_rows], ignore_index=True)

df.to_csv("/home/claude/06_app/data/agriculture_sample.csv", index=False)
print("Saved:", df.shape)
print(df.dtypes)
