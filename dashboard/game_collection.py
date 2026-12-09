
import streamlit as st

from src.sorting_sales import quick_sort_sales
from src.steamgriddb import get_game_covers
from dashboard.layout import show_page_header


# =====================================
# CONFIGURATION
# =====================================
PAGE_SIZE = 20


# =====================================
# SORT AND REMOVE DUPLICATES
# =====================================
@st.cache_data(show_spinner=False)
def _get_unique_games(df):
    """
    Menggunakan Quick Sort buatan Orang 2 untuk
    mengurutkan Global_Sales secara descending.

    Setelah sorting, ambil satu record untuk
    setiap judul game.
    """

    ranked = quick_sort_sales(df)

    unique_games = ranked.drop_duplicates(
        subset=["Name"],
        keep="first"
    )

    return unique_games.reset_index(drop=True)


# =====================================
# GAME GRID
# =====================================
def _render_game_grid(games):

    if games.empty:
        st.info("Tidak ada game yang ditemukan.")
        return

    game_names = games["Name"].astype(str).tolist()

    with st.spinner("Memuat cover game..."):
        cover_map = get_game_covers(game_names)

    columns = st.columns(4, gap="medium")

    for index, (_, game) in enumerate(games.iterrows()):

        game_name = str(game["Name"])
        cover_url = cover_map.get(game_name)

        column = columns[index % 4]

        with column:

            if cover_url:

                st.image(
                    cover_url,
                    use_container_width=True
                )

            else:

                st.markdown(
                    """
                    <div style="
                        height: 220px;
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        background: #1E293B;
                        border: 1px solid #334155;
                        border-radius: 10px;
                        color: #94A3B8;
                        text-align: center;
                        padding: 12px;
                    ">
                        Cover unavailable
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.markdown(f"**{game_name}**")

            platform = game.get("Platform", "-")
            sales = game.get("Global_Sales", 0)

            st.caption(
                f"{platform} · {sales} million sales"
            )


# =====================================
# PAGINATION
# =====================================
def _render_paginated_games(games, key_prefix):

    total_games = len(games)

    if total_games == 0:
        st.info("Tidak ada game yang ditemukan.")
        return

    total_pages = (
        total_games + PAGE_SIZE - 1
    ) // PAGE_SIZE

    # Identitas key mengikuti isi hasil filter
    first_game = str(games.iloc[0]["Name"])

    page = st.selectbox(
        "Pilih halaman",
        options=list(range(1, total_pages + 1)),
        format_func=lambda value: (
            f"Halaman {value} dari {total_pages}"
        ),
        key=f"{key_prefix}_page_{first_game}"
    )

    start = (page - 1) * PAGE_SIZE
    end = start + PAGE_SIZE

    st.caption(
        f"Menampilkan {start + 1}–"
        f"{min(end, total_games)} dari {total_games:,} game"
    )

    current_games = games.iloc[start:end]

    _render_game_grid(current_games)


# =====================================
# TOP 100 COLLECTION
# =====================================
def show_top_100_collection(df):

    st.write("")

    st.markdown(
        '<div class="pv-section-kicker">BEST SELLERS ARCHIVE</div>',
        unsafe_allow_html=True
    )

    st.subheader("Top 100 best-selling games")

    st.caption(
        "100 judul game dengan penjualan global tertinggi."
    )

    unique_games = _get_unique_games(df).head(100)

    _render_paginated_games(
        unique_games,
        key_prefix="top100"
    )


# =====================================
# COMPLETE GAME COLLECTION
# =====================================
def show_game_collection(df):

    show_page_header(
        "Game Collection",
        "Explore the complete PIXELVAULT video game archive."
    )

    unique_games = _get_unique_games(df)

    st.markdown(
        f"**{len(unique_games):,} unique game titles**"
    )

    st.write("")

    search_query = st.text_input(
        "Search game title",
        placeholder="Example: Super Mario, Pokemon, Wii Sports...",
        key="game_collection_search"
    )

    if search_query.strip():

        filtered_games = unique_games[
            unique_games["Name"]
            .astype(str)
            .str.contains(
                search_query.strip(),
                case=False,
                na=False
            )
        ].reset_index(drop=True)

    else:

        filtered_games = unique_games

    st.caption(
        f"{len(filtered_games):,} game ditemukan."
    )

    _render_paginated_games(
        filtered_games,
        key_prefix="catalogue"
    )
