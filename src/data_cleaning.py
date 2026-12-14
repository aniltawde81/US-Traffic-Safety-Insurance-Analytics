from pathlib import Path
import pandas as pd
import numpy as np

REQUIRED = [
    "state", "fatalities", "fatality_rate", "speeding_fatalities",
    "alcohol_fatalities", "distracted_fatalities", "avg_premium",
    "incurred_losses"
]
NUMERIC = REQUIRED[1:]

def load_and_clean(path="data/raw/state_traffic_insurance.csv"):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Copy data/raw/state_traffic_insurance_template.csv "
            "to data/raw/state_traffic_insurance.csv and populate it with sourced data."
        )

    df = pd.read_csv(path)
    missing = sorted(set(REQUIRED) - set(df.columns))
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df = df[REQUIRED].copy()
    df["state"] = df["state"].astype("string").str.strip()
    df = df.dropna(subset=["state"])
    df = df.drop_duplicates(subset=["state"], keep="last")

    for col in NUMERIC:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        df.loc[df[col] < 0, col] = np.nan

    # A complete 51-jurisdiction dataset is expected for the intended analysis.
    if len(df) != 51:
        print(f"WARNING: Found {len(df)} jurisdictions; expected 51 (50 states + DC).")

    return df.sort_values("state").reset_index(drop=True)

def add_derived_metrics(df):
    out = df.copy()
    for source, target in [
        ("speeding_fatalities", "speeding_share_pct"),
        ("alcohol_fatalities", "alcohol_share_pct"),
        ("distracted_fatalities", "distracted_share_pct"),
    ]:
        out[target] = np.where(
            out["fatalities"].gt(0),
            out[source] / out["fatalities"] * 100,
            np.nan
        )

    # Standardize only available numeric risk measures; average available z-scores.
    risk_cols = ["fatality_rate", "speeding_share_pct", "alcohol_share_pct", "distracted_share_pct"]
    z_cols = []
    for col in risk_cols:
        if out[col].notna().sum() >= 2 and out[col].std(ddof=0) > 0:
            zcol = f"{col}_z"
            out[zcol] = (out[col] - out[col].mean()) / out[col].std(ddof=0)
            z_cols.append(zcol)
    out["composite_risk_score"] = out[z_cols].mean(axis=1) if z_cols else np.nan
    return out
