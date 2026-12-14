
import pandas as pd
from pathlib import Path

INPUT_PATH = Path(
    "data/processed/traffic_insurance_2022.csv"
)

OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(INPUT_PATH)

# Correct FARS terminology
df = df.rename(
    columns={"total_crashes": "fatal_crashes"}
)

# Sort and display top/bottom states
def show_ranking(title, column, ascending=False):
    print(f"\n{title}")
    print(
        df[["STATENAME", column]]
        .sort_values(column, ascending=ascending)
        .head(10)
        .to_string(index=False)
    )


show_ranking(
    "TOP 10 STATES - LIABILITY AVERAGE PREMIUM",
    "premium_2022"
)

show_ranking(
    "BOTTOM 10 STATES - LIABILITY AVERAGE PREMIUM",
    "premium_2022",
    ascending=True
)

show_ranking(
    "TOP 10 STATES - FATAL CRASHES",
    "fatal_crashes"
)

show_ranking(
    "TOP 10 STATES - FATALITIES",
    "total_fatalities"
)

# National averages across jurisdictions
print("\nAVERAGE METRICS ACROSS 51 JURISDICTIONS")

for col in [
    "premium_2022",
    "pure_premium_2022",
    "loss_ratio_2022",
    "speeding_pct",
    "drinking_involved_pct",
    "distracted_pct"
]:
    print(f"{col}: {df[col].mean():.2f}")

# Save state-wise insights dataset
insights = df[
    [
        "STATENAME",
        "fatal_crashes",
        "total_fatalities",
        "speeding_crashes",
        "drinking_involved_crashes",
        "distracted_crashes",
        "speeding_pct",
        "drinking_involved_pct",
        "distracted_pct",
        "premium_2022",
        "pure_premium_2022",
        "loss_ratio_2022"
    ]
].copy()

insights.to_csv(
    OUTPUT_DIR / "state_wise_insights.csv",
    index=False
)

print("\nSTATE-WISE INSIGHTS SAVED!")
print("File: outputs/state_wise_insights.csv")
