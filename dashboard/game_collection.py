
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from src.game_graph import build_game_graph
from src.sorting_sales import quick_sort_sales
from src.steamgriddb import get_game_covers
from dashboard.layout import show_page_header


# =========================================================
# CONFIGURATION
# =========================================================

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


# =========================================================
# GAME DATA
# =========================================================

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
    # Dataset bersifat statis sehingga graph cukup dibangun sekali.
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

    cover_map = get_game_covers(names)

    return [
        _build_game_dict(game, cover_map)
        for _, game in games.iterrows()
    ]


# =========================================================
# GAME RECOMMENDATION
# =========================================================

def _get_recommendations(game, all_games):
    """Rekomendasi game segenre melalui breadth-first search."""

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
    st.session_state.selected_game = game


def _short_name(name, max_len=22):
    return (
        name
        if len(name) <= max_len
        else name[: max_len - 1] + "…"
    )


# =========================================================
# GAME DETAILS
# =========================================================

def _render_game_info(game):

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

    st.markdown(
        f"**🔗 Similar {game['genre']} Games**"
    )

    recs = _get_recommendations(
        game,
        all_games,
    )

    if not recs:
        st.caption(
            "Belum ada rekomendasi untuk game ini."
        )
        return

    st.caption(
        "Klik salah satu game untuk menelusuri graph lebih jauh."
    )

    per_row = 3

    for start in range(0, len(recs), per_row):

        cols = st.columns(
            per_row,
            gap="small",
        )

        for col, rec in zip(
            cols,
            recs[start:start + per_row],
        ):

            with col:

                if rec["cover"]:
                    st.image(
                        rec["cover"],
                        width=90,
                    )
                else:
                    st.markdown("🎮")

                st.button(
                    _short_name(rec["name"]),
                    key=f"rec_{game['name']}_{rec['name']}",
                    help=rec["name"],
                    on_click=_go_to_game,
                    args=(rec,),
                )

                st.caption(
                    f"{rec['platform']} · {rec['year']}"
                )


def _show_game_details(game, all_games):

    @st.dialog("Game Details", width="small")
    def show_dialog():

        current = (
            st.session_state.get("selected_game")
            or game
        )

        _render_game_info(current)

        _render_recommendations(
            current,
            all_games,
        )

    show_dialog()


# =========================================================
# SHARED COMPONENT STATE
# =========================================================

def _initialize_game_state():

    if "selected_game" not in st.session_state:
        st.session_state.selected_game = None


def _handle_component_selection(
    selected_index,
    component_games,
    all_games,
):

    if (
        isinstance(selected_index, int)
        and not isinstance(selected_index, bool)
        and 0 <= selected_index < len(component_games)
    ):

        st.session_state.selected_game = (
            component_games[selected_index]
        )

    selected_game = st.session_state.get(
        "selected_game"
    )

    if selected_game is not None:
        _show_game_details(
            selected_game,
            all_games,
        )


# =========================================================
# OVERVIEW: TOP 10 CAROUSEL
# =========================================================

def show_top_100_collection(df):

    st.subheader(
        "🏆 Top 10 Best-Selling Games"
    )

    st.caption(
        "Sepuluh game dengan Global Sales tertinggi. "
        "Hover untuk memperbesar cover dan klik untuk melihat detail."
    )

    all_games = _get_unique_games(df)

    top_10 = all_games.head(10)

    if top_10.empty:
        st.info(
            "Tidak ada data game untuk ditampilkan."
        )
        return

    _initialize_game_state()

    game_data = _prepare_game_data(top_10)

    # Siapkan graph agar rekomendasi siap saat dialog dibuka.
    _get_game_graph(all_games)

    selected_index = game_carousel(
        mode="carousel",
        games=game_data,
        featured_games=[],
        key="top_games_carousel",
        default=None,
    )

    _handle_component_selection(
        selected_index,
        game_data,
        all_games,
    )


# =========================================================
# PAGINATION
# =========================================================

def _get_pagination_items(current_page, total_pages):

    if total_pages <= 7:
        return list(range(1, total_pages + 1))

    if current_page <= 4:
        return [
            1, 2, 3, 4, 5, None, total_pages
        ]

    if current_page >= total_pages - 3:
        return [
            1, None,
            total_pages - 4,
            total_pages - 3,
            total_pages - 2,
            total_pages - 1,
            total_pages,
        ]

    return [
        1,
        None,
        current_page - 1,
        current_page,
        current_page + 1,
        None,
        total_pages,
    ]


def _render_pagination(current_page, total_pages):

    if total_pages <= 1:
        return current_page

    st.markdown(
        """
        <div style="
            color: #48E6E6;
            font-family: 'VT323', monospace;
            font-size: 20px;
            margin: 12px 0 8px;
        ">
            SELECT PAGE
        </div>
        """,
        unsafe_allow_html=True,
    )

    pagination_items = _get_pagination_items(
        current_page,
        total_pages,
    )

    columns = st.columns(
        len(pagination_items),
        gap="small",
    )

    next_page = current_page

    for col, page_number in zip(
        columns,
        pagination_items,
    ):

        with col:

            if page_number is None:

                st.markdown(
                    "<div style='text-align:center; "
                    "padding-top:7px; color:#AAA9C5;'>"
                    "…</div>",
                    unsafe_allow_html=True,
                )

                continue

            if st.button(
                str(page_number),
                key=f"collection_page_{page_number}",
                type=(
                    "primary"
                    if page_number == current_page
                    else "secondary"
                ),
                use_container_width=True,
            ):

                next_page = page_number

    return next_page


# =========================================================
# GAME COLLECTION: TOP 3 + POSTER GRID
# =========================================================

def show_game_collection(df):

    show_page_header(
        "Game Collection",
        "Explore video games ranked by global sales.",
    )

    all_games = _get_unique_games(df)

    total_games = len(all_games)

    st.subheader(
        "🎮 Complete Game Collection"
    )

    st.caption(
        f"Total game titles: {total_games:,}"
    )

    if total_games == 0:
        st.info(
            "Tidak ada data game untuk ditampilkan."
        )
        return

    # -----------------------------------------------------
    # TOP 3 FEATURED
    # -----------------------------------------------------

    top_3 = all_games.head(3)

    # Koleksi utama dimulai dari game peringkat keempat.
    remaining_games = all_games.iloc[3:].reset_index(
        drop=True
    )

    # -----------------------------------------------------
    # PAGINATION STATE
    # -----------------------------------------------------

    total_remaining = len(remaining_games)

    total_pages = (
        total_remaining + page_size - 1
    ) // page_size

    if "collection_page" not in st.session_state:
        st.session_state.collection_page = 1

    current_page = st.session_state.collection_page

    # Pastikan halaman tetap valid jika jumlah data berubah.
    current_page = max(
        1,
        min(current_page, max(total_pages, 1)),
    )

    st.session_state.collection_page = current_page

    # -----------------------------------------------------
    # CURRENT PAGE DATA
    # -----------------------------------------------------

    start = (current_page - 1) * page_size
    end = start + page_size

    page_games = remaining_games.iloc[start:end]

    # -----------------------------------------------------
    # PREPARE COMPONENT DATA
    # -----------------------------------------------------

    featured_data = _prepare_game_data(top_3)

    page_data = _prepare_game_data(page_games)

    # Urutan index komponen:
    # 0, 1, 2 = Top 3
    # 3 onwards = game di halaman aktif.

    component_games = featured_data + page_data

    _initialize_game_state()

    # Graph tetap mencakup seluruh koleksi game.
    _get_game_graph(all_games)

    selected_index = game_carousel(
        mode="gallery",
        games=page_data,
        featured_games=featured_data,
        key=f"collection_gallery_page_{current_page}",
        default=None,
    )

    # -----------------------------------------------------
    # GAME DETAILS
    # -----------------------------------------------------

    _handle_component_selection(
        selected_index,
        component_games,
        all_games,
    )

    # -----------------------------------------------------
    # PAGINATION
    # -----------------------------------------------------

    st.markdown("---")

    new_page = _render_pagination(
        current_page,
        total_pages,
    )

    if new_page != current_page:

        st.session_state.collection_page = new_page

        st.rerun()

    # Informasi halaman
    if total_remaining > 0:

        displayed_start = start + 1
        displayed_end = min(
            end,
            total_remaining,
        )

        st.caption(
            f"Menampilkan game {displayed_start:,}–"
            f"{displayed_end:,} dari "
            f"{total_remaining:,} game setelah Top 3."
        )
