
import pandas as pd


def _get_name_key(df, position):
    """
    Mengambil nama game dalam format case-insensitive.
    Nama kosong atau NaN diperlakukan sebagai string kosong.
    """
    name = df.iloc[position]["Name"]

    if pd.isna(name):
        return ""

    return str(name).casefold()


def _merge(indices, left, right, df):
    """
    Menggabungkan dua bagian indeks berdasarkan Name A-Z.
    Menggunakan perbandingan stabil.
    """
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        left_name = _get_name_key(df, left[i])
        right_name = _get_name_key(df, right[j])

        if left_name <= right_name:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def _merge_sort(indices, df):
    """
    Implementasi rekursif Merge Sort.
    """
    if len(indices) <= 1:
        return indices

    middle = len(indices) // 2

    left = _merge_sort(indices[:middle], df)
    right = _merge_sort(indices[middle:], df)

    return _merge(indices, left, right, df)


def merge_sort_name(df):
    """
    Mengurutkan DataFrame berdasarkan kolom Name A-Z
    menggunakan algoritma Merge Sort.

    Parameter:
        df (pd.DataFrame): Dataset video game.

    Return:
        pd.DataFrame: Dataset yang sudah diurutkan berdasarkan Name.
    """
    if "Name" not in df.columns:
        raise ValueError("Dataset harus memiliki kolom 'Name'.")

    if df.empty:
        return df.copy()

    indices = list(range(len(df)))
    sorted_indices = _merge_sort(indices, df)

    return df.iloc[sorted_indices].copy()
