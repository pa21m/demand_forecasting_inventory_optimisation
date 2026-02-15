# Demand Forecasting & Inventory Optimisation (SARIMAX)

An end-to-end time series project that forecasts daily demand using **SARIMAX** and converts forecast uncertainty into practical inventory decisions (Safety Stock, Reorder Point, and Order-Up-To Level).

## What’s inside

- Full notebook workflow (cleaning → diagnostics → model selection → evaluation → inventory policy)
- Minimal helper script for dataset sanity checks (`src/quickcheck.py`)


## Repo structure

```
.
├── notebooks/
│   └── demand_forecasting_inventory_optimization.ipynb
├── src/
│   └── quickcheck.py
├── data/
│   └── raw/                # dataset goes here (git-ignored)
├── reports/
│   └── figures/
├── DATA.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Data

Download the dataset using the link in the tutorial and place it in:

```
data/raw/
```

(See `DATA.md`.)

Optional quick check:

```bash
python -m src.quickcheck --data data/raw/<your_file>.csv
```

## Run

Open:

- `notebooks/demand_forecasting_inventory_optimization.ipynb`

## Portfolio write-up (problem → approach → result)

**Problem:** Demand uncertainty drives stockouts and excess inventory. The goal is to forecast demand realistically and translate forecast risk into inventory decisions.

**Approach:** Clean and validate daily demand data, hold out the most recent period for testing, select a SARIMAX model via AIC-based search, evaluate forecasts on future data, and compute inventory policies using forecast intervals and target service levels.

**Result:** A reproducible workflow that links forecasting accuracy to operational levers (safety stock, reorder points), providing a clear foundation for extending into richer forecasting features or cost-based optimisation.

---

## Credits & References

- **Tutorial reference (includes dataset download link):**  
  https://amanxai.com/2023/08/28/demand-forecasting-and-inventory-optimization-using-python/
