from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid", context="talk")

def create_figures(df, output_dir="outputs/figures"):
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    corr_cols = [
        "fatality_rate", "speeding_share_pct", "alcohol_share_pct",
        "distracted_share_pct", "avg_premium", "incurred_losses"
    ]
    corr_cols = [c for c in corr_cols if c in df and df[c].notna().sum() >= 3]
    if len(corr_cols) >= 2:
        plt.figure(figsize=(11, 8))
        sns.heatmap(df[corr_cols].corr(), annot=True, cmap="coolwarm",
                    center=0, fmt=".2f", square=True)
        plt.title("Traffic Safety & Insurance Correlation Heatmap")
        plt.tight_layout()
        plt.savefig(out / "correlation_heatmap.png", dpi=200)
        plt.close()

    ranked = df.dropna(subset=["composite_risk_score"]).nlargest(10, "composite_risk_score")
    if not ranked.empty:
        plt.figure(figsize=(12, 7))
        sns.barplot(data=ranked, x="composite_risk_score", y="state", color="steelblue")
        plt.title("Top 10 Jurisdictions by Composite Traffic Risk Score")
        plt.xlabel("Composite standardized score (higher = higher relative indicator values)")
        plt.ylabel("")
        plt.tight_layout()
        plt.savefig(out / "top_10_risk_states.png", dpi=200)
        plt.close()

    pair = df[["avg_premium", "incurred_losses"]].dropna()
    if len(pair) >= 3:
        plt.figure(figsize=(9, 7))
        sns.regplot(data=pair, x="avg_premium", y="incurred_losses",
                    scatter_kws={"alpha": 0.75}, line_kws={"color": "black"})
        plt.title("Average Auto Premium vs Incurred Losses")
        plt.xlabel("Average premium / expenditure (USD)")
        plt.ylabel("Incurred losses (confirm unit consistency)")
        plt.tight_layout()
        plt.savefig(out / "premium_vs_losses.png", dpi=200)
        plt.close()

    for col, title, filename in [
        ("fatality_rate", "Traffic Fatality Rate by Jurisdiction", "fatality_rate_by_state.png"),
        ("speeding_share_pct", "Speeding-Related Fatalities (% of fatalities)", "speeding_share.png"),
        ("alcohol_share_pct", "Alcohol-Related Fatalities (% of fatalities)", "alcohol_share.png"),
        ("distracted_share_pct", "Distraction-Related Fatalities (% of fatalities)", "distraction_share.png"),
    ]:
        if col in df and df[col].notna().any():
            plot_df = df.dropna(subset=[col]).nlargest(15, col)
            plt.figure(figsize=(12, 8))
            sns.barplot(data=plot_df, x=col, y="state", color="teal")
            plt.title(title + " — Top 15")
            plt.xlabel(col.replace("_", " ").title())
            plt.ylabel("")
            plt.tight_layout()
            plt.savefig(out / filename, dpi=200)
            plt.close()
