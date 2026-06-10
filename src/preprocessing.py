import pandas as pd

def clean_data(df):
    """
    Basic data cleaning steps for IPL dataset
    """

    # Drop unwanted column if exists
    df = df.drop(columns=["Unnamed: 0"], errors="ignore")

    # Standardize column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Convert date if exists
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Fill missing values (basic safe handling)
    df = df.fillna(0)

    print("Data Cleaning Completed!")
    print("Shape after cleaning:", df.shape)

    return df