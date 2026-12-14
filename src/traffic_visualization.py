
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv(
    "data/processed/state_traffic_safety_2022.csv"
)

# Output directory
OUTPUT = Path("outputs/figures")
OUTPUT.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid", context="notebook")

# --------------------------------
# CHART 1: Top 10 States by Fatalities
# --------------------------------

top10 = df.nlargest(10, "total_fatalities")

plt.figure(figsize=(12, 7))

sns.barplot(
    data=top10,
    x="total_fatalities",
    y="STATENAME",
    color="steelblue"
)

plt.title("Top 10 US States by Traffic Fatalities (2022)")
plt.xlabel("Total Fatalities")
plt.ylabel("State")
plt.tight_layout()

plt.savefig(OUTPUT / "top_10_fatalities.png", dpi=300)
plt.show()
plt.close()


# --------------------------------
# CHART 2: Traffic Risk Factors
# --------------------------------

risk_data = pd.DataFrame({
    "Risk Factor": [
        "Speeding",
        "Alcohol",
        "Distraction"
    ],
    "Crashes": [
        df["speeding_crashes"].sum(),
        df["drinking_involved_crashes"].sum(),
        df["distracted_crashes"].sum()
    ]
})

plt.figure(figsize=(9, 6))

sns.barplot(
    data=risk_data,
    x="Risk Factor",
    y="Crashes"
)

plt.title("Traffic Risk Factors in US (2022)")
plt.ylabel("Number of Unique Crashes")
plt.tight_layout()

plt.savefig(OUTPUT / "traffic_risk_factors.png", dpi=300)
plt.show()
plt.close()


# --------------------------------
# CHART 3: State-wise Risk Comparison
# --------------------------------

comparison = df.nlargest(15, "total_fatalities")

comparison = comparison.melt(
    id_vars="STATENAME",
    value_vars=[
        "speeding_pct",
        "drinking_involved_pct",
        "distracted_pct"
    ],
    var_name="Risk Factor",
    value_name="Percentage"
)

plt.figure(figsize=(15, 8))

sns.barplot(
    data=comparison,
    x="STATENAME",
    y="Percentage",
    hue="Risk Factor"
)

plt.title("State-wise Traffic Risk Comparison (Top 15)")
plt.xlabel("State")
plt.ylabel("Percentage of Fatal Crashes")
plt.xticks(rotation=60, ha="right")
plt.tight_layout()

plt.savefig(OUTPUT / "state_risk_comparison.png", dpi=300)
plt.show()
plt.close()


print("\nEDA VISUALIZATION COMPLETED!")
print("Charts saved in:", OUTPUT)
