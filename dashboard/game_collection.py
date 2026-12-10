
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from src.sorting_sales import quick_sort_sales
from src.steamgriddb import get_game_covers
from dashboard.layout import show_page_header


PAGE_SIZE = 20

COMPONENT_PATH = (
    Path(__file__).resolve().parent.parent
    / "components"
    / "game-carousel"
)

game_carousel = components.declare_component(
    "game_carousel",
    path=str(COMPONENT_PATH),
)


@st.cache_data(show_spinner=False)
def _get_unique_games(df):
    ranked = quick_sort_sales(df)

    unique_games = ranked.drop_duplicates(
        subset=["Name"],
        keep="first",
    )

    return unique_games.reset_index(drop=True)


def _format_sales(value):
    try:
        return f"{float(value):,.2f}M"
    except (TypeError, ValueError):
        return "-"


@st.cache_data(ttl=86400, show_spinner="Menyiapkan cover game...")
def _prepare_game_data(games):
    names = games["Name"].astype(str).tolist()

    # Mengambil cover hanya ketika data belum tersedia di cache
    cover_map = get_game_covers(names)

    game_data = []

    for _, game in games.iterrows():
        name = str(game.get("Name", "Unknown"))

        game_data.append({
            "name": name,
            "cover": cover_map.get(name) or "",
            "rank": str(game.get("Rank", "-")),
            "platform": str(game.get("Platform", "-")),
            "year": str(game.get("Year", "-")),
            "genre": str(game.get("Genre", "-")),
            "publisher": str(game.get("Publisher", "-")),
            "na_sales": _format_sales(game.get("NA_Sales")),
            "eu_sales": _format_sales(game.get("EU_Sales")),
            "jp_sales": _format_sales(game.get("JP_Sales")),
            "other_sales": _format_sales(game.get("Other_Sales")),
            "global_sales": _format_sales(
                game.get("Global_Sales")
            ),
        })

    return game_data


def _show_game_details(game):

    @st.dialog("Game Details", width="small")
    def show_dialog():

        # GAME INFORMATION
        col_cover, col_info = st.columns(
            [0.7, 2.8],
            vertical_alignment="center",
            gap="small",
        )

        with col_cover:
            if game["cover"]:
                st.image(
                    game["cover"],
                    width=75,
                )
            else:
                st.markdown("🎮")

        with col_info:
            st.markdown(
                f"""
                **{game['name']}**

                <small>
                <span style="color:#a78bfa;">
                GLOBAL RANK #{game['rank']}
                </span>
                <br>
                {game['platform']} · {game['year']}
                <br>
                {game['genre']} · {game['publisher']}
                </small>
                """,
                unsafe_allow_html=True,
            )

        # SALES PERFORMANCE
        st.markdown("**SALES PERFORMANCE**")

        col1, col2 = st.columns(2, gap="small")

        with col1:
            st.markdown(
                f"""
                North America

                **{game['na_sales']}**

                Japan

                **{game['jp_sales']}**
                """
            )

        with col2:
            st.markdown(
                f"""
                Europe

                **{game['eu_sales']}**

                Other Regions

                **{game['other_sales']}**
                """
            )

        # GLOBAL SALES
        st.markdown(
            f"""
            ---
            <small style="color:#a78bfa;">
            GLOBAL SALES
            </small>

            **:violet[{game['global_sales']}]**
            """,
            unsafe_allow_html=True,
        )

    show_dialog()


def _render_carousel(games, carousel_id):
    if games.empty:
        st.info("Tidak ada data game untuk ditampilkan.")
        return

    # Menggunakan data yang sudah tersimpan di cache
    game_data = _prepare_game_data(games)

    if "carousel_version" not in st.session_state:
        st.session_state.carousel_version = 0

    if "selected_game" not in st.session_state:
        st.session_state.selected_game = None

    component_key = (
        f"{carousel_id}_{st.session_state.carousel_version}"
    )

    selected_index = game_carousel(
        games=game_data,
        key=component_key,
        default=None,
    )

    if selected_index is not None:
        if isinstance(selected_index, int):
            if 0 <= selected_index < len(game_data):
                st.session_state.selected_game = game_data[
                    selected_index
                ]

    selected_game = st.session_state.selected_game

    if selected_game is not None:
        _show_game_details(selected_game)


def show_top_100_collection(df):
    st.subheader("🏆 Top 10 Best-Selling Games")

    st.caption(
        "Sepuluh game dengan Global Sales tertinggi. "
        "Klik cover untuk melihat informasi lengkap."
    )

    unique_games = _get_unique_games(df).head(10)

    if unique_games.empty:
        st.info("Tidak ada data game untuk ditampilkan.")
        return

    _render_carousel(
        unique_games,
        carousel_id="top_games_carousel",
    )


def show_game_collection(df):
    show_page_header(
        "Game Collection",
        "Explore video games ranked by global sales.",
    )

    unique_games = _get_unique_games(df)

    st.subheader("🎮 Complete Game Collection")
    st.caption(f"Total game titles: {len(unique_games):,}")

    total_pages = (
        len(unique_games) + PAGE_SIZE - 1
    ) // PAGE_SIZE

    if total_pages == 0:
        st.info("Tidak ada data game.")
        return

    page = st.select_slider(
        "Pilih kelompok game",
        options=list(range(1, total_pages + 1)),
        format_func=lambda p: (
            f"Game {(p - 1) * PAGE_SIZE + 1}–"
            f"{min(p * PAGE_SIZE, len(unique_games))}"
        ),
        key="collection_page",
    )

    start = (page - 1) * PAGE_SIZE
    end = start + PAGE_SIZE

    _render_carousel(
        unique_games.iloc[start:end],
        carousel_id="complete_collection_carousel",
    )
