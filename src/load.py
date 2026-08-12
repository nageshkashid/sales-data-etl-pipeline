import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine


def load_data(df, database_url, table_name):
    try:
        engine = create_engine(database_url)

        df.to_sql(
            table_name,
            con=engine,
            if_exists="replace",
            index=False
        )

        print(f"Loaded {len(df)} records into '{table_name}' table")

    except Exception as e:
        print(f"An error occurred while loading data: {e}")


if __name__ == "__main__":

    from extract import extract_data
    from transform import transform_data

    # Project directory
    base_dir = Path(__file__).resolve().parent.parent

    # Raw CSV file
    file_path = base_dir / "data" / "raw_sales.csv"

    # Extract
    df = extract_data(file_path)

    # Transform
    transformed_df = transform_data(df)

    # MySQL connection
    database_url = "mysql+pymysql://root:104518@localhost:3306/sales_db"

    # Load
    load_data(
        transformed_df,
        database_url,
        "sales"
    )