"""Validate melanoma mortality association from the frozen county-level workbook.

This checks the published Pearson r and reports complete-case sample sizes.
The 99th percentile is computed among complete mortality/density cases,
matching the manuscript and original plotting code.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import pearsonr

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "Appalachia_Master_Analysis_Dataset.xlsx"

def main():
    df = pd.read_excel(SOURCE, sheet_name="County_Level_Data")
    for col in ("derms_per_100k", "melanoma_mortality"):
        df[col] = pd.to_numeric(df[col], errors="coerce")
    complete = df.dropna(subset=["derms_per_100k", "melanoma_mortality"])
    threshold = complete["derms_per_100k"].quantile(0.99)
    filtered = complete.loc[complete["derms_per_100k"] <= threshold]
    print(f"Counties in workbook: {len(df)}")
    print(f"Mortality observed: {df['melanoma_mortality'].notna().sum()}")
    print(f"Complete cases: {len(complete)}")
    print(f"99th percentile density cutoff (complete mortality cases): {threshold:.8f}")
    print(f"Filtered complete cases: {len(filtered)}")
    if len(filtered) < 3:
        raise ValueError("Insufficient complete cases")
    r_all, p_all = pearsonr(complete["derms_per_100k"], complete["melanoma_mortality"])
    print(f"Unfiltered Pearson r={r_all:.6f}; p={p_all:.9g}")
    r, p = pearsonr(filtered["derms_per_100k"], filtered["melanoma_mortality"])
    print(f"Filtered Pearson r={r:.6f}; p={p:.9g}")
    print("Published reference: r approximately -0.24, p < 0.001")
    if not (len(complete) == 581 and len(filtered) == 575 and np.isclose(r, -0.236519, atol=1e-5) and p < 0.001):
        raise AssertionError("Mortality correlation does not match the reported reference")
    print("PASS: mortality correlation within documented tolerance")

if __name__ == "__main__":
    main()
