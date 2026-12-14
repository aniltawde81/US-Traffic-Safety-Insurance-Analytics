
import pandas as pd
from pathlib import Path

TRAFFIC_PATH = Path(
    "data/processed/state_traffic_safety_2022.csv"
)

INSURANCE_PATH = Path(
    "data/processed/naic_insurance_2022.csv"
)

OUTPUT_PATH = Path(
    "data/processed/traffic_insurance_2022.csv"
)

# Load datasets
traffic = pd.read_csv(TRAFFIC_PATH)
insurance = pd.read_csv(INSURANCE_PATH)

# Clean state names before merging
traffic["STATENAME"] = traffic["STATENAME"].str.strip()
insurance["STATENAME"] = insurance["STATENAME"].str.strip()

# Check duplicate state names
print("Traffic duplicate states:", traffic["STATENAME"].duplicated().sum())
print("Insurance duplicate states:", insurance["STATENAME"].duplicated().sum())

# Merge datasets
merged = traffic.merge(
    insurance,
    on="STATENAME",
    how="inner",
    validate="one_to_one"
)

# Check unmatched states
traffic_only = set(traffic["STATENAME"]) - set(insurance["STATENAME"])
insurance_only = set(insurance["STATENAME"]) - set(traffic["STATENAME"])

print("\nTraffic-only states:", traffic_only)
print("Insurance-only states:", insurance_only)

# Save merged dataset
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
merged.to_csv(OUTPUT_PATH, index=False)

print("\nDATASETS MERGED SUCCESSFULLY!")
print("Traffic rows:", len(traffic))
print("Insurance rows:", len(insurance))
print("Merged rows:", len(merged))

print("\nMerged dataset preview:")
print(
    merged[
        [
            "STATENAME",
            "total_crashes",
            "total_fatalities",
            "speeding_crashes",
            "drinking_involved_crashes",
            "distracted_crashes",
            "premium_2022",
            "pure_premium_2022",
            "loss_ratio_2022"
        ]
    ].head(10).to_string(index=False)
)

print("\nMissing values in merged data:")
print(
    merged[
        [
            "premium_2022",
            "pure_premium_2022",
            "loss_ratio_2022"
        ]
    ].isna().sum()
)

print("\nSaved:", OUTPUT_PATH)
