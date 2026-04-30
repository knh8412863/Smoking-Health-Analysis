"""Data loading helpers for the smoking health analysis project."""

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "smoking_health_data.csv"


def load_smoking_health_data(path=DATA_PATH, encoding="utf-8"):
    """Load the smoking health dataset as a pandas DataFrame."""
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    return pd.read_csv(path, encoding=encoding)


if __name__ == "__main__":
    data = load_smoking_health_data()
    print(data.shape)
    print(data.head())

