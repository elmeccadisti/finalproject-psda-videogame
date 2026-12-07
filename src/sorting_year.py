# src/sorting_year.py
# Orang 2: Merge Sort Year (ascending, stable, missing values at the end)

import time
import pandas as pd


def merge_sort_year(data):
    """
    Mengurutkan DataFrame berdasarkan Year dari tahun terkecil ke terbesar
    menggunakan Merge Sort manual.

    Merge Sort bersifat stabil: baris dengan tahun sama tetap dalam
    urutan relatif awal. Year kosong/non-numerik diletakkan di akhir.
    """
    if data.empty:
        return data.copy()

    if "Year" not in data.columns:
        raise ValueError("Kolom Year tidak ditemukan.")

    rows = data.to_dict("records")

    def year_value(row):
        return pd.to_numeric(row["Year"], errors="coerce")

    def merge_sort(items):
        if len(items) <= 1:
            return items

        tengah = len(items) // 2
        kiri = merge_sort(items[:tengah])
        kanan = merge_sort(items[tengah:])

        hasil = []
        i = 0
        j = 0

        while i < len(kiri) and j < len(kanan):
            year_kiri = year_value(kiri[i])
            year_kanan = year_value(kanan[j])

            kiri_kosong = pd.isna(year_kiri)
            kanan_kosong = pd.isna(year_kanan)

            if kiri_kosong and kanan_kosong:
                # Ambil kiri terlebih dahulu agar stabil.
                hasil.append(kiri[i])
                i += 1
            elif kiri_kosong:
                hasil.append(kanan[j])
                j += 1
            elif kanan_kosong:
                hasil.append(kiri[i])
                i += 1
            elif year_kiri <= year_kanan:
                # <= menjaga kestabilan untuk tahun yang sama.
                hasil.append(kiri[i])
                i += 1
            else:
                hasil.append(kanan[j])
                j += 1

        hasil += kiri[i:]
        hasil += kanan[j:]
        return hasil

    sorted_rows = merge_sort(rows)
    return pd.DataFrame(sorted_rows, columns=data.columns).reset_index(drop=True)


def benchmark_merge_sort_year(data):
    """Mengembalikan (hasil sorting, waktu eksekusi dalam detik)."""
    start = time.perf_counter()
    result = merge_sort_year(data)
    execution_time = time.perf_counter() - start
    return result, execution_time
