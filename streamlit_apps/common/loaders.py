from pathlib import Path
from functools import lru_cache
import pandas as pd

@lru_cache(maxsize=8)
def read_parquet_cached(path: str) -> pd.DataFrame:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"File not found: {p}")
    return pd.read_parquet(p)

@lru_cache(maxsize=8)
def read_csv_cached(path: str, **kwargs) -> pd.DataFrame:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"File not found: {p}")
    return pd.read_csv(p, **kwargs)