
import pandas as pd

BASE = "data/raw/FARS_2022/"

# Load datasets
vehicle = pd.read_csv(BASE + "vehicle.csv", encoding="utf-8-sig", low_memory=False)
distract = pd.read_csv(BASE + "distract.csv", encoding="utf-8-sig", low_memory=False)
drimpair = pd.read_csv(BASE + "drimpair.csv", encoding="utf-8-sig", low_memory=False)

# Inspect actual categories and descriptions
checks = [
    (vehicle, "SPEEDREL", "SPEEDRELNAME"),
    (vehicle, "DR_DRINK", "DR_DRINKNAME"),
    (distract, "DRDISTRACT", "DRDISTRACTNAME"),
    (drimpair, "DRIMPAIR", "DRIMPAIRNAME")
]

for df, code_col, name_col in checks:
    print("\n" + "=" * 60)
    print(f"VARIABLE: {code_col}")

    result = (
        df.groupby([code_col, name_col], dropna=False)
          .size()
          .reset_index(name="records")
          .sort_values(code_col)
    )

    print(result.to_string(index=False))
