
import pandas as pd
from pathlib import Path

INPUT_PATH = Path(
    "data/processed/traffic_insurance_2022.csv"
)

OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(INPUT_PATH)

# Rename for clear interpretation
df = df.rename(
    columns={"total_crashes": "fatal_crashes"}
)

# Select relevant numeric columns
analysis_columns = [
    "premium_2022",
    "pure_premium_2022",
    "loss_ratio_2022",
    "speeding_pct",
    "drinking_involved_pct",
    "distracted_pct"
]

# Check columns exist
missing_columns = [
    col for col in analysis_columns
    if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing columns: {missing_columns}"
    )

# Calculate correlation matrix
correlation_df = df[analysis_columns].corr(
    method="pearson"
)

# Save correlation matrix
correlation_df.to_csv(
    OUTPUT_DIR / "correlation_matrix.csv"
)

print("\nCORRELATION MATRIX")
print(correlation_df.round(3).to_string())

# Focus on insurance premium vs pure premium
premium_corr = df[
    ["premium_2022", "pure_premium_2022"]
].dropna()

r = premium_corr["premium_2022"].corr(
    premium_corr["pure_premium_2022"]
)

print("\nPREMIUM VS PURE PREMIUM")
print("Valid jurisdictions:", len(premium_corr))
print(f"Pearson correlation: {r:.3f}")

# Correlations of traffic indicators with insurance metrics
print("\nTRAFFIC INDICATORS VS INSURANCE")

for traffic_col in [
    "speeding_pct",
    "drinking_involved_pct",
    "distracted_pct"
]:
    for insurance_col in [
        "premium_2022",
        "pure_premium_2022",
        "loss_ratio_2022"
    ]:
        valid = df[[traffic_col, insurance_col]].dropna()

        corr = valid[traffic_col].corr(
            valid[insurance_col]
        )

        print(
            f"{traffic_col} vs {insurance_col}: "
            f"r = {corr:.3f}, n = {len(valid)}"
        )

print("\nAnalysis saved to outputs/correlation_matrix.csv")
