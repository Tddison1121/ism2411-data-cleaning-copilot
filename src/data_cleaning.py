
"""
data_cleaning.py
----------------
This script loads a messy sales dataset, cleans it using consistant steps, and exports a cleaned CSV ready to be analyzed.
It handles missing values, removes duplicates, and standardizes date formats.
"""

import pandas as pd


#step 1
# Load the messy dataset
#why: keeping loading logic separate makes the code reusable and easier to maintain
def load_data(file_path: str) -> pd.DataFrame:
    """Load data from a CSV file into a DataFrame."""
    df = pd.read_csv(file_path)
    return df


#step 2
#standardizes coulmn names: lowercase, no spaces
#why: predictable column names make data manipulation easier and less error-prone
def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Standardize column names to lowercase and replace spaces with underscores."""
    df.columns = df.columns.str.lower().str.strip().str.replace(' ', '_')
    df = df.rename(columns={
        "prodname": "product_name",
        "category": "category",
        "price": "price",
        "qty": "quantity",
        "quantity_sold": "quantity",
        "date_sold": "date_sold"
    })
    return df


#step 3
#strip whitespace from text fields
#why: messy data often has unwanted spaces that can affect analysis
def strip_whitespace(df: pd.DataFrame) -> pd.DataFrame:
    """Strip leading and trailing whitespace from string columns."""
    str_cols = df.select_dtypes(include=['object']).columns
    for col in str_cols:
        df[col] = df[col].str.strip()
    return df

#step 3.5 (because this is after made my other steps)
#convert price and quantity to numeric values
#why: messy csvs often have these as strings, which hinders analysis
def convert_numeric(df: pd.DataFrame) -> pd.DataFrame:
    """Convert 'price' and 'quantity' columns to numeric types."""
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')
    return df



#step 4
#handle missing values by dropping rows with any missing price/quantity
#why: missing critical data can skew analysis, so removing incomplete records is necessary
def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Drop rows with missing values in 'price' or 'quantity' columns."""
    df = df.dropna(subset=['price', 'quantity'])
    return df


#step 5
#remove invalid rows (negitive prices/quantities)
#why: negative values in sales data are typically errors that need to be cleaned
def remove_invalid_rows(df: pd.DataFrame) -> pd.DataFrame:
    """Remove rows with negative values in 'price' or 'quantity' columns."""
    df = df[(df['price'] >= 0) & (df['quantity'] >= 0)]
    return df



#step 6
#pipeline runner
if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = strip_whitespace(df_clean)
    df_clean = convert_numeric(df_clean)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)
    df_clean.to_csv(cleaned_path, index=False)
    print("Cleaning complete. First few rows:")
    print(df_clean.head())

