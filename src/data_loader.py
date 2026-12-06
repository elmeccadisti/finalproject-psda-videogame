import pandas as pd

def load_data(file_path="data/vgsales.csv"):
    df = pd.read_csv(file_path)

    # Membersihkan kolom Year
    df["Year"] = pd.to_numeric(
        df["Year"], errors="coerce"
    ).astype("Int64")

    # Mengisi Publisher yang kosong
    df["Publisher"] = df["Publisher"].fillna("Unknown")

    return df
