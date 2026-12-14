
import pandas as pd

files = [
    "data/raw/FARS_2022/ACCIDENT.CSV",
    "data/raw/FARS_2022/PERSON.CSV",
    "data/raw/FARS_2022/VEHICLE.CSV"
]

for file in files:
    print("\n", "=" * 50)
    print("FILE:", file)

    df = pd.read_csv(file, encoding="latin1", low_memory=False)

    print("Shape:", df.shape)
    print("\nColumns:")
    print(df.columns.tolist())

    print("\nFirst 5 rows:")
    print(df.head())
