
import streamlit as st

from src.sorting_sales import quick_sort_sales
from src.steamgriddb import get_game_covers
from dashboard.layout import show_page_header


# =====================================
# CONFIGURATION
# =====================================
PAGE_SIZE = 20
CAROUSEL_CARD_WIDTH = 220


# =====================================
# SORT AND REMOVE DUPLICATES
# =====================================
@st.cache_data(show_spinner=False)
def _get_unique_games(df):
    """
    Menggunakan Quick Sort buatan Orang 2
    untuk mengurutkan Global_Sales descending.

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
# FORMAT HELPER
# =====================================
def _format_value(value):

    if pd_is_missing(value):
        return "-"

    return str(value)


def pd_is_missing(value):
    import pandas as pd
    return pd.isna(value)


def _format_sales(value):

    if pd_is_missing(value):
        return "-"

    try:
        return f"{float(value):,.2f} million"
    except (ValueError, TypeError):
        return "-"


# =====================================
# GAME DETAIL
# =====================================
def _show_game_details(game):

    st.markdown(f"### 🎮 {game.get('Name', 'Unknown Game')}")

    st.divider()

    st.markdown("**GAME INFORMATION**")

    info_left, info_right = st.columns(2)

    with info_left:

        st.write("**Rank**")
        st.write(_format_value(game.get("Rank")))

        st.write("**Platform**")
        st.write(_format_value(game.get("Platform")))

        st.write("**Release Year**")
        st.write(_format_value(game.get("Year")))

    with info_right:

        st.write("**Genre**")
        st.write(_format_value(game.get("Genre")))

        st.write("**Publisher**")
        st.write(_format_value(game.get("Publisher")))

    st.divider()

    st.markdown("**SALES PERFORMANCE**")

    sales_data = [
        ("North America", game.get("NA_Sales")),
        ("Europe", game.get("EU_Sales")),
        ("Japan", game.get("JP_Sales")),
        ("Other Regions", game.get("Other_Sales")),
        ("Global Sales", game.get("Global_Sales")),
    ]

    for region, sales in sales_data:

        st.write(
            f"**{region}:** {_format_sales(sales)}"
        )


# =====================================
# HORIZONTAL GAME CAROUSEL
# =====================================
def _render_top_carousel(games):

    if games.empty:
        st.info("Tidak ada game yang ditemukan.")
        return

    game_names = games["Name"].astype(str).tolist()

    with st.spinner("Memuat game covers..."):
        cover_map = get_game_covers(game_names)

    # Horizontal container:
    # Kartu tidak membungkus ke baris berikutnya.
    with st.container(
        horizontal=True,
        height=455,
        gap="medium",
        horizontal_alignment="left",
        vertical_alignment="top",
        wrap=False
    ):

        for _, game in games.iterrows():

            game_name = str(game["Name"])
            cover_url = cover_map.get(game_name)

            with st.container(
                width=CAROUSEL_CARD_WIDTH,
                border=True,
                gap="small"
            ):

                if cover_url:

                    st.image(
                        cover_url,
                        width=180
                    )

                else:

                    st.markdown(
                        """
                        <div style="
                            width: 180px;
                            height: 250px;
                            display: flex;
                            align-items: center;
                            justify-content: center;
                            background: #1E293B;
                            border: 1px solid #334155;
                            border-radius: 8px;
                            color: #94A3B8;
                            text-align: center;
                            padding: 10px;
                        ">
                            Cover unavailable
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                st.markdown(
                    f"**{game_name}**"
                )

                st.caption(
                    f"{game.get('Platform', '-')} · "
                    f"{_format_sales(game.get('Global_Sales'))}"
                )

                # Tombol detail membuka informasi game
                with st.popover(
                    "Lihat detail",
                    use_container_width=True
                ):

                    _show_game_details(game.to_dict())


# =====================================
# TOP 100 BEST-SELLING GAMES
# =====================================
def show_top_100_collection(df):

    st.write("")

    st.markdown(
        '<div class="pv-section-kicker">BEST SELLERS ARCHIVE</div>',
        unsafe_allow_html=True
    )

    st.subheader("Top 100 best-selling games")

    st.caption(
        "Explore the top 100 games based on global sales. "
        "Scroll horizontally to discover more games."
    )

    # Quick Sort buatan Orang 2
    unique_games = _get_unique_games(df).head(100)

    total_games = len(unique_games)

    if total_games == 0:
        st.info("Tidak ada game yang ditemukan.")
        return

    # 20 game per halaman
    total_pages = (
        total_games + PAGE_SIZE - 1
    ) // PAGE_SIZE

    page = st.selectbox(
        "Top 100 page",
        options=list(range(1, total_pages + 1)),
        format_func=lambda value: (
            f"Page {value} of {total_pages}"
        ),
        key="top100_carousel_page"
    )

    start = (page - 1) * PAGE_SIZE
    end = start + PAGE_SIZE

    current_games = unique_games.iloc[start:end]

    st.caption(
        f"Showing games {start + 1}–"
        f"{min(end, total_games)} of {total_games}"
    )

    # Horizontal carousel
    _render_top_carousel(current_games)


# =====================================
# GAME GRID FOR COMPLETE COLLECTION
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

        with columns[index % 4]:

            if cover_url:

                st.image(
                    cover_url,
                    use_container_width=True
                )

            else:

                st.info("Cover unavailable")

            st.markdown(f"**{game_name}**")

            st.caption(
                f"{game.get('Platform', '-')} · "
                f"{_format_sales(game.get('Global_Sales'))}"
            )

            with st.popover(
                "Lihat detail",
                use_container_width=True
            ):

                _show_game_details(game.to_dict())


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

    page = st.selectbox(
        "Pilih halaman",
        options=list(range(1, total_pages + 1)),
        format_func=lambda value: (
            f"Halaman {value} dari {total_pages}"
        ),
        key=f"{key_prefix}_page"
    )

    start = (page - 1) * PAGE_SIZE
    end = start + PAGE_SIZE

    st.caption(
        f"Menampilkan {start + 1}–"
        f"{min(end, total_games)} dari {total_games:,} game"
    )

    _render_game_grid(
        games.iloc[start:end]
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
