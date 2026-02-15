"""Quick dataset sanity check for the demand forecasting notebook.

Usage:
  python -m src.quickcheck --data data/raw/<file>.csv

This prints shape, columns, date parsing health, and missing values.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=str, required=True)
    parser.add_argument("--date_col", type=str, default="Date")
    args = parser.parse_args()

    df = pd.read_csv(Path(args.data))
    print("Shape:", df.shape)
    print("\nColumns:", list(df.columns))

    if args.date_col in df.columns:
        d = pd.to_datetime(df[args.date_col], errors="coerce")
        print(f"\nDate parse success rate for '{args.date_col}': {d.notna().mean():.2%}")
        if d.notna().any():
            print("Date range:", d.min(), "→", d.max())

    print("\nMissing values (top 15):")
    print(df.isna().sum().sort_values(ascending=False).head(15))

    print("\nHead:")
    print(df.head(5).to_string(index=False))


if __name__ == "__main__":
    main()
