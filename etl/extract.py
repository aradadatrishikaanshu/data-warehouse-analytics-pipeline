from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

def extract():
    return {
        "customers": pd.read_csv(RAW / "customers.csv"),
        "products": pd.read_csv(RAW / "products.csv"),
        "orders": pd.read_csv(RAW / "orders.csv"),
    }

if __name__ == "__main__":
    data = extract()
    for name, df in data.items():
        print(f"{name}: {len(df)} rows")
