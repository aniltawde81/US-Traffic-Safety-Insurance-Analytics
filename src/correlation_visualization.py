
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

INPUT_PATH = Path(
    "data/processed/traffic_insurance_2022.csv"
)

OUTPUT_DIR = Path("outputs/figures")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT_PATH)

# Clearer column name
df = df.rename(
    columns={"total_crashes": "fatal_crashes"}
)

sns.set_theme(style="whitegrid")

# --------------------------------
# 1. Correlation Heatmap
# --------------------------------

columns = [
    "premium_2022",
    "pure_premium_2022",
    "loss_ratio_2022",
    "speeding_pct",
    "drinking_involved_pct",
    "distracted_pct"
]

corr = df[columns].corr(method="pearson")

plt.figure(figsize=(11, 8))

sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
    center=0,
    vmin=-1,
    vmax=1
)

plt.title(
    "US Traffic Safety & Insurance Analytics\nCorrelation Heatmap (2022)",
    fontsize=15,
    fontweight="bold"
)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# --------------------------------
# 2. Premium vs Pure Premium
# --------------------------------

plot_df = df[
    ["premium_2022", "pure_premium_2022"]
].dropna()

plt.figure(figsize=(10, 7))

sns.regplot(
    data=plot_df,
    x="premium_2022",
    y="pure_premium_2022",
    ci=None,
    scatter_kws={"s": 65, "alpha": 0.8},
    line_kws={"linewidth": 2}
)

# Correlation
r = plot_df["premium_2022"].corr(
    plot_df["pure_premium_2022"]
)

plt.title(
    f"Liability Average Premium vs Pure Premium (2022)\nr = {r:.3f}",
    fontsize=14,
    fontweight="bold"
)

plt.xlabel("Liability Average Premium ($)")
plt.ylabel("Total Liability Pure Premium ($)")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "premium_vs_pure_premium.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nCORRELATION VISUALIZATIONS COMPLETED!")
print("Charts saved in:", OUTPUT_DIR)
print("Heatmap: correlation_heatmap.png")
print("Scatter plot: premium_vs_pure_premium.png")
print("Valid observations:", len(plot_df))
print(f"Pearson correlation: {r:.3f}")
