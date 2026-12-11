
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from src.game_graph import build_game_graph
from src.sorting_sales import quick_sort_sales
from src.steamgriddb import get_game_covers
from dashboard.layout import show_page_header


page_size = 20
recommendation_limit = 6

component_path = (
    Path(__file__).resolve().parent.parent
    / "components"
    / "game-carousel"
)

game_carousel = components.declare_component(
    "game_carousel",
    path=str(component_path),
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


@st.cache_resource(show_spinner="Membangun graph rekomendasi...")
def _get_game_graph(_games):
    # Parameter diawali "_" agar tidak di-hash; dataset bersifat statis.
    return build_game_graph(_games)


def _build_game_dict(game, cover_map):
    name = str(game.get("Name", "Unknown"))

    return {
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
        "global_sales": _format_sales(game.get("Global_Sales")),
    }


@st.cache_data(ttl=86400, show_spinner="Menyiapkan cover game...")
def _prepare_game_data(games):
    names = games["Name"].astype(str).tolist()

    # Mengambil cover hanya ketika data belum tersedia di cache
    cover_map = get_game_covers(names)

    return [
        _build_game_dict(game, cover_map)
        for _, game in games.iterrows()
    ]


def _get_recommendations(game, all_games):
    """Rekomendasi game segenre lewat breadth-first search pada graph."""
    graph = _get_game_graph(all_games)
    names = graph.recommend(
        game["name"],
        limit=recommendation_limit,
    )

    if not names:
        return []

    rows = {
        row["Name"]: row
        for row in all_games[
            all_games["Name"].isin(names)
        ].to_dict("records")
    }
    cover_map = get_game_covers(names)

    return [
        _build_game_dict(rows[name], cover_map)
        for name in names
        if name in rows
    ]


def _go_to_game(game):
    # Dipanggil sebagai callback tombol rekomendasi.
    st.session_state.selected_game = game


def _short_name(name, max_len=22):
    return name if len(name) <= max_len else name[: max_len - 1] + "…"


def _render_game_info(game):
    # Game information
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
            Global Rank #{game['rank']}
            </span>
            <br>
            {game['platform']} · {game['year']}
            <br>
            {game['genre']} · {game['publisher']}
            </small>
            """,
            unsafe_allow_html=True,
        )

    # Sales performance
    st.markdown("**Sales Performance**")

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

    # Global sales
    st.markdown(
        f"""
        ---
        <small style="color:#a78bfa;">
        Global Sales
        </small>

        **:violet[{game['global_sales']}]**
        """,
        unsafe_allow_html=True,
    )


def _render_recommendations(game, all_games):
    st.markdown("---")
    st.markdown(f"**🔗 Similar {game['genre']} Games**")

    recs = _get_recommendations(game, all_games)

    if not recs:
        st.caption("Belum ada rekomendasi untuk game ini.")
        return

    st.caption("Klik salah satu game untuk menelusuri graph lebih jauh.")

    per_row = 3

    for start in range(0, len(recs), per_row):
        cols = st.columns(per_row, gap="small")

        for col, rec in zip(cols, recs[start:start + per_row]):
            with col:
                if rec["cover"]:
                    st.image(rec["cover"], width=90)
                else:
                    st.markdown("🎮")

                st.button(
                    _short_name(rec["name"]),
                    key=f"rec_{game['name']}_{rec['name']}",
                    help=rec["name"],
                    on_click=_go_to_game,
                    args=(rec,),
                )

                st.caption(f"{rec['platform']} · {rec['year']}")


def _show_game_details(game, all_games):

    @st.dialog("Game Details", width="small")
    def show_dialog():
        # Dialog dirender ulang (fragment) saat tombol rekomendasi diklik,
        # jadi game aktif dibaca dari session_state, bukan dari argumen.
        current = st.session_state.get("selected_game") or game

        _render_game_info(current)
        _render_recommendations(current, all_games)

    show_dialog()


def _render_carousel(games, carousel_id, all_games):
    if games.empty:
        st.info("Tidak ada data game untuk ditampilkan.")
        return

    # Menggunakan data yang sudah tersimpan di cache
    game_data = _prepare_game_data(games)

    # Siapkan graph di awal agar dialog tidak lambat saat pertama dibuka
    _get_game_graph(all_games)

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
        _show_game_details(selected_game, all_games)


def show_top_100_collection(df):
    st.subheader("🏆 Top 10 Best-Selling Games")

    st.caption(
        "Sepuluh game dengan Global Sales tertinggi. "
        "Klik cover untuk melihat informasi lengkap."
    )

    all_games = _get_unique_games(df)
    unique_games = all_games.head(10)

    if unique_games.empty:
        st.info("Tidak ada data game untuk ditampilkan.")
        return

    _render_carousel(
        unique_games,
        carousel_id="top_games_carousel",
        all_games=all_games,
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
        len(unique_games) + page_size - 1
    ) // page_size

    if total_pages == 0:
        st.info("Tidak ada data game.")
        return

    page = st.select_slider(
        "Pilih kelompok game",
        options=list(range(1, total_pages + 1)),
        format_func=lambda p: (
            f"Game {(p - 1) * page_size + 1}–"
            f"{min(p * page_size, len(unique_games))}"
        ),
        key="collection_page",
    )

    start = (page - 1) * page_size
    end = start + page_size

    _render_carousel(
        unique_games.iloc[start:end],
        carousel_id="complete_collection_carousel",
        all_games=unique_games,
    )
