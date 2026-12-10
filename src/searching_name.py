
import pandas as pd


def _get_name_key(df, position):
    """
    Mengambil nama game dalam format case-insensitive.
    """
    name = df.iloc[position]["Name"]

    if pd.isna(name):
        return ""

    return str(name).casefold()


def binary_search_exact(sorted_df, target):
    """
    Binary Search untuk mencari seluruh nama game
    yang sama persis dengan target.

    DataFrame harus sudah diurutkan berdasarkan Name
    menggunakan merge_sort_name().

    Parameter:
        sorted_df (pd.DataFrame): Dataset yang sudah diurutkan.
        target (str): Nama game yang dicari.

    Return:
        pd.DataFrame: Seluruh baris yang memiliki nama sesuai target.
    """
    if "Name" not in sorted_df.columns:
        raise ValueError("Dataset harus memiliki kolom 'Name'.")

    if not isinstance(target, str) or not target.strip():
        return sorted_df.iloc[0:0].copy()

    target = target.strip().casefold()

    left = 0
    right = len(sorted_df) - 1
    found_position = -1

    # Mencari salah satu posisi yang cocok.
    while left <= right:
        middle = (left + right) // 2
        current_name = _get_name_key(sorted_df, middle)

        if current_name == target:
            found_position = middle
            break
        elif current_name < target:
            left = middle + 1
        else:
            right = middle - 1

    if found_position == -1:
        return sorted_df.iloc[0:0].copy()

    # Menemukan batas awal nama yang sama.
    first = found_position

    while first > 0:
        if _get_name_key(sorted_df, first - 1) == target:
            first -= 1
        else:
            break

    # Menemukan batas akhir nama yang sama.
    last = found_position

    while last < len(sorted_df) - 1:
        if _get_name_key(sorted_df, last + 1) == target:
            last += 1
        else:
            break

    return sorted_df.iloc[first:last + 1].copy()


def lower_bound(sorted_df, prefix):
    """
    Mencari posisi pertama yang memiliki nilai Name
    lebih besar atau sama dengan prefix.

    DataFrame harus sudah diurutkan berdasarkan Name.
    """
    left = 0
    right = len(sorted_df)

    while left < right:
        middle = (left + right) // 2
        current_name = _get_name_key(sorted_df, middle)

        if current_name < prefix:
            left = middle + 1
        else:
            right = middle

    return left


def binary_search_prefix(sorted_df, prefix):
    """
    Binary Search untuk mencari seluruh nama game
    yang diawali dengan prefix.

    DataFrame harus sudah diurutkan berdasarkan Name.

    Parameter:
        sorted_df (pd.DataFrame): Dataset yang sudah diurutkan.
        prefix (str): Awalan nama game yang dicari.

    Return:
        pd.DataFrame: Seluruh baris yang memiliki awalan sesuai prefix.
    """
    if "Name" not in sorted_df.columns:
        raise ValueError("Dataset harus memiliki kolom 'Name'.")

    if not isinstance(prefix, str) or not prefix.strip():
        return sorted_df.iloc[0:0].copy()

    prefix = prefix.strip().casefold()

    # Mencari posisi awal kandidat prefix.
    position = lower_bound(sorted_df, prefix)

    result_positions = []

    # Mengumpulkan semua nama yang diawali prefix.
    while position < len(sorted_df):
        current_name = _get_name_key(sorted_df, position)

        if current_name.startswith(prefix):
            result_positions.append(position)
            position += 1
        else:
            break

    if not result_positions:
        return sorted_df.iloc[0:0].copy()

    return sorted_df.iloc[result_positions].copy()
