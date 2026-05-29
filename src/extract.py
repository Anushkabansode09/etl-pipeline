import pandas as pd
import os

def extract(filepath: str) -> pd.DataFrame:
    print(f"[EXTRACT] Reading data from {filepath}")
    df = pd.read_csv(filepath, low_memory=False)
    print(f"[EXTRACT] Raw shape: {df.shape}")
    return df