import pandas as pd

def detect_duplicates(df):
    return df[df.duplicated(subset=['vendor_id', 'amount', 'date'], keep=False)]

def detect_price_spike(df, vendors):
    merged = df.merge(vendors, on="vendor_id")
    merged["spike"] = merged["amount"] - merged["baseline_price"]
    return merged[merged["spike"] > 2000]