import pandas as pd
from scipy.stats import pearsonr

def correlation_table(df):
    cols = [
        "fatality_rate", "speeding_share_pct", "alcohol_share_pct",
        "distracted_share_pct", "avg_premium", "incurred_losses"
    ]
    available = [c for c in cols if c in df.columns and df[c].notna().sum() >= 3]
    return df[available].corr(method="pearson")

def pairwise_pearson(df, x, y):
    pair = df[[x, y]].dropna()
    if len(pair) < 3:
        return {"x": x, "y": y, "n": len(pair), "r": None, "p_value": None}
    r, p = pearsonr(pair[x], pair[y])
    return {"x": x, "y": y, "n": len(pair), "r": float(r), "p_value": float(p)}

def top_risk_states(df, n=10):
    return df.dropna(subset=["composite_risk_score"]).nlargest(n, "composite_risk_score")
