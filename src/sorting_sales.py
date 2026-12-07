# src/sorting_sales.py
# Orang 2: Quick Sort Global_Sales (descending)

import time
import pandas as pd


def quick_sort_sales(data):
    """
    Mengurutkan DataFrame berdasarkan Global_Sales dari terbesar ke terkecil
    menggunakan Quick Sort manual.

    Data dengan nilai Global_Sales sama mempertahankan urutan awal.
    Nilai kosong/non-numerik ditempatkan di akhir.
    """
    if data.empty:
        return data.copy()

    if "Global_Sales" not in data.columns:
        raise ValueError("Kolom Global_Sales tidak ditemukan.")

    # Simpan posisi awal agar seluruh kolom dan urutan tie tetap terjaga.
    rows = data.to_dict("records")

    def sales_value(row):
        value = pd.to_numeric(row["Global_Sales"], errors="coerce")
        return value

    def quick_sort(rows):
        if len(rows) <= 1:
            return rows

        # Pivot diambil dari elemen tengah agar lebih tahan terhadap
        # input yang sudah terurut dibanding selalu memakai elemen pertama.
        pivot = rows[len(rows) // 2]
        pivot_value = sales_value(pivot)

        lebih_besar = []
        sama = []
        lebih_kecil = []
        kosong = []

        for row in rows:
            value = sales_value(row)

            if pd.isna(value):
                kosong.append(row)
            elif pd.isna(pivot_value):
                # Pivot kosong: angka valid tetap diletakkan sebelum pivot.
                lebih_besar.append(row)
            elif value > pivot_value:
                lebih_besar.append(row)
            elif value < pivot_value:
                lebih_kecil.append(row)
            else:
                sama.append(row)

        # Jika pivot kosong, proses angka valid di bagian lebih_besar.
        if pd.isna(pivot_value):
            return quick_sort(lebih_besar) + kosong
        return quick_sort(lebih_besar) + sama + quick_sort(lebih_kecil) + kosong

    sorted_rows = quick_sort(rows)
    return pd.DataFrame(sorted_rows, columns=data.columns).reset_index(drop=True)


def benchmark_quick_sort_sales(data):
    """Mengembalikan (hasil sorting, waktu eksekusi dalam detik)."""
    start = time.perf_counter()
    result = quick_sort_sales(data)
    execution_time = time.perf_counter() - start
    return result, execution_time
