
import re
import pdfplumber
import pandas as pd
from pathlib import Path

PDF_PATH = Path("data/raw/NAIC_Insurance_Report.pdf")
OUTPUT_PATH = Path("data/processed/naic_insurance_2022.csv")

NUMBER_PATTERN = re.compile(r"^(?:n/a|-?\d[\d,]*\.\d+)$", re.I)


def extract_table(pdf, table_name, expected_values):
    rows = []

    for page in pdf.pages:
        text = page.extract_text() or ""

        if table_name not in text:
            continue

        for line in text.splitlines():
            tokens = line.split()

            start = next(
                (
                    i for i, token in enumerate(tokens)
                    if NUMBER_PATTERN.match(token)
                ),
                None
            )

            if start is None:
                continue

            state = " ".join(tokens[:start])
            values = tokens[start:]

            if len(values) != expected_values:
                continue

            if state in ["Countrywide", "CW w/o Texas"]:
                continue

            rows.append([state] + values)

    return rows


with pdfplumber.open(PDF_PATH) as pdf:

    premium_rows = extract_table(pdf, "Table 1C", 5)
    loss_rows = extract_table(pdf, "Table 26C", 6)


premium_df = pd.DataFrame(
    premium_rows,
    columns=[
        "STATENAME",
        "premium_2023",
        "premium_2022",
        "premium_2021",
        "premium_2020",
        "premium_2019"
    ]
)

loss_df = pd.DataFrame(
    loss_rows,
    columns=[
        "STATENAME",
        "pure_premium_2022",
        "pure_premium_2021",
        "pure_premium_2020",
        "loss_ratio_2022",
        "loss_ratio_2021",
        "loss_ratio_2020"
    ]
)

# Convert numeric columns; n/a becomes NaN
for col in premium_df.columns[1:]:
    premium_df[col] = pd.to_numeric(
        premium_df[col].str.replace(",", ""),
        errors="coerce"
    )

for col in loss_df.columns[1:]:
    loss_df[col] = pd.to_numeric(
        loss_df[col].str.replace(",", ""),
        errors="coerce"
    )

# Merge both NAIC tables by state
insurance_df = premium_df.merge(
    loss_df,
    on="STATENAME",
    how="outer",
    validate="one_to_one"
)

insurance_df = insurance_df.sort_values("STATENAME")

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
insurance_df.to_csv(OUTPUT_PATH, index=False)

print("\nNAIC DATA EXTRACTION COMPLETED!")
print("Rows:", len(insurance_df))
print("Columns:", len(insurance_df.columns))
print("Saved:", OUTPUT_PATH)

print("\n2022 Insurance Data Preview:")
print(
    insurance_df[
        [
            "STATENAME",
            "premium_2022",
            "pure_premium_2022",
            "loss_ratio_2022"
        ]
    ].head(10).to_string(index=False)
)

print("\nMissing values:")
print(
    insurance_df[
        [
            "premium_2022",
            "pure_premium_2022",
            "loss_ratio_2022"
        ]
    ].isna().sum()
)

print("\nUnique jurisdictions:", insurance_df["STATENAME"].nunique())
