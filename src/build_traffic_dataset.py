
# import pandas as pd
# from pathlib import Path

# BASE = Path("data/raw/FARS_2022/")
# OUTPUT = Path("data/processed/")

# OUTPUT.mkdir(parents=True, exist_ok=True)

# print("Loading FARS datasets...")

# # 1. Load accident data
# accident = pd.read_csv(
#     BASE / "accident.csv",
#     encoding="utf-8-sig",
#     low_memory=False
# )

# # 2. Load vehicle data
# vehicle = pd.read_csv(
#     BASE / "vehicle.csv",
#     encoding="utf-8-sig",
#     low_memory=False
# )

# # Remove whitespace from column names
# accident.columns = accident.columns.str.strip()
# vehicle.columns = vehicle.columns.str.strip()

# # 3. Total fatalities and crashes by state
# state_base = (
#     accident.groupby(["STATE", "STATENAME"])
#     .agg(
#         total_crashes=("ST_CASE", "nunique"),
#         total_fatalities=("FATALS", "sum")
#     )
#     .reset_index()
# )

# print("Accident aggregation completed.")

# # 4. Create vehicle-level risk indicators
# vehicle["speeding_flag"] = (
#     vehicle["SPEEDREL"].isin([2, 3, 4, 5])
# )

# vehicle["alcohol_flag"] = (
#     vehicle["DR_DRINK"].eq(1)
# )

# # Exclude not reported, unknown and no-driver-present
# distraction_codes = [
#     3, 4, 5, 6, 7, 9, 10, 12, 13, 14,
#     15, 17, 18, 19, 92, 93, 97, 98
# ]

# vehicle["distraction_flag"] = (
#     vehicle["DRDISTRACT"].isin(distraction_codes)
#     if "DRDISTRACT" in vehicle.columns
#     else False
# )

# # 5. One record per unique crash
# crash_flags = (
#     vehicle.groupby(["STATE", "ST_CASE"])
#     .agg(
#         speeding_crash=("speeding_flag", "max"),
#         alcohol_crash=("alcohol_flag", "max"),
#         distracted_crash=("distraction_flag", "max")
#     )
#     .reset_index()
# )

# print("Unique crash indicators created.")

# # 6. State-wise aggregation
# risk_by_state = (
#     crash_flags.groupby("STATE")
#     .agg(
#         speeding_crashes=("speeding_crash", "sum"),
#         alcohol_crashes=("alcohol_crash", "sum"),
#         distracted_crashes=("distracted_crash", "sum")
#     )
#     .reset_index()
# )

# # 7. Merge traffic statistics
# final_df = state_base.merge(
#     risk_by_state,
#     on="STATE",
#     how="left"
# )

# risk_columns = [
#     "speeding_crashes",
#     "alcohol_crashes",
#     "distracted_crashes"
# ]

# final_df[risk_columns] = (
#     final_df[risk_columns].fillna(0).astype(int)
# )

# # 8. Calculate crash percentages
# for col in risk_columns:
#     final_df[col.replace("_crashes", "_crash_pct")] = (
#         final_df[col] / final_df["total_crashes"] * 100
#     ).round(2)

# # 9. Sort by fatalities
# final_df = final_df.sort_values(
#     "total_fatalities",
#     ascending=False
# )

# # 10. Save dataset
# output_file = OUTPUT / "state_traffic_safety_2022.csv"

# final_df.to_csv(output_file, index=False)

# print("\n" + "=" * 55)
# print("STATE-WISE TRAFFIC SAFETY DATASET CREATED")
# print("=" * 55)

# print("Total jurisdictions:", len(final_df))
# print("Total crashes:", final_df["total_crashes"].sum())
# print("Total fatalities:", final_df["total_fatalities"].sum())

# print("\nTop 10 states by fatalities:")

# print(
#     final_df[
#         ["STATENAME", "total_crashes", "total_fatalities",
#          "speeding_crashes", "alcohol_crashes",
#          "distracted_crashes"]
#     ].head(10).to_string(index=False)
# )

# print("\nSaved:", output_file)














import pandas as pd
from pathlib import Path

BASE = Path("data/raw/FARS_2022/")
OUTPUT = Path("data/processed/")
OUTPUT.mkdir(parents=True, exist_ok=True)

print("Loading FARS 2022 datasets...")

# 1. Load datasets
accident = pd.read_csv(BASE / "accident.csv", encoding="utf-8-sig", low_memory=False)
vehicle = pd.read_csv(BASE / "vehicle.csv", encoding="utf-8-sig", low_memory=False)
distract = pd.read_csv(BASE / "distract.csv", encoding="utf-8-sig", low_memory=False)

# 2. Clean column names
for df in [accident, vehicle, distract]:
    df.columns = df.columns.str.strip()

# 3. Total crashes and fatalities
state_base = (
    accident.groupby(["STATE", "STATENAME"])
    .agg(
        total_crashes=("ST_CASE", "nunique"),
        total_fatalities=("FATALS", "sum")
    )
    .reset_index()
)

# 4. Speeding and drinking indicators
vehicle["speeding_flag"] = vehicle["SPEEDREL"].isin([2, 3, 4, 5])
vehicle["drinking_flag"] = vehicle["DR_DRINK"].eq(1)

# 5. Distraction indicator from separate file
distraction_codes = [
    3, 4, 5, 6, 7, 9, 10, 12, 13, 14,
    15, 17, 18, 19, 92, 93, 97, 98
]

distract["distraction_flag"] = distract["DRDISTRACT"].isin(
    distraction_codes
)

# Consolidate to one flag per vehicle
distract_vehicle = (
    distract.groupby(["STATE", "ST_CASE", "VEH_NO"])
    ["distraction_flag"]
    .max()
    .reset_index()
)

# 6. Merge distraction information into vehicle data
vehicle = vehicle.merge(
    distract_vehicle,
    on=["STATE", "ST_CASE", "VEH_NO"],
    how="left",
    validate="many_to_one"
)

vehicle["distraction_flag"] = (
    vehicle["distraction_flag"].fillna(False).astype(bool)
)

# 7. One record per unique crash
crash_flags = (
    vehicle.groupby(["STATE", "ST_CASE"])
    .agg(
        speeding_crash=("speeding_flag", "max"),
        drinking_involved_crash=("drinking_flag", "max"),
        distracted_crash=("distraction_flag", "max")
    )
    .reset_index()
)

# 8. State-wise aggregation
risk_by_state = (
    crash_flags.groupby("STATE")
    .agg(
        speeding_crashes=("speeding_crash", "sum"),
        drinking_involved_crashes=("drinking_involved_crash", "sum"),
        distracted_crashes=("distracted_crash", "sum")
    )
    .reset_index()
)

# 9. Merge with accident statistics
final_df = state_base.merge(
    risk_by_state,
    on="STATE",
    how="left"
)

risk_columns = [
    "speeding_crashes",
    "drinking_involved_crashes",
    "distracted_crashes"
]

final_df[risk_columns] = final_df[risk_columns].fillna(0).astype(int)

# 10. Calculate percentages of fatal crashes
for col in risk_columns:
    final_df[col.replace("_crashes", "_pct")] = (
        final_df[col] / final_df["total_crashes"] * 100
    ).round(2)

# 11. Save corrected dataset
final_df = final_df.sort_values(
    "total_fatalities", ascending=False
)

output_file = OUTPUT / "state_traffic_safety_2022.csv"
final_df.to_csv(output_file, index=False)

# 12. Results
print("\n===== CORRECTED TRAFFIC ANALYSIS =====")

print("Jurisdictions:", len(final_df))
print("Total crashes:", final_df["total_crashes"].sum())
print("Total fatalities:", final_df["total_fatalities"].sum())

print("\nRisk factor totals:")
print(final_df[risk_columns].sum())

print("\nTop 10 states:")
print(
    final_df[
        ["STATENAME", "total_fatalities",
         "speeding_crashes", "drinking_involved_crashes",
         "distracted_crashes"]
    ].head(10).to_string(index=False)
)

print("\nSaved:", output_file)
