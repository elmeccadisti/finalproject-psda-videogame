from pathlib import Path
from html import escape

import streamlit as st
import streamlit.components.v1 as components

from src.game_graph import build_game_graph
from src.sorting_sales import quick_sort_sales
from src.searching_substring import linear_search_substring
from src.hashing_filter import (
    build_filter_hash_index,
    filter_with_hash_index,
)
from src.steamgriddb import get_game_covers
from dashboard.layout import show_arcade_banner


# =========================================================
# CONFIGURATION
# =========================================================

PAGE_SIZE = 15  # 5 kolom x 3 baris agar fit di layar
RECOMMENDATION_LIMIT = 6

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
# GAME COLLECTION STYLING
# =========================================================

def _apply_collection_style():
    css = """
<style>
/* Judul kartu game (ringkas agar fit di layar) */
.pv-card-title {
    font-family: 'VT323', monospace;
    font-size: 21px;
    line-height: 1.05;
    color: #F5F3FF;
    height: 2.1em;
    min-height: 2.1em;
    max-height: 2.1em;
    display: -webkit-box;
    -webkit-box-orient: vertical;
    -webkit-line-clamp: 2;
    overflow: hidden;
    overflow-wrap: anywhere;
    margin-top: 8px;
    margin-bottom: 4px;
    text-align: center;
    text-shadow: 1px 1px 0 #1C2766;
}

/* Info penjualan & platform */
.pv-card-sales {
    font-family: 'VT323', monospace;
    font-size: 19px;
    line-height: 1.1;
    color: #FFD84D;
    text-align: center;
    height: 1.15em;
    overflow: hidden;
    margin-bottom: 2px;
}

.pv-card-meta {
    font-family: 'VT323', monospace;
    font-size: 16px;
    line-height: 1.1;
    color: #9DA4C9;
    text-align: center;
    height: 1.15em;
    overflow: hidden;
    margin-bottom: 8px;
}

/* Cover rasio 1:1 / persegi ringkas agar 3 baris muat di layar */
.pv-cover {
    width: 100%;
    aspect-ratio: 1 / 1;
    overflow: hidden;
    background: #0D1026;
    border: 2px solid #38499E;
    border-radius: 5px;
}

.pv-cover img {
    display: block;
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.pv-no-cover {
    width: 100%;
    aspect-ratio: 1 / 1;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #14193B;
    border: 2px solid #38499E;
    border-radius: 5px;
    color: #7A95FF;
    font-size: 36px;
}

/* Input & Dropdown tema Pixel Arcade */
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    font-family: 'VT323', monospace !important;
    font-size: 1.2rem !important;
    color: #F5F3FF !important;
    background: #0E1229 !important;
    border: 2px solid #38499E !important;
    border-radius: 4px !important;
}

[data-baseweb="popover"] {
    background: #10142C !important;
}

/* Tombol Lihat Detail di dalam kartu game */
[data-testid="stVerticalBlockBorderWrapper"] .stButton > button {
    font-family: 'VT323', monospace !important;
    font-size: 1.05rem !important;
    padding: 2px 8px !important;
    min-height: 30px !important;
    background: #2C3E99 !important;
    border: 2px solid #6E8BFF !important;
    color: #F5F3FF !important;
}

[data-testid="stVerticalBlockBorderWrapper"] .stButton > button:hover {
    background: #FFD84D !important;
    border-color: #FFF0A6 !important;
    color: #101326 !important;
}
</style>
"""
    st.markdown(css, unsafe_allow_html=True)


# =========================================================
# GAME DATA & FILTER INDEX
# =========================================================

@st.cache_data(show_spinner=False)
def _get_unique_games(df):
    ranked = quick_sort_sales(df)
    unique_games = ranked.drop_duplicates(
        subset=["Name"],
        keep="first",
    )
    return unique_games.reset_index(drop=True)


@st.cache_data(show_spinner=False)
def _get_collection_hash_index(games):
    return build_filter_hash_index(games)


def _format_sales(value):
    try:
        return f"{float(value):,.2f} M"
    except (TypeError, ValueError):
        return "-"


@st.cache_resource(show_spinner="Membangun graph rekomendasi...")
def _get_game_graph(_games):
    return build_game_graph(_games)


def _build_game_dict(game, cover_map):
    name = str(game.get("Name", "Unknown"))
    year_raw = game.get("Year", "-")
    try:
        year_str = str(int(float(year_raw)))
    except (TypeError, ValueError):
        year_str = str(year_raw)

    return {
        "name": name,
        "cover": cover_map.get(name) or "",
        "rank": str(game.get("Rank", "-")),
        "platform": str(game.get("Platform", "-")),
        "year": year_str,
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
# GAME RECOMMENDATION & DETAILS DIALOG
# =========================================================

def _get_recommendations(game, all_games):
    graph = _get_game_graph(all_games)
    names = graph.recommend(
        game["name"],
        limit=RECOMMENDATION_LIMIT,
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
        else name[:max_len - 1] + "…"
    )


def _render_game_info(game):
    col_cover, col_info = st.columns(
        [0.7, 2.8],
        vertical_alignment="center",
        gap="small",
    )

    with col_cover:
        if game["cover"]:
            st.image(game["cover"], width=85)
        else:
            st.markdown("🎮")

    with col_info:
        st.markdown(
            f"""
            **{game['name']}**

            <span style="font-size:17px;">
            <span style="color:#FFD84D;">
            Global Rank #{game['rank']}
            </span>
            <br>
            {game['platform']} · {game['year']}
            <br>
            {game['genre']} · {game['publisher']}
            </span>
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
        <span style="color:#7A95FF; font-size:17px;">
        Global Sales
        </span>

        **:orange[{game['global_sales']}]**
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
                    st.image(rec["cover"], width=100)
                else:
                    st.markdown("🎮")

                st.button(
                    _short_name(rec["name"]),
                    key=f"rec_{game['name']}_{rec['name']}",
                    help=rec["name"],
                    on_click=_go_to_game,
                    args=(rec,),
                    use_container_width=True,
                )

                st.caption(f"{rec['platform']} · {rec['year']}")


def _show_game_details(game, all_games):
    @st.dialog("Game Details", width="small")
    def show_dialog():
        current = st.session_state.get("selected_game") or game
        _render_game_info(current)
        _render_recommendations(current, all_games)

        if st.button("Close Details", use_container_width=True):
            st.session_state.selected_game = None
            st.rerun()

    show_dialog()


# =========================================================
# SHARED STATE
# =========================================================

def _initialize_game_state():
    defaults = {
        "selected_game": None,
        "collection_page": 1,
        "gc_search_query": "",
        "gc_genre": "Semua Genre",
        "gc_platform": "Semua Platform",
        "gc_year": "Semua Tahun",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


# =========================================================
# OVERVIEW: TOP 10 CAROUSEL
# =========================================================

def show_top_100_collection(df):
    header_html = (
        '<div style="margin-top: 6px; margin-bottom: 10px;">'
        '<div class="pv-section-title">🏆 TOP 10 BEST-SELLING GAMES</div>'
        '<div class="pv-section-description">'
        'Sepuluh game dengan Global Sales tertinggi. Hover untuk memperbesar cover dan klik untuk melihat detail.'
        '</div>'
        '</div>'
    )
    st.markdown(header_html, unsafe_allow_html=True)

    all_games = _get_unique_games(df)
    top_10 = all_games.head(10)

    if top_10.empty:
        st.info("Tidak ada data game untuk ditampilkan.")
        return

    _initialize_game_state()

    game_data = _prepare_game_data(top_10)
    _get_game_graph(all_games)

    selected_index = game_carousel(
        mode="carousel",
        games=game_data,
        featured_games=[],
        key="top_games_carousel",
        default=None,
    )

    if (
        isinstance(selected_index, int)
        and not isinstance(selected_index, bool)
        and 0 <= selected_index < len(game_data)
    ):
        st.session_state.selected_game = game_data[selected_index]

    selected_game = st.session_state.get("selected_game")

    if selected_game is not None:
        _show_game_details(selected_game, all_games)


# =========================================================
# PAGINATION
# =========================================================

def _get_pagination_items(current_page, total_pages):
    if total_pages <= 7:
        return list(range(1, total_pages + 1))

    if current_page <= 4:
        return [1, 2, 3, 4, 5, None, total_pages]

    if current_page >= total_pages - 3:
        return [
            1,
            None,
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

    pagination_items = _get_pagination_items(
        current_page,
        total_pages,
    )

    _, center_area, _ = st.columns([1.2, 3.6, 1.2])
    with center_area:
        weights = [1.5] + [0.7] * len(pagination_items) + [1.5]
        columns = st.columns(weights, gap="small")
        next_page = current_page

        with columns[0]:
            if st.button(
                "‹ Sebelumnya",
                key="collection_prev",
                disabled=current_page <= 1,
                type="secondary",
                use_container_width=True,
            ):
                next_page = current_page - 1

        for col, page_number in zip(columns[1:-1], pagination_items):
            with col:
                if page_number is None:
                    st.markdown(
                        '<div style="text-align:center; padding-top:6px; color:#9DA4C9; font-size:18px;">…</div>',
                        unsafe_allow_html=True,
                    )
                    continue

                if st.button(
                    str(page_number),
                    key=f"collection_page_{page_number}",
                    type="primary" if page_number == current_page else "secondary",
                    use_container_width=True,
                ):
                    next_page = page_number

        with columns[-1]:
            if st.button(
                "Berikutnya ›",
                key="collection_next",
                disabled=current_page >= total_pages,
                type="secondary",
                use_container_width=True,
            ):
                next_page = current_page + 1

    return next_page


# =========================================================
# COLLECTION CARD
# =========================================================

def _render_collection_card(game, key):
    with st.container(border=True):
        if game["cover"]:
            cover_url = escape(str(game["cover"]), quote=True)
            st.markdown(
                f'<div class="pv-cover"><img src="{cover_url}" alt="Game cover" loading="lazy"></div>',
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                '<div class="pv-no-cover">🎮</div>',
                unsafe_allow_html=True,
            )

        safe_name = escape(str(game["name"]))
        st.markdown(
            f'<div class="pv-card-title" title="{safe_name}">{safe_name}</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            f'<div class="pv-card-sales">Global: {escape(game["global_sales"])}</div>'
            f'<div class="pv-card-meta">{escape(game["platform"])} · {escape(game["year"])}</div>',
            unsafe_allow_html=True,
        )

        st.button(
            "Lihat Detail",
            key=key,
            on_click=_go_to_game,
            args=(game,),
            use_container_width=True,
        )


# =========================================================
# GAME COLLECTION PAGE (BANNER + SEARCH + FILTER + GRID)
# =========================================================

def show_game_collection(df):
    _apply_collection_style()
    _initialize_game_state()

    all_games = _get_unique_games(df)
    total_records = len(df)

    # 1. Arcade Banner dengan menu vertikal (GAME COLLECTION aktif)
    show_arcade_banner(
        active_page="game_collection",
        subtitle=f"Arsip penjualan video game dari {total_records:,} judul.",
    )

    if all_games.empty:
        st.info("Tidak ada data game untuk ditampilkan.")
        return

    hash_index = _get_collection_hash_index(all_games)
    options = hash_index["options"]

    # 2. Panel Search & Dropdown Filter (Genre, Platform, Tahun)
    with st.container(border=True):
        search_col, btn_col = st.columns([5.2, 1], vertical_alignment="bottom")

        with search_col:
            search_input = st.text_input(
                "Cari judul game",
                value=st.session_state.gc_search_query,
                placeholder="🔍 Cari judul game...",
                label_visibility="collapsed",
                key="gc_search_box",
            )

        with btn_col:
            apply_clicked = st.button(
                "▼ Filter",
                type="primary",
                use_container_width=True,
                key="gc_apply_filter",
            )

        f_col1, f_col2, f_col3 = st.columns(3, gap="medium")

        with f_col1:
            selected_genre = st.selectbox(
                "Filter Genre",
                options=["Semua Genre"] + list(options["genres"]),
                key="gc_genre_select",
            )

        with f_col2:
            selected_platform = st.selectbox(
                "Filter Platform",
                options=["Semua Platform"] + list(options["platforms"]),
                key="gc_platform_select",
            )

        with f_col3:
