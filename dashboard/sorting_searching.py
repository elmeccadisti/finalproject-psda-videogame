
import streamlit as st

from dashboard.layout import show_page_header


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

            if sort_option == "Data asli":

                st.session_state["sort_status"] = (
                    "Menampilkan data dalam urutan asli dataset."
                )

            else:

                st.session_state["sort_status"] = (
                    f"Metode '{sort_option}' dipilih. "
                    "Algoritma akan dihubungkan setelah fungsi "
                    "anggota tim tersedia."
                )

        if st.session_state["sort_status"]:
            st.info(st.session_state["sort_status"])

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

            if search_option == "Rank":

                st.session_state["search_status"] = (
                    f"Rank {search_value} dipilih. "
                    "Binary Search akan dihubungkan setelah "
                    "fungsi anggota tim tersedia."
                )

            elif not search_value.strip():

                st.session_state["search_status"] = (
                    "Masukkan kata kunci terlebih dahulu."
                )

            else:

                st.session_state["search_status"] = (
                    f"Kata kunci '{search_value}' dengan metode "
                    f"'{search_option}' dipilih. Algoritma pencarian "
                    "akan dihubungkan setelah fungsi anggota tim tersedia."
                )

        if st.session_state["search_status"]:
            st.info(st.session_state["search_status"])

    st.markdown("---")

    # ==============================
    # DATASET EXPLORER
    # ==============================
    st.subheader("📋 Dataset Explorer")

    st.write(
        f"Total data: **{len(df):,} game records**"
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
        (len(df) + page_size - 1) // page_size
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
    end = min(start + page_size, len(df))

    page_data = df.iloc[start:end]

    st.caption(
        f"Menampilkan data {start + 1:,}–"
        f"{end:,} dari {len(df):,} data"
    )

    st.dataframe(
        page_data,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        f"Halaman {page} dari {total_pages}"
    )
