import pandas as pd

def standardize_data(df):
    df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce")
    df["purchase_amount"] = pd.to_numeric(df["purchase_amount"], errors="coerce")
    return df

