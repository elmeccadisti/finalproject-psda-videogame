
import streamlit as st

from dashboard.layout import show_page_header
from src.sorting_sales import benchmark_quick_sort_sales
from src.sorting_year import benchmark_merge_sort_year

# Import algoritma searching Orang 4
from src.searching_substring import linear_search_substring
from src.searching_rank import (
    binary_search_rank,
    compare_rank_search
)


def show_sorting_searching(df):

    # HEADER
    show_page_header(
        "🔍 SORTING & SEARCHING",
        "Explore, sort, and search the video game sales dataset."
    )

    st.markdown("---")

    # MENYIAPKAN SESSION STATE
    if "sort_status" not in st.session_state:
        st.session_state["sort_status"] = ""

    if "search_status" not in st.session_state:
        st.session_state["search_status"] = ""

    if "sort_result" not in st.session_state:
        st.session_state["sort_result"] = df.copy()

    if "sort_execution_time" not in st.session_state:
        st.session_state["sort_execution_time"] = None

    if "sort_algorithm" not in st.session_state:
        st.session_state["sort_algorithm"] = "Data asli"

    if "search_result" not in st.session_state:
        st.session_state["search_result"] = None

    if "rank_comparison" not in st.session_state:
        st.session_state["rank_comparison"] = None

    # PANEL SORTING DAN SEARCHING
    col_sort, col_search = st.columns(2, gap="large")

    # ==============================
    # PANEL SORTING
    # ==============================
    with col_sort:

        st.subheader("📊 Sorting")

        with st.form("sorting_form"):

            sort_option = st.selectbox(
                "Pilih metode pengurutan",
                [
                    "Data asli",
                    "Penjualan tertinggi",
                    "Nama game A-Z",
                    "Tahun rilis"
                ],
                key="sort_option"
            )

            sort_submit = st.form_submit_button(
                "▶ Jalankan Sorting",
                use_container_width=True
            )

        if sort_submit:

            try:
                if sort_option == "Data asli":

                    st.session_state["sort_result"] = df.copy()
                    st.session_state["sort_execution_time"] = None
                    st.session_state["sort_algorithm"] = "Data asli"
                    st.session_state["sort_status"] = (
                        "Menampilkan data dalam urutan asli dataset."
                    )

                elif sort_option == "Penjualan tertinggi":

                    result, execution_time = benchmark_quick_sort_sales(df)

                    st.session_state["sort_result"] = result
                    st.session_state["sort_execution_time"] = execution_time
                    st.session_state["sort_algorithm"] = "Quick Sort"
                    st.session_state["sort_status"] = (
                        "Berhasil mengurutkan data berdasarkan "
                        "Global Sales dari tertinggi ke terendah."
                    )

                elif sort_option == "Tahun rilis":

                    result, execution_time = benchmark_merge_sort_year(df)

                    st.session_state["sort_result"] = result
                    st.session_state["sort_execution_time"] = execution_time
                    st.session_state["sort_algorithm"] = "Merge Sort"
                    st.session_state["sort_status"] = (
                        "Berhasil mengurutkan data berdasarkan "
                        "tahun rilis secara ascending. Tahun kosong "
                        "ditempatkan di bagian akhir."
                    )

                elif sort_option == "Nama game A-Z":

                    st.session_state["sort_result"] = df.copy()
                    st.session_state["sort_execution_time"] = None
                    st.session_state["sort_algorithm"] = "Belum terhubung"
                    st.session_state["sort_status"] = (
                        "Fitur Merge Sort berdasarkan nama game "
                        "akan dihubungkan setelah kode Orang 3 tersedia."
                    )

                # Kembali ke halaman pertama setelah sorting
                st.session_state["dataset_page"] = 1

            except Exception as e:

                st.session_state["sort_status"] = (
                    f"Terjadi kesalahan saat sorting: {e}"
                )

        if st.session_state["sort_status"]:
            st.info(st.session_state["sort_status"])

        # INFORMASI HASIL SORTING
        if st.session_state["sort_execution_time"] is not None:

            metric_col1, metric_col2 = st.columns(2)

            with metric_col1:
                st.metric(
                    "Algoritma",
                    st.session_state["sort_algorithm"]
                )

            with metric_col2:
                st.metric(
                    "Waktu Eksekusi",
                    f"{st.session_state['sort_execution_time']:.6f} detik"
                )

    # ==============================
    # PANEL SEARCHING
    # ==============================
    with col_search:

        st.subheader("🔎 Searching")

        with st.form("searching_form"):

            search_option = st.selectbox(
                "Pilih metode pencarian",
                [
                    "Nama persis",
                    "Awalan nama (Prefix)",
                    "Kata di tengah judul",
                    "Rank"
                ],
                key="search_option"
            )

            if search_option == "Rank":

                search_value = st.number_input(
                    "Masukkan Rank",
                    min_value=1,
                    step=1,
                    value=1,
                    key="search_rank"
                )

            else:

                search_value = st.text_input(
                    "Masukkan kata kunci",
                    placeholder="Contoh: Mario",
                    key="search_keyword"
                )

            search_submit = st.form_submit_button(
                "🔍 Cari Data",
                use_container_width=True
            )

        if search_submit:

            try:
                # SEARCHING BERDASARKAN RANK
                if search_option == "Rank":

                    result = binary_search_rank(df, search_value)

                    comparison = compare_rank_search(
                        df,
                        search_value
                    )

                    st.session_state["search_result"] = result
                    st.session_state["rank_comparison"] = comparison

                    if result.empty:
                        st.session_state["search_status"] = (
                            f"Game dengan Rank {search_value} "
                            "tidak ditemukan."
                        )
                    else:
                        game_name = result.iloc[0]["Name"]

                        st.session_state["search_status"] = (
                            f"Game dengan Rank {search_value} "
                            f"berhasil ditemukan: {game_name}."
                        )

                # LINEAR SEARCH SUBSTRING
                elif search_option == "Kata di tengah judul":

                    if not search_value.strip():

                        st.session_state["search_status"] = (
                            "Masukkan kata kunci terlebih dahulu."
                        )

                        st.session_state["search_result"] = None
                        st.session_state["rank_comparison"] = None

                    else:

                        result = linear_search_substring(
                            df,
                            search_value
                        )

                        st.session_state["search_result"] = result
                        st.session_state["rank_comparison"] = None

                        if result.empty:
                            st.session_state["search_status"] = (
                                f"Tidak ditemukan game yang mengandung "
                                f"kata '{search_value}'."
                            )
                        else:
                            st.session_state["search_status"] = (
                                f"Ditemukan {len(result):,} game "
                                f"yang mengandung kata '{search_value}'."
                            )

                # SEARCHING ORANG 3
                elif search_option in [
                    "Nama persis",
                    "Awalan nama (Prefix)"
                ]:

                    st.session_state["search_result"] = None
                    st.session_state["rank_comparison"] = None

                    if not search_value.strip():
                        st.session_state["search_status"] = (
                            "Masukkan kata kunci terlebih dahulu."
                        )
                    else:
                        st.session_state["search_status"] = (
                            f"Fitur '{search_option}' akan "
                            "dihubungkan setelah kode Orang 3 tersedia."
                        )

            except Exception as e:

                st.session_state["search_status"] = (
                    f"Terjadi kesalahan saat searching: {e}"
                )

                st.session_state["search_result"] = None
                st.session_state["rank_comparison"] = None

        if st.session_state["search_status"]:
            st.info(st.session_state["search_status"])

        # PERBANDINGAN LINEAR DAN BINARY SEARCH RANK
        comparison = st.session_state["rank_comparison"]

        if comparison is not None:

            st.markdown("**📈 Perbandingan Algoritma Rank**")

            st.caption(
                f"Jumlah data yang diuji: "
                f"{comparison['n_data']:,} records"
            )

            metric_col1, metric_col2 = st.columns(2)

            with metric_col1:
                st.metric(
                    "Linear Search Steps",
                    comparison["linear_steps"]
                )

                st.caption(
                    f"Waktu: "
                    f"{comparison['linear_time_sec']:.8f} detik"
                )

            with metric_col2:
                st.metric(
                    "Binary Search Steps",
                    comparison["binary_steps"]
                )

                st.caption(
                    f"Waktu: "
                    f"{comparison['binary_time_sec']:.8f} detik"
                )

    st.markdown("---")

    # ==============================
    # HASIL SEARCHING
    # ==============================
    if st.session_state["search_result"] is not None:

        st.subheader("🎯 Hasil Pencarian")

        search_df = st.session_state["search_result"]

        st.write(
            f"Ditemukan **{len(search_df):,} game records**."
        )

        if not search_df.empty:

            st.dataframe(
                search_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.warning("Tidak ada data yang cocok dengan pencarian.")

        st.markdown("---")

    # ==============================
    # DATASET EXPLORER
    # ==============================
    st.subheader("📋 Dataset Explorer")

    # Menggunakan hasil sorting jika tersedia
    display_df = st.session_state["sort_result"]

    st.write(
        f"Total data: **{len(display_df):,} game records**"
    )

    col1, col2 = st.columns([1, 1])

    with col1:

        page_size = st.selectbox(
            "Jumlah data per halaman",
            [10, 25, 50, 100],
            index=1,
            key="dataset_page_size"
        )

    total_pages = max(
        1,
        (len(display_df) + page_size - 1) // page_size
    )

    # Memastikan nomor halaman tetap valid
    if "dataset_page" not in st.session_state:
        st.session_state["dataset_page"] = 1

    st.session_state["dataset_page"] = min(
        st.session_state["dataset_page"],
        total_pages
    )

    with col2:

        page = st.number_input(
            "Halaman",
            min_value=1,
            max_value=total_pages,
            step=1,
            key="dataset_page"
        )

    # Menghitung batas data yang ditampilkan
    start = (page - 1) * page_size
    end = min(start + page_size, len(display_df))

    page_data = display_df.iloc[start:end]

    st.caption(
        f"Menampilkan data {start + 1:,}–"
        f"{end:,} dari {len(display_df):,} data"
    )

    st.dataframe(
        page_data,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        f"Halaman {page} dari {total_pages}"
    )
