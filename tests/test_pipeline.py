import io
import pandas as pd
from src.pipeline import clean, summarize

def test_clean_removes_invalid_and_missing():
    csv = io.StringIO(
        "date,value,category\n"
        "2025-01-01,10,A\n"
        "2025-01-02,not_a_number,B\n"
        "2025-01-03,,A\n"
        "2025-01-04,14,B\n"
    )
    df = pd.read_csv(csv)
    cleaned = clean(df)
    # After cleaning: rows with invalid/missing 'value' should be gone (keep 2)
    assert len(cleaned) == 2
    assert cleaned["value"].dtype.kind in ("i", "u", "f")

def test_summarize_has_value_stats():
    csv = io.StringIO(
        "date,value,category\n"
        "2025-01-01,10,A\n"
        "2025-01-02,12,B\n"
    )
    df = pd.read_csv(csv)
    summary = summarize(df)
    # Expect 'value' row present with numeric stats like mean
    assert "value" in summary.index
    assert "mean" in summary.columns
