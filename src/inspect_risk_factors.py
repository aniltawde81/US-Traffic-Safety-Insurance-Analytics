
import pandas as pd

BASE = "data/raw/FARS_2022/"

files = {
    "VEHICLE": "vehicle.csv",
    "DRIMPAIR": "drimpair.csv",
    "DISTRACT": "distract.csv",
    "DRIVERRF": "driverrf.csv",
    "CRASHRF": "crashrf.csv"
}

for name, filename in files.items():

    print("\n" + "=" * 60)
    print("DATASET:", name)

    df = pd.read_csv(
        BASE + filename,
        encoding="utf-8-sig",
        low_memory=False
    )

    print("Shape:", df.shape)
    print("Columns:", df.columns.tolist())

    relevant = [
        col for col in df.columns
        if any(word in col.upper() for word in [
            "STATE", "STATENAME", "ST_CASE",
            "VEH_NO", "SPEED", "DRINK",
            "ALC", "DISTRACT", "IMPAIR",
            "FACTOR", "DRIVER"
        ])
    ]

    print("\nRelevant columns:")
    print(df[relevant].head(5).to_string(index=False))
