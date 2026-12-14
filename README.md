<!-- # US Traffic Safety & Insurance Analytics

A reproducible Python data analytics project comparing state-level traffic safety indicators with auto-insurance costs across the 50 US states and the District of Columbia (51 jurisdictions).

> **Data integrity note:** This repository does not contain fabricated observations. Add source-derived data to `data/raw/` using the schemas below, then run the analysis. The reported premium/loss correlation (r ≈ 0.62) is a hypothesis to verify, not a value forced by the code.

## Project goals

- Clean and validate state-level traffic and insurance data.
- Explore speeding-, alcohol-, and distraction-related fatal-crash indicators.
- Compare traffic risk indicators with insurance premiums and incurred losses.
- Calculate Pearson correlations and create publication-ready charts.
- Rank jurisdictions using a transparent, documented risk indicator.

## Technology

Python 3.10+, pandas, NumPy, Matplotlib, Seaborn, SciPy, Jupyter.

## Data sources

1. **NHTSA Fatality Analysis Reporting System (FARS):** nationwide fatal-crash census and annual downloadable data.
   - https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars
   - FARS covers the 50 states, DC, and Puerto Rico. This project filters to the 50 states + DC.
2. **NHTSA State Traffic Safety Information (STSI):** state-level safety profiles and measures.
   - https://data.transportation.gov/Automobiles/State-Traffic-Safety-Information-STSI-FARS-Acciden/34up-ii43
3. **NAIC Auto Insurance Database Report (2022/2023):** state-level premiums/expenditures and insurance-market statistics.
   - https://content.naic.org/sites/default/files/publication-aut-pb-auto-insurance-database.pdf

Use the same year, or the closest defensible year, for traffic and insurance measures. Record the selected years in the final report. Do not compare mismatched periods without explaining the limitation.

## Expected input file

Create `data/raw/state_traffic_insurance.csv` with one row per jurisdiction and these columns:

| Column | Meaning |
|---|---|
| `state` | State name or District of Columbia |
| `fatalities` | Total traffic fatalities for selected year |
| `fatality_rate` | Fatalities per 100,000 population (or another clearly documented denominator) |
| `speeding_fatalities` | Fatalities in crashes where speeding was a factor |
| `alcohol_fatalities` | Fatalities in alcohol-impaired-driving crashes |
| `distracted_fatalities` | Fatalities in distraction-affected crashes |
| `avg_premium` | Average auto-insurance premium/expenditure in USD |
| `incurred_losses` | Incurred losses in USD, preferably per exposure/car-year |

**Important:** The four traffic fields must use consistent definitions and years. If source data supplies counts rather than rates, do not compare raw counts across differently sized states as though they were risk rates. Prefer per-population or per-vehicle exposure rates. Do not mix aggregate state-dollar losses with per-vehicle premiums in a correlation.

A blank CSV template is provided at `data/raw/state_traffic_insurance_template.csv`.

## Setup

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## Run

1. Populate `data/raw/state_traffic_insurance.csv` from the sources above.
2. Run the pipeline:

```bash
python -m src.run_analysis
```

3. Open `notebooks/traffic_insurance_analysis.ipynb` and run all cells for the guided analysis.

Outputs are saved to:
- `data/processed/cleaned_state_data.csv`
- `outputs/figures/`
- `outputs/analysis_summary.txt`

## Risk score methodology

The script creates a simple exploratory composite score from available normalized risk rates:
- fatality rate
- speeding-related fatality rate
- alcohol-related fatality rate
- distraction-related fatality rate

Each available component is standardized (z-score) and averaged. This is a descriptive ranking tool, not a validated actuarial or causal risk model. Review the component definitions before interpreting ranks.

## Analysis questions

1. Which jurisdictions have the highest fatality rates?
2. Which risky-driving indicator has the strongest association with fatality rate?
3. Is average premium associated with incurred losses?
4. Does the association remain similar when using per-exposure loss measures?
5. Which states appear as outliers, and what contextual factors might explain them?

## Limitations

- FARS is a fatal-crash census, not a census of all collisions or insurance claims.
- “Speeding”, “alcohol-impaired”, and “distracted” indicators have source-specific definitions and may overlap.
- Insurance premiums are influenced by regulation, repair costs, litigation, weather, theft, coverage mix, and demographics—not only crash risk.
- Correlation does not establish causation.
- State-level aggregation can hide within-state differences (ecological fallacy).

## Suggested resume wording

After running the analysis, replace generic descriptions with verified results:

- Cleaned and analyzed state-level US traffic-safety and auto-insurance data using Python, Pandas, and NumPy.
- Conducted exploratory analysis and Pearson correlation testing across fatality rates, risky-driving indicators, premiums, and incurred losses.
- Built Seaborn correlation heatmaps and Matplotlib state-ranking/scatter charts to communicate findings.

Only include numeric results that are reproduced by your final dataset and notebook. -->















# US Traffic Safety & Insurance Analytics (2022)

An end-to-end data analytics project exploring fatal traffic crashes, driver-related risk factors, and auto liability insurance metrics across 50 US states and the District of Columbia.

## Project Overview

This project combines the National Highway Traffic Safety Administration (NHTSA) Fatality Analysis Reporting System (FARS) 2022 data with the National Association of Insurance Commissioners (NAIC) Auto Insurance Database Report.

The objective is to explore state-level patterns in fatal crashes and examine how selected traffic safety indicators relate to auto liability insurance metrics.

## Tools & Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- PDFPlumber
- Git and GitHub

## Dataset Sources

1. **NHTSA FARS 2022** – Fatal crash, vehicle, and driver-related information.
2. **NAIC Auto Insurance Database Report** – 2022 state-level liability average premiums, pure premiums, and loss ratios.

Raw datasets are stored in `data/raw/`. Processed datasets are stored in `data/processed/`.

## Project Structure

```text
US-Traffic-Safety-Insurance-Analytics/
│
├── data/
│   ├── raw/
│   │   ├── FARS_2022/
│   │   └── NAIC_Insurance_Report.pdf
│   └── processed/
│       ├── state_traffic_safety_2022.csv
│       ├── naic_insurance_2022.csv
│       └── traffic_insurance_2022.csv
│
├── notebooks/
├── outputs/
│   ├── figures/
│   ├── correlation_matrix.csv
│   └── state_wise_insights.csv
│
├── src/
│   ├── build_traffic_dataset.py
│   ├── inspect_dataset.py
│   ├── inspect_risk_factors.py
│   ├── check_risk_codes.py
│   ├── inspect_naic_pdf.py
│   ├── extract_naic_data.py
│   ├── merge_datasets.py
│   ├── correlation_analysis.py
│   ├── correlation_visualization.py
│   ├── state_insights.py
│   └── traffic_visualization.py
│
├── README.md
└── requirements.txt
```

## Key Analysis

### Traffic Safety Analysis

- Analyzed 2022 fatal crash records across 51 US jurisdictions.
- Aggregated fatal crashes and fatalities by state.
- Identified fatal crashes involving speeding, alcohol, and distraction indicators.
- Compared state-level risk-factor involvement percentages.

### Insurance Analysis

- Extracted 2022 liability average premiums from NAIC Table 1C.
- Extracted 2022 total liability pure premiums and loss ratios from NAIC Table 26C.
- Combined both insurance tables into a state-level dataset.

### Correlation Analysis

Calculated Pearson correlations between insurance metrics and selected traffic indicators.

**Premium vs Pure Premium**

- Pearson correlation: **0.976**
- Valid observations: **50 jurisdictions**
- Interpretation: Very strong positive linear association.

Other observed relationships:

| Variables | Pearson r |
|---|---:|
| Pure Premium vs Loss Ratio | 0.634 |
| Drinking Involvement vs Loss Ratio | -0.503 |
| Speeding Involvement vs Premium | 0.042 |
| Distraction Involvement vs Pure Premium | 0.008 |

These are exploratory state-level associations and do not establish causation.

## Key Findings

- Florida recorded the highest 2022 liability average premium: **$1,112.13**.
- North Dakota recorded the lowest: **$308.19**.
- California recorded the highest number of fatal crashes in the analyzed FARS dataset: **4,218**.
- California also recorded the highest number of fatalities: **4,539**.
- Liability average premium and pure premium showed a strong positive correlation across the 50 jurisdictions with available pure premium data.

## Visualizations

The project generates the following charts:

1. Top 10 jurisdictions by fatalities.
2. Traffic risk-factor involvement comparison.
3. State-level risk-factor percentage comparison.
4. Insurance and traffic correlation heatmap.
5. Liability average premium vs pure premium scatter plot.

Charts are saved in `outputs/figures/`.

## How to Run

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd US-Traffic-Safety-Insurance-Analytics
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Prepare source data

Download the NHTSA FARS 2022 national CSV dataset and place its extracted files inside:

```text
data/raw/FARS_2022/
```

Place the NAIC report at:

```text
data/raw/NAIC_Insurance_Report.pdf
```

### 4. Run the analysis pipeline

```bash
python -m src.build_traffic_dataset
python -m src.extract_naic_data
python -m src.merge_datasets
python -m src.traffic_visualization
python -m src.correlation_analysis
python -m src.correlation_visualization
python -m src.state_insights
```

## Important Methodological Notes

- FARS focuses on fatal motor vehicle crashes; it does not represent all road crashes.
- `fatal_crashes` means crashes involving at least one fatality, not total collisions.
- Speeding, alcohol, and distraction indicators represent involvement in fatal crashes, not proof of causation.
- Risk-factor categories may overlap; one crash can involve multiple indicators.
- State-level counts are not population-adjusted or vehicle-exposure-adjusted rates.
- Texas has no reported 2022 pure premium in the extracted NAIC table. It is treated as missing, not zero.
- The premium vs pure premium correlation uses 50 jurisdictions because Texas is excluded from that calculation.
- Results are descriptive and exploratory, not causal or predictive.

## Future Improvements

- Add state population and vehicle-miles-traveled data to calculate exposure-adjusted fatality rates.
- Explore multi-year trends.
- Add statistical significance testing and confidence intervals.
- Develop an interactive dashboard using Power BI or Streamlit.
- Investigate additional insurance and traffic safety variables.

## Author

**Anil Tawde**

Data Analytics Portfolio Project

**Skills demonstrated:** Data Cleaning, Data Extraction, Data Transformation, Exploratory Data Analysis, Data Visualization, Correlation Analysis, and Python.