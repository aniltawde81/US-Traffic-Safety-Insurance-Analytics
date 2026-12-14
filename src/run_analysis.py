from pathlib import Path
from .data_cleaning import load_and_clean, add_derived_metrics
from .analysis import correlation_table, pairwise_pearson, top_risk_states
from .visualization import create_figures

def main():
    df = load_and_clean()
    df = add_derived_metrics(df)

    Path("data/processed").mkdir(parents=True, exist_ok=True)
    df.to_csv("data/processed/cleaned_state_data.csv", index=False)

    create_figures(df)

    lines = [
        "US Traffic Safety & Insurance Analytics — Analysis Summary",
        f"Jurisdictions in file: {len(df)}",
        f"Rows with premium and loss values: {df[['avg_premium','incurred_losses']].dropna().shape[0]}",
        "",
        "Pearson correlation results:"
    ]
    for x, y in [
        ("avg_premium", "incurred_losses"),
        ("fatality_rate", "avg_premium"),
        ("speeding_share_pct", "fatality_rate"),
        ("alcohol_share_pct", "fatality_rate"),
        ("distracted_share_pct", "fatality_rate"),
    ]:
        result = pairwise_pearson(df, x, y)
        lines.append(f"- {x} vs {y}: n={result['n']}, r={result['r']}, p={result['p_value']}")

    lines += ["", "Top 10 jurisdictions by exploratory composite risk score:"]
    top = top_risk_states(df)
    if top.empty:
        lines.append("Not available — check source data and risk fields.")
    else:
        for _, row in top.iterrows():
            lines.append(f"- {row['state']}: {row['composite_risk_score']:.3f}")

    lines += [
        "",
        "Interpretation caution: correlations are descriptive, not causal.",
        "Verify year alignment, denominators, and units before reporting results."
    ]
    Path("outputs").mkdir(exist_ok=True)
    Path("outputs/analysis_summary.txt").write_text("\\n".join(lines), encoding="utf-8")
    print("\\n".join(lines))
    print("\\nCharts saved to outputs/figures/")

if __name__ == "__main__":
    main()
