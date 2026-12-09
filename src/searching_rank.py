import time
import pandas as pd

def _ke_int(rank):
    if isinstance(rank, bool):
        return None
    try:
        angka = float(rank)
    except (TypeError, ValueError):
        return None
    return int(angka) if angka.is_integer() else None

def _binary_search(ranks, target):
    low, high, langkah = 0, len(ranks) - 1, 0
    while low <= high:
        langkah += 1
        mid = (low + high) // 2
        if ranks[mid] == target:
            return mid, langkah
        if ranks[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, langkah

def _linear_search(ranks, target):
    langkah = 0
    for i in range(len(ranks)):
        langkah += 1
        if ranks[i] == target:
            return i, langkah
    return -1, langkah

def binary_search_rank(data: pd.DataFrame, rank) -> pd.DataFrame:
    target = _ke_int(rank)
    posisi = -1
    if target is not None:
        posisi, _ = _binary_search(data["Rank"].tolist(), target)
    if posisi == -1:
        return data.iloc[0:0].copy()
    return data.iloc[[posisi]].reset_index(drop=True)

def _rata_waktu(fungsi, ranks, target, repeat):
    mulai = time.perf_counter()
    for _ in range(repeat):
        fungsi(ranks, target)
    return (time.perf_counter() - mulai) / repeat

def compare_rank_search(data: pd.DataFrame, rank, repeat: int = 200) -> dict:
    target = _ke_int(rank)
    if target is None or len(data) == 0:
        raise ValueError("Rank harus angka bulat dan dataset tidak boleh kosong.")
    ranks = data["Rank"].tolist()
    return {
        "rank": target,
        "n_data": len(ranks),
        "linear_steps": _linear_search(ranks, target)[1],
        "binary_steps": _binary_search(ranks, target)[1],
        "linear_time_sec": _rata_waktu(_linear_search, ranks, target, repeat),
        "binary_time_sec": _rata_waktu(_binary_search, ranks, target, repeat),
    }
