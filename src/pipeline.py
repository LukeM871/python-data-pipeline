from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from .utils import ensure_dir

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "sample.csv"
OUT_DIR = ROOT / "reports" / "figures"

def load() -> pd.DataFrame:
    """Load raw CSV data."""
    return pd.read_csv(RAW)

def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Remove missing and invalid entries."""
    df = df.dropna().copy()
    if "value" in df.columns:
        df["value"] = pd.to_numeric(df["value"], errors="coerce")
        df = df.dropna(subset=["value"])
    return df

def summarize(df: pd.DataFrame) -> pd.DataFrame:
    """Generate descriptive statistics."""
    return df.describe(include="all").transpose()

def visualize(df: pd.DataFrame):
    """Plot a time-series graph and save as PNG."""
    ensure_dir(OUT_DIR)
    if "date" in df.columns and "value" in df.columns:
        df_sorted = df.sort_values("date")
        plt.figure()
        plt.plot(pd.to_datetime(df_sorted["date"]), df_sorted["value"])  # no explicit colors
        plt.title("Value over Time")
        plt.xlabel("Date")
        plt.ylabel("Value")
        plt.tight_layout()
        plt.savefig(OUT_DIR / "timeseries.png", dpi=160)

def run() -> pd.DataFrame:
    df = load()
    df = clean(df)
    summary = summarize(df)
    visualize(df)
    return summary
