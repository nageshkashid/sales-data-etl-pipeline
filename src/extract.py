import pandas as pd
from pathlib import Path


def extract_data(file_path):
    try:
        df = pd.read_csv(file_path)
        print(f"Extracted {len(df)} records")
        return df
    except Exception as e:
        print(f"An error occurred while extracting data: {e}")
        return pd.DataFrame()


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent.parent
    file_path = base_dir / "data" / "raw_sales.csv"

    df = extract_data(file_path)

    print(df.head())
    print(df.columns.tolist())