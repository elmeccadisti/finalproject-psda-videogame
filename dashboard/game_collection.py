import random
from pathlib import Path
from html import escape

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from src.game_graph import build_game_graph
from src.sorting_sales import quick_sort_sales
from src.sorting_name import merge_sort_name
from src.sorting_year import merge_sort_year
from src.searching_substring import linear_search_substring
from src.hashing_filter import (
    build_filter_hash_index,
    filter_with_hash_index,
)
from src.steamgriddb import get_game_covers
from dashboard.layout import show_arcade_banner


PAGE_SIZE = 15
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
# COLLECTION STYLE
# =========================================================

def _apply_collection_style():
    css = """
<style>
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

.pv-cover-wrap {
    position: relative;
    width: 100%;
    aspect-ratio: 1 / 1;
    overflow: hidden;
    background: #0D1026;
    border: 2px solid #38499E;
    border-radius: 5px;
}

.pv-cover-wrap::after {
    content: "";
    position: absolute;
    top: 0;
    left: -120%;
    width: 60%;
    height: 100%;
    background: linear-gradient(
        90deg,
        transparent,
        rgba(255, 255, 255, 0.25),
        transparent
    );
    transform: skewX(-22deg);
    transition: left 0.55s ease;
    pointer-events: none;
}

[data-testid="stVerticalBlockBorderWrapper"]:hover .pv-cover-wrap::after {
    left: 140%;
}

.pv-cover-wrap img {
    display: block;
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.25s ease;
}

[data-testid="stVerticalBlockBorderWrapper"]:hover .pv-cover-wrap img {
    transform: scale(1.06);
}

.pv-no-cover-inner {
    width: 100%;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #14193B;
    color: #7A95FF;
    font-size: 36px;
}

.pv-rank-badge {
    position: absolute;
    top: 6px;
    left: 6px;
    z-index: 3;
    font-family: 'Press Start 2P', monospace;
    font-size: 0.48rem;
    padding: 4px 6px;
    border-radius: 3px;
    background: rgba(8, 9, 20, 0.88);
    border: 1.5px solid #4B6BFF;
    color: #7A95FF;
    text-shadow: 1px 1px 0 #000000;
}

.pv-rank-badge.gold {
    border-color: #FFD84D;
    color: #FFD84D;
    box-shadow: 0 0 8px rgba(255, 216, 77, 0.5);
}

.pv-rank-badge.silver {
    border-color: #E2E6FF;
    color: #E2E6FF;
}

.pv-rank-badge.bronze {
    border-color: #FFAD70;
    color: #FFAD70;
}

.pv-rank-badge.hit {
    border-color: #FF5CA8;
    color: #FF5CA8;
}

.pv-hp-row {
    margin-bottom: 10px;
}

.pv-hp-header {
    display: flex;
    justify-content: space-between;
    font-family: 'VT323', monospace;
    font-size: 1.1rem;
    color: #F5F3FF;
    margin-bottom: 3px;
}

.pv-hp-track {
    width: 100%;
    height: 14px;
    background: #080914;
    border: 2px solid #38499E;
    border-radius: 3px;
    padding: 1px;
    overflow: hidden;
}

.pv-hp-fill {
    height: 100%;
    background-image: repeating-linear-gradient(
        90deg,
        transparent,
        transparent 8px,
        rgba(8, 9, 20, 0.45) 8px,
        rgba(8, 9, 20, 0.45) 10px
    );
    transition: width 0.35s ease;
}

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
# DATA PREPARATION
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
def _get_all_records(df):
    # Semua data tanpa membuang judul yang sama di platform berbeda.
    return quick_sort_sales(df).reset_index(drop=True)


@st.cache_data(show_spinner=False)
def _get_collection_hash_index(games):
    return build_filter_hash_index(games)


def _format_sales(value):
    try:
        return f"{float(value):,.2f} M"
    except (TypeError, ValueError):
        return "-"


def _to_float(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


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
        "na_num": _to_float(game.get("NA_Sales")),
        "eu_num": _to_float(game.get("EU_Sales")),
        "jp_num": _to_float(game.get("JP_Sales")),
        "other_num": _to_float(game.get("Other_Sales")),
        "global_num": _to_float(game.get("Global_Sales")),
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
# SORTING ALGORITHMS
# =========================================================

NUMERIC_COLUMNS = {
    "Rank",
    "Year",
    "NA_Sales",
    "EU_Sales",
    "JP_Sales",
    "Other_Sales",
    "Global_Sales",
}


def _get_sort_value(row, column):
    value = row.get(column)

    if value is None or pd.isna(value):
        return None

    if column in NUMERIC_COLUMNS:
        try:
            return float(value)
        except (TypeError, ValueError):
            return None

    return str(value).casefold()


def _merge_sort_generic(data, column, ascending=True):
    """
    Merge Sort manual yang stabil.

    Nilai kosong/non-numerik ditempatkan di akhir,
    baik untuk ascending maupun descending.
    """
    if data.empty:
        return data.copy()

    if column not in data.columns:
        return data.copy()

    rows = data.to_dict("records")

    def merge_sort(items):
        if len(items) <= 1:
            return items

        middle = len(items) // 2
        left = merge_sort(items[:middle])
        right = merge_sort(items[middle:])

        result = []
        i = 0
        j = 0

        while i < len(left) and j < len(right):
            left_value = _get_sort_value(left[i], column)
            right_value = _get_sort_value(right[j], column)

            left_missing = left_value is None
            right_missing = right_value is None

            if left_missing and right_missing:
                result.append(left[i])
                i += 1

            elif left_missing:
                result.append(right[j])
                j += 1

            elif right_missing:
                result.append(left[i])
                i += 1

            else:
                if ascending:
                    take_left = left_value <= right_value
                else:
                    take_left = left_value >= right_value

                if take_left:
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    j += 1

        result.extend(left[i:])
        result.extend(right[j:])

        return result

    sorted_rows = merge_sort(rows)

    return pd.DataFrame(
        sorted_rows,
        columns=data.columns,
    ).reset_index(drop=True)


def _sort_collection(data, column, order):
    """
    Memilih implementasi sorting sesuai kolom dan arah.

    Quick Sort:
        Global_Sales descending.

    Merge Sort:
        Name ascending.
        Year ascending.

    Merge Sort generik:
        Kombinasi kolom dan arah lainnya.
    """
    if data.empty:
        return data.copy()

    ascending = order == "Ascending"

    if column == "Global_Sales" and not ascending:
        return quick_sort_sales(data)

    if column == "Name" and ascending:
        return merge_sort_name(data).reset_index(drop=True)

    if column == "Year" and ascending:
        return merge_sort_year(data)

    return _merge_sort_generic(
        data,
        column,
        ascending=ascending,
    )


# =========================================================
# GAME DETAIL
# =========================================================

def _get_recommendations(game, all_games):
    graph = _get_game_graph(all_games)

    names = graph.recommend(
        game["name"],
        limit=RECOMMENDATION_LIMIT,
    )

    if not names:
        return []

    # Satu kartu per judul: ambil versi dengan penjualan tertinggi.
    rows = {
        row["Name"]: row
        for row in all_games[all_games["Name"].isin(names)]
        .drop_duplicates(subset="Name", keep="first")
        .to_dict("records")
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
    if len(name) <= max_len:
        return name

    return name[:max_len - 1] + "…"


def _hp_bar_html(label, amount_text, amount_num, total_num, color):
    pct = (
        min(100, int((amount_num / total_num) * 100))
        if total_num > 0
        else 0
    )

    return (
        '<div class="pv-hp-row">'
        '<div class="pv-hp-header">'
        f"<span>{label}</span>"
        f'<span style="color:{color}; font-weight:bold;">'
        f"{amount_text} ({pct}%)</span>"
        "</div>"
        '<div class="pv-hp-track">'
        f'<div class="pv-hp-fill" style="width:{pct}%; '
        f'background-color:{color};"></div>'
        "</div>"
        "</div>"
    )


def _render_game_info(game):
    col_cover, col_info = st.columns(
        [0.75, 2.75],
        vertical_alignment="center",
        gap="small",
    )

    with col_cover:
        if game["cover"]:
            st.image(game["cover"], width=90)
        else:
            st.markdown("🎮")

    with col_info:
        info_html = (
            f"**{game['name']}**\n\n"
            '<span style="font-size:17px;">'
            f'<span style="color:#FFD84D;">'
            f'Global Rank #{game["rank"]}</span><br>'
            f"{game['platform']} · {game['year']}<br>"
            f"{game['genre']} · {game['publisher']}"
            "</span>"
        )

        st.markdown(info_html, unsafe_allow_html=True)

    st.markdown("**⚔️ Regional Sales HP Bars**")

    total_num = game.get("global_num") or (
        game.get("na_num", 0)
        + game.get("eu_num", 0)
        + game.get("jp_num", 0)
        + game.get("other_num", 0)
    )

    bars_html = (
        _hp_bar_html(
            "North America",
            game["na_sales"],
            game.get("na_num", 0),
            total_num,
            "#4B6BFF",
        )
        + _hp_bar_html(
            "Europe",
            game["eu_sales"],
            game.get("eu_num", 0),
            total_num,
            "#48E6E6",
        )
        + _hp_bar_html(
            "Japan",
            game["jp_sales"],
            game.get("jp_num", 0),
            total_num,
            "#FF5CA8",
        )
        + _hp_bar_html(
            "Other Regions",
            game["other_sales"],
            game.get("other_num", 0),
            total_num,
            "#A34CFF",
        )
    )

    st.markdown(bars_html, unsafe_allow_html=True)

    global_html = (
        '---\n<span style="color:#7A95FF; font-size:17px;">'
        "Global Sales</span>\n\n"
        f"**:orange[{game['global_sales']}]**"
    )

    st.markdown(global_html, unsafe_allow_html=True)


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


def _clear_selected_game():
    st.session_state.selected_game = None
    st.session_state.last_carousel_index = None
    st.session_state.carousel_nonce = (
        st.session_state.get("carousel_nonce", 0) + 1
    )


def _show_game_details(game, all_games):
    @st.dialog(
        "Game Details",
        width="small",
        on_dismiss=_clear_selected_game,
    )
    def show_dialog():
        current = st.session_state.get("selected_game") or game

        _render_game_info(current)
        _render_recommendations(current, all_games)

        if st.button("Close Details", use_container_width=True):
            _clear_selected_game()
            st.rerun()

    show_dialog()

# =========================================================
# SESSION STATE
# =========================================================

def _initialize_game_state():
    defaults = {
        "selected_game": None,
        "collection_page": 1,
        "gc_search_query": "",
        "gc_genre": "Semua Genre",
        "gc_platform": "Semua Platform",
        "gc_year": "Semua Tahun",
        "gc_sort_column": "Global_Sales",
        "gc_sort_order": "Descending",
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


# =========================================================
# TOP 10 COLLECTION
# =========================================================

def show_top_100_collection(df):
    header_html = (
        '<div style="margin-top: 6px; margin-bottom: 10px;">'
        '<div class="pv-section-title">🏆 TOP 10 BEST-SELLING GAMES</div>'
        '<div class="pv-section-description">'
        "Sepuluh game dengan Global Sales tertinggi. "
        "Hover untuk memperbesar cover dan klik untuk melihat detail."
        "</div>"
        "</div>"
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

        carousel_nonce = st.session_state.get("carousel_nonce", 0)

    selected_index = game_carousel(
        mode="carousel",
        games=game_data,
        featured_games=[],
        key=f"top_games_carousel_{carousel_nonce}",
        default=None,
    )

    last_idx = st.session_state.get("last_carousel_index")

    if (
        isinstance(selected_index, int)
        and not isinstance(selected_index, bool)
        and 0 <= selected_index < len(game_data)
        and selected_index != last_idx
    ):
        st.session_state.last_carousel_index = selected_index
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

        for col, page_number in zip(
            columns[1:-1],
            pagination_items,
        ):
            with col:
                if page_number is None:
                    st.markdown(
                        '<div style="text-align:center; '
                        'padding-top:6px; color:#9DA4C9; '
                        'font-size:18px;">…</div>',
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
# GAME CARD
# =========================================================

def _get_rank_badge_html(game):
    rank_str = str(game.get("rank", "-"))
    global_num = game.get("global_num", 0.0)

    if rank_str == "1":
        return '<div class="pv-rank-badge gold">🥇 #1</div>'

    if rank_str == "2":
        return '<div class="pv-rank-badge silver">🥈 #2</div>'

    if rank_str == "3":
        return '<div class="pv-rank-badge bronze">🥉 #3</div>'

    if global_num >= 10.0:
        return (
            f'<div class="pv-rank-badge hit">'
            f'🔥 #{escape(rank_str)}</div>'
        )

    return f'<div class="pv-rank-badge">#{escape(rank_str)}</div>'


def _render_collection_card(game, key):
    with st.container(border=True):
        badge_html = _get_rank_badge_html(game)

        if game["cover"]:
            cover_url = escape(str(game["cover"]), quote=True)
            cover_inner = (
                '<img src="'
                f'{cover_url}" alt="Game cover" loading="lazy">'
            )
        else:
            cover_inner = '<div class="pv-no-cover-inner">🎮</div>'

        st.markdown(
            f'<div class="pv-cover-wrap">'
            f'{badge_html}{cover_inner}</div>',
            unsafe_allow_html=True,
        )

        safe_name = escape(str(game["name"]))

        st.markdown(
            f'<div class="pv-card-title" title="{safe_name}">'
            f'{safe_name}</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            f'<div class="pv-card-sales">'
            f'Global: {escape(game["global_sales"])}</div>'
            f'<div class="pv-card-meta">'
            f'{escape(game["platform"])} · '
            f'{escape(game["year"])}</div>',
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
# FILTER OPTIONS
# =========================================================

def _format_year_label(val):
    s = str(val)

    if s.replace(".", "", 1).isdigit():
        return str(int(float(s)))

    return s


def _get_sort_options(df):
    labels = {
        "Global_Sales": "Global Sales",
        "NA_Sales": "North America Sales",
        "EU_Sales": "Europe Sales",
        "JP_Sales": "Japan Sales",
        "Other_Sales": "Other Sales",
        "Name": "Game Name",
        "Year": "Release Year",
        "Rank": "Rank",
    }

    return {
        column: label
        for column, label in labels.items()
        if column in df.columns
    }


# =========================================================
# MAIN GAME COLLECTION PAGE
# =========================================================

def show_game_collection(df):
    _apply_collection_style()
    _initialize_game_state()

    all_games = _get_all_records(df)
    total_records = len(df)

    show_arcade_banner(
        active_page="game_collection",
        subtitle=(
            f"Arsip penjualan video game dari "
            f"{total_records:,} judul."
        ),
    )

    if all_games.empty:
        st.info("Tidak ada data game untuk ditampilkan.")
        return

    hash_index = _get_collection_hash_index(all_games)
    options = hash_index["options"]

    # -----------------------------------------------------
    # SEARCH AND MYSTERY GACHA: SAME ROW
    # -----------------------------------------------------

    st.markdown("**🔍 SEARCH GAME**")

    search_col, gacha_col = st.columns(
        [4.4, 1.4],
        gap="medium",
        vertical_alignment="bottom",
    )

    with search_col:
        search_input = st.text_input(
            "Cari judul game",
            value=st.session_state.gc_search_query,
            placeholder="Ketik judul game yang ingin dicari...",
            label_visibility="collapsed",
            key="gc_search_box",
        )

    with gacha_col:
        gacha_clicked = st.button(
            "🎲 MYSTERY GACHA",
            type="primary",
            use_container_width=True,
            key="gc_mystery_gacha",
        )

    if gacha_clicked:
        random_idx = random.randint(0, len(all_games) - 1)
        random_row = all_games.iloc[[random_idx]]
        random_prepared = _prepare_game_data(random_row)

        if random_prepared:
            st.session_state.selected_game = random_prepared[0]

    # -----------------------------------------------------
    # SORTING AND FILTER: SAME ROW
    # -----------------------------------------------------

    sort_area, filter_area = st.columns(
        [1, 1.6],
        gap="large",
    )

    sort_options = _get_sort_options(all_games)
    sort_columns = list(sort_options.keys())

    with sort_area:
        st.markdown("**↕️ SORT COLLECTION**")

        sort_col, order_col = st.columns(2, gap="small")

        with sort_col:
            selected_sort_column = st.selectbox(
                "Sort by",
                options=sort_columns,
                format_func=lambda x: sort_options[x],
                key="gc_sort_column",
            )

        with order_col:
            selected_sort_order = st.selectbox(
                "Order",
                options=["Descending", "Ascending"],
                key="gc_sort_order",
            )

    with filter_area:
        st.markdown("**⚙️ FILTER COLLECTION**")

        filter_col1, filter_col2, filter_col3 = st.columns(
            3,
            gap="small",
        )

        with filter_col1:
            selected_genre = st.selectbox(
                "Genre",
                options=["Semua Genre"] + list(options["genres"]),
                key="gc_genre_select",
            )

        with filter_col2:
            selected_platform = st.selectbox(
                "Platform",
                options=["Semua Platform"] + list(options["platforms"]),
                key="gc_platform_select",
            )

        with filter_col3:
            year_list = [
                _format_year_label(y)
                for y in options["years"]
            ]

            selected_year = st.selectbox(
                "Year",
                options=["Semua Tahun"] + year_list,
                key="gc_year_select",
            )

    # -----------------------------------------------------
    # RESET PAGINATION WHEN CONTROLS CHANGE
    # -----------------------------------------------------

    filter_changed = (
        search_input != st.session_state.gc_search_query
        or selected_genre != st.session_state.gc_genre
        or selected_platform != st.session_state.gc_platform
        or selected_year != st.session_state.gc_year
        or selected_sort_column != st.session_state.get(
            "gc_previous_sort_column",
            "Global_Sales",
        )
        or selected_sort_order != st.session_state.get(
            "gc_previous_sort_order",
            "Descending",
        )
    )

    if filter_changed:
        st.session_state.gc_search_query = search_input
        st.session_state.gc_genre = selected_genre
        st.session_state.gc_platform = selected_platform
        st.session_state.gc_year = selected_year

        st.session_state.gc_previous_sort_column = selected_sort_column
        st.session_state.gc_previous_sort_order = selected_sort_order

        st.session_state.collection_page = 1
        st.session_state.selected_game = None

    # -----------------------------------------------------
    # HASH-BASED FILTERING
    # -----------------------------------------------------

    genre_arg = (
        []
        if selected_genre == "Semua Genre"
        else [selected_genre]
    )

    platform_arg = (
        []
        if selected_platform == "Semua Platform"
        else [selected_platform]
    )

    if selected_year == "Semua Tahun":
        year_arg = []
    else:
        matched_years = [
            year
            for year in options["years"]
            if _format_year_label(year) == selected_year
        ]

        year_arg = matched_years if matched_years else [selected_year]

    filtered_games = filter_with_hash_index(
        all_games,
        hash_index,
        genre=genre_arg,
        platform=platform_arg,
        year=year_arg,
    )

    # -----------------------------------------------------
    # LINEAR SEARCH
    # -----------------------------------------------------

    if search_input.strip():
        filtered_games = linear_search_substring(
            filtered_games,
            search_input.strip(),
        )

    # -----------------------------------------------------
    # SORTING
    # -----------------------------------------------------

    filtered_games = _sort_collection(
        filtered_games,
        selected_sort_column,
        selected_sort_order,
    )

    filtered_games = filtered_games.reset_index(drop=True)

    # -----------------------------------------------------
    # RESULTS AND PAGINATION
    # -----------------------------------------------------

    total_filtered = len(filtered_games)

    total_pages = max(
        1,
        (total_filtered + PAGE_SIZE - 1) // PAGE_SIZE,
    )

    current_page = max(
        1,
        min(st.session_state.collection_page, total_pages),
    )

    st.session_state.collection_page = current_page

    start = (current_page - 1) * PAGE_SIZE
    end = min(start + PAGE_SIZE, total_filtered)

    st.markdown("---")
    st.markdown("**🎮 GAME RESULTS**")

    if total_filtered == 0:
        st.caption("Total data: 0 game records")

        st.info(
            "Tidak ada game yang cocok dengan kata kunci "
            "atau filter yang dipilih."
        )

    else:
        st.caption(
            f"Total data: {total_filtered:,} game records "
            f"| Menampilkan data {start + 1:,}-{end:,}"
        )

        page_games = filtered_games.iloc[start:end]
        page_data = _prepare_game_data(page_games)

        for row_start in range(0, len(page_data), 5):
            row_games = page_data[row_start:row_start + 5]
            columns = st.columns(5, gap="small")

            for offset, (col, game) in enumerate(
                zip(columns, row_games)
            ):
                game_index = start + row_start + offset

                with col:
                    _render_collection_card(
                        game,
                        key=(
                            f"library_game_"
                            f"{current_page}_{game_index}"
                        ),
                    )

        st.markdown(
            "<div style='height: 12px'></div>",
            unsafe_allow_html=True,
        )

        new_page = _render_pagination(
            current_page,
            total_pages,
        )

        if new_page != current_page:
            st.session_state.collection_page = new_page
            st.session_state.selected_game = None
            st.rerun()

    # -----------------------------------------------------
    # GAME DETAILS
    # -----------------------------------------------------

    selected_game = st.session_state.get("selected_game")

    if selected_game is not None:
        _get_game_graph(all_games)
        _show_game_details(selected_game, all_games)
