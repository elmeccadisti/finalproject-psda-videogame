
import time

import streamlit as st

from dashboard.layout import show_page_header

# Algoritma Sorting Orang 2
from src.sorting_sales import benchmark_quick_sort_sales
from src.sorting_year import benchmark_merge_sort_year

# Algoritma Sorting dan Searching Orang 3
from src.sorting_name import merge_sort_name
from src.searching_name import (
    binary_search_exact,
    binary_search_prefix,
)

# Algoritma Searching Orang 4
from src.searching_substring import linear_search_substring
from src.searching_rank import (
    binary_search_rank,
    compare_rank_search,
)

from src.hashing_filter import (
    build_filter_hash_index,
    filter_with_hash_index,
)

@st.cache_data(show_spinner="Menyiapkan data berdasarkan nama...")
def get_data_sorted_by_name(df):
    """
    Mengurutkan dataset berdasarkan Name menggunakan Merge Sort.
    Hasil disimpan dalam cache agar tidak perlu mengurutkan
    ulang setiap kali pengguna melakukan pencarian nama.
    """
    return merge_sort_name(df)

@st.cache_data(show_spinner=False)
def get_filter_hash_index(data):
    """Membangun dan men-cache hash index untuk filter Genre, Platform, Year."""
    return build_filter_hash_index(data)

def show_sorting_searching(df):

    # ==========================================
    # HEADER
    # ==========================================

    show_page_header(
        "🔍 SORTING & SEARCHING",
        "Explore, sort, and search the video game sales dataset."
    )

    st.markdown("---")

    # ==========================================
    # MENYIAPKAN SESSION STATE
    # ==========================================

    default_states = {
        "sort_status": "",
        "search_status": "",
        "sort_result": df.copy(),
        "sort_execution_time": None,
        "sort_algorithm": "Data asli",
        "search_result": None,
        "rank_comparison": None,
        "dataset_page": 1,
    }

    for key, value in default_states.items():
        if key not in st.session_state:
            st.session_state[key] = value

    # ==========================================
    # PANEL SORTING DAN SEARCHING
    # ==========================================

    col_sort, col_search = st.columns(2, gap="large")

    # ==========================================
    # PANEL SORTING
    # ==========================================

    with col_sort:

        st.subheader("📊 Sorting")

        with st.form("sorting_form"):

            sort_option = st.selectbox(
                "Pilih metode pengurutan",
                [
                    "Data asli",
                    "Penjualan tertinggi",
                    "Nama game A-Z",
                    "Tahun rilis",
                ],
                key="sort_option",
            )

            sort_submit = st.form_submit_button(
                "▶ Jalankan Sorting",
                use_container_width=True,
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

                elif sort_option == "Nama game A-Z":

                    start_time = time.perf_counter()

                    result = merge_sort_name(df)

                    execution_time = time.perf_counter() - start_time

                    st.session_state["sort_result"] = result
                    st.session_state["sort_execution_time"] = execution_time
                    st.session_state["sort_algorithm"] = "Merge Sort"

                    st.session_state["sort_status"] = (
                        "Berhasil mengurutkan nama game A-Z "
                        "menggunakan Merge Sort."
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

                # Reset halaman dataset setelah sorting
                st.session_state["dataset_page"] = 1

            except Exception as e:

                st.session_state["sort_status"] = (
                    f"Terjadi kesalahan saat sorting: {e}"
                )

                st.session_state["sort_execution_time"] = None

        if st.session_state["sort_status"]:
            st.info(st.session_state["sort_status"])

        # INFORMASI HASIL SORTING
        if st.session_state["sort_execution_time"] is not None:

            metric_col1, metric_col2 = st.columns(2)

            with metric_col1:

                st.metric(
                    "Algoritma",
                    st.session_state["sort_algorithm"],
                )

            with metric_col2:

                st.metric(
                    "Waktu Eksekusi",
                    f"{st.session_state['sort_execution_time']:.6f} detik",
                )

    # ==========================================
    # PANEL SEARCHING
    # ==========================================

    with col_search:

        st.subheader("🔎 Searching")

        with st.form("searching_form"):

            search_option = st.selectbox(
                "Pilih metode pencarian",
                [
                    "Nama persis",
                    "Awalan nama (Prefix)",
                    "Kata di tengah judul",
                    "Rank",
                ],
                key="search_option",
            )

            if search_option == "Rank":

                search_value = st.number_input(
                    "Masukkan Rank",
                    min_value=1,
                    step=1,
                    value=1,
                    key="search_rank",
                )

            else:

                search_value = st.text_input(
                    "Masukkan kata kunci",
                    placeholder="Contoh: Mario",
                    key="search_keyword",
                )

            search_submit = st.form_submit_button(
                "🔍 Cari Data",
                use_container_width=True,
            )

        if search_submit:

            try:

                # ==================================
                # BINARY SEARCH RANK - ORANG 4
                # ==================================

                if search_option == "Rank":

                    result = binary_search_rank(df, search_value)

                    comparison = compare_rank_search(
                        df,
                        search_value,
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

                # ==================================
                # LINEAR SEARCH SUBSTRING - ORANG 4
                # ==================================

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
                            search_value,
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

                # ==================================
                # BINARY SEARCH EXACT - ORANG 3
                # ==================================

                elif search_option == "Nama persis":

                    st.session_state["rank_comparison"] = None

                    if not search_value.strip():

                        st.session_state["search_result"] = None

                        st.session_state["search_status"] = (
                            "Masukkan nama game terlebih dahulu."
                        )

                    else:

                        # Data harus diurutkan sebelum Binary Search.
                        sorted_df = get_data_sorted_by_name(df)

                        result = binary_search_exact(
                            sorted_df,
                            search_value,
                        )

                        st.session_state["search_result"] = result

                        if result.empty:

                            st.session_state["search_status"] = (
                                f"Game dengan nama '{search_value}' "
                                "tidak ditemukan."
                            )

                        else:

                            st.session_state["search_status"] = (
                                f"Exact Search berhasil! Ditemukan "
                                f"{len(result):,} data dengan nama "
                                f"'{search_value}'. Hasil mencakup "
                                "seluruh platform yang cocok."
                            )

                # ==================================
                # BINARY SEARCH PREFIX - ORANG 3
                # ==================================

                elif search_option == "Awalan nama (Prefix)":

                    st.session_state["rank_comparison"] = None

                    if not search_value.strip():

                        st.session_state["search_result"] = None

                        st.session_state["search_status"] = (
                            "Masukkan awalan nama game terlebih dahulu."
                        )

                    else:

                        # Data harus diurutkan sebelum Binary Search.
                        sorted_df = get_data_sorted_by_name(df)

                        result = binary_search_prefix(
                            sorted_df,
                            search_value,
                        )

                        st.session_state["search_result"] = result

                        if result.empty:

                            st.session_state["search_status"] = (
                                f"Tidak ditemukan game dengan awalan "
                                f"'{search_value}'."
                            )

                        else:

                            st.session_state["search_status"] = (
                                f"Prefix Search berhasil! Ditemukan "
                                f"{len(result):,} game dengan awalan "
                                f"'{search_value}'."
                            )

            except Exception as e:

                st.session_state["search_status"] = (
                    f"Terjadi kesalahan saat searching: {e}"
                )

                st.session_state["search_result"] = None
                st.session_state["rank_comparison"] = None

        if st.session_state["search_status"]:
            st.info(st.session_state["search_status"])

        # ==================================
        # PERBANDINGAN LINEAR DAN BINARY SEARCH
        # RANK - ORANG 4
        # ==================================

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
                    comparison["linear_steps"],
                )

                st.caption(
                    f"Waktu: "
                    f"{comparison['linear_time_sec']:.8f} detik"
                )

            with metric_col2:

                st.metric(
                    "Binary Search Steps",
                    comparison["binary_steps"],
                )

                st.caption(
                    f"Waktu: "
                    f"{comparison['binary_time_sec']:.8f} detik"
                )

    st.markdown("---")

    # ==========================================
    # HASIL SEARCHING
    # ==========================================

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
                hide_index=True,
            )

        else:

            st.warning(
                "Tidak ada data yang cocok dengan pencarian."
            )

        st.markdown("---")

    # ==========================================
    # DATASET EXPLORER
    # ==========================================

    st.subheader("📋 Dataset Explorer")

    display_df = st.session_state["sort_result"]
    hash_index = get_filter_hash_index(display_df)
    filter_options = hash_index["options"]

    # ==========================================
    # FILTER DROPDOWN BEBAS (HASHING)
    # ==========================================
    f_col1, f_col2, f_col3 = st.columns(3)

    with f_col1:
        selected_genres = st.multiselect(
            "Filter Genre",
            options=filter_options["genres"],
            default=[],
            placeholder="All Genres",
            key="hash_filter_genre",
        )

    with f_col2:
        selected_platforms = st.multiselect(
            "Filter Platform",
            options=filter_options["platforms"],
            default=[],
            placeholder="All Platforms",
            key="hash_filter_platform",
        )

    with f_col3:
        selected_years = st.multiselect(
            "Filter Year",
            options=filter_options["years"],
            default=[],
            placeholder="All Years",
            key="hash_filter_year",
        )

    t_start = time.perf_counter()
    filtered_df = filter_with_hash_index(
        display_df,
        hash_index,
        genre=selected_genres,
        platform=selected_platforms,
        year=selected_years,
    )
    filter_time_ms = (time.perf_counter() - t_start) * 1000

    st.write(
        f"Total data: **{len(filtered_df):,} game records** "
        f"(dari {len(display_df):,} total)"
    )
    st.caption(f"⚡ Hash filter selesai dalam {filter_time_ms:.3f} ms")

    if filtered_df.empty:
        st.info("Tidak ada game yang cocok dengan kombinasi filter yang dipilih.")
    else:
        col1, col2 = st.columns([1, 1])

        with col1:
            page_size = st.selectbox(
                "Jumlah data per halaman",
                [10, 25, 50, 100],
                index=1,
                key="dataset_page_size",
            )

        total_pages = max(
            1,
            (len(filtered_df) + page_size - 1) // page_size,
        )

        # Memastikan nomor halaman tetap valid.
        current_page = st.session_state["dataset_page"]

        if current_page > total_pages:
            st.session_state["dataset_page"] = total_pages

        if current_page < 1:
            st.session_state["dataset_page"] = 1

        with col2:
            page = st.number_input(
                "Halaman",
                min_value=1,
                max_value=total_pages,
                step=1,
                key="dataset_page",
            )

        # Menghitung batas data yang ditampilkan.
        start = (page - 1) * page_size
        end = min(start + page_size, len(filtered_df))

        page_data = filtered_df.iloc[start:end]

        st.caption(
            f"Menampilkan data {start + 1:,}–"
            f"{end:,} dari {len(filtered_df):,} data"
        )

        st.dataframe(
            page_data,
            use_container_width=True,
            hide_index=True,
        )

        st.caption(
            f"Halaman {page} dari {total_pages}"
        )
