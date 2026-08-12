import pandas as pd

from pathlib import Path


def transform_data(df):
    try:
        # 1. Remove duplicate records
        df = df.drop_duplicates()

        # 2. Remove completely empty rows
        df = df.dropna(how="all")

        # 3. Clean column names
        df.columns = df.columns.str.strip()
        df.columns = df.columns.str.replace(" ", "_")

        # 4. Convert date columns
        df["Order_Date"] = pd.to_datetime(
            df["Order_Date"],
            errors="coerce"
        )

        df["Ship_Date"] = pd.to_datetime(
            df["Ship_Date"],
            errors="coerce"
        )

        # 5. Convert numeric columns
        numeric_columns = [
            "Units_Sold",
            "Unit_Price",
            "Unit_Cost",
            "Total_Revenue",
            "Total_Cost",
            "Total_Profit"
        ]

        for column in numeric_columns:
            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )

        # 6. Remove rows with missing important values
        df = df.dropna(
            subset=[
                "Order_ID",
                "Order_Date",
                "Ship_Date",
                "Units_Sold",
                "Total_Revenue",
                "Total_Cost",
                "Total_Profit"
            ]
        )

        # 7. Calculate shipping days
        df["Shipping_Days"] = (
            df["Ship_Date"] - df["Order_Date"]
        ).dt.days

        print(f"Transformed {len(df)} records")

        return df

    except Exception as e:
        print(f"An error occurred while transforming data: {e}")
        return pd.DataFrame()


if __name__ == "__main__":

    from extract import extract_data

    base_dir = Path(__file__).resolve().parent.parent
    file_path = base_dir / "data" / "raw_sales.csv"

    df = extract_data(file_path)

    transformed_df = transform_data(df)

    print(transformed_df.head())
    print(transformed_df.info())

    output_file = base_dir / "data" / "transformed_sales.csv"

    transformed_df.to_csv(output_file, index=False)

    print(f"Transformed data saved to: {output_file}")