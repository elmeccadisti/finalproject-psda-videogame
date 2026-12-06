from pathlib import Path
import pandas as pd


def clean_vgsales(df: pd.DataFrame) -> pd.DataFrame:
    df_clean = df.copy()

    # 1. Rapikan nama kolom
    df_clean.columns = df_clean.columns.astype(str).str.strip()

    # 2. Rapikan kolom teks tanpa menghapus sufiks wilayah (mis. '(JP sales)')
    text_cols = ["Name", "Platform", "Genre", "Publisher"]
    for col in text_cols:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].astype("string").str.strip()
            df_clean[col] = df_clean[col].str.replace(r"\s+", " ", regex=True)

    # 3. Tangani Year: token N/A menjadi NA, ubah ke nullable Int64 (tetap biarkan NaN)
    if "Year" in df_clean.columns:
        df_clean["Year"] = df_clean["Year"].replace(
            to_replace=r"(?i)^\s*(n/a|na)\s*$",
            value=pd.NA,
            regex=True,
        )
        df_clean["Year"] = pd.to_numeric(df_clean["Year"], errors="coerce").astype("Int64")

    # 4. Tangani Publisher: kosong atau N/A diisi 'Unknown'
    if "Publisher" in df_clean.columns:
        df_clean["Publisher"] = df_clean["Publisher"].replace(
            to_replace=r"(?i)^\s*(n/a|na)\s*$",
            value=pd.NA,
            regex=True,
        )
        df_clean["Publisher"] = df_clean["Publisher"].fillna("Unknown")

        # Seragamkan variasi penulisan Publisher
        publisher_mapping = {
            "Bigben Interactive": "Big Ben Interactive",
            "Milestone S.r.l": "Milestone S.r.l.",
        }
        df_clean["Publisher"] = df_clean["Publisher"].replace(publisher_mapping)

    # 5. Hapus duplikat identik di seluruh kolom selain Rank (Madden NFL 13 tetap aman)
    cols_except_rank = [c for c in df_clean.columns if c != "Rank"]
    df_clean = df_clean.drop_duplicates(subset=cols_except_rank, keep="first").reset_index(drop=True)

    return df_clean


def load_data(filepath: str | Path | None = None) -> pd.DataFrame:
    if filepath is None:
        project_root = Path(__file__).resolve().parent.parent
        filepath = project_root / "data" / "vgsales.csv"

    df_raw = pd.read_csv(filepath)
    return clean_vgsales(df_raw)
