
from pathlib import Path
from html import escape

import streamlit as st
import streamlit.components.v1 as components

from src.game_graph import build_game_graph
from src.sorting_sales import quick_sort_sales
from src.steamgriddb import get_game_covers
from dashboard.layout import show_page_header


# =========================================================
# CONFIGURATION
# =========================================================

PAGE_SIZE = 20
RECOMMENDATION_LIMIT = 6

component_path = (
    Path(__file__).resolve().parent.parent
    / "components"
    / "game-carousel"
)

# Custom component khusus untuk Overview Top 10.
game_carousel = components.declare_component(
    "game_carousel",
    path=str(component_path),
)


# =========================================================
# GAME COLLECTION STYLING
# =========================================================

def _apply_collection_style():

    st.markdown(
        """
        <style>

        /* General typography */
        .collection-page .stMarkdown p {
            font-size: 17px;
        }

        [data-testid="stCaptionContainer"] {
            font-size: 16px;
        }

        /* Collection card title */
        .pv-card-title {
            font-family: 'VT323', monospace;
            font-size: 25px;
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

            margin-top: 10px;
            margin-bottom: 5px;

            text-shadow: 1px 1px 0 #25205C;
        }

        /* Sales information */
        .pv-card-sales {
            font-family: 'VT323', monospace;
            font-size: 21px;
            line-height: 1.1;
            color: #48E6E6;

            height: 1.2em;
            overflow: hidden;

            margin-bottom: 8px;
        }

        .pv-card-meta {
            font-family: 'VT323', monospace;
            font-size: 18px;
            line-height: 1.1;
            color: #AAA9C5;

            height: 1.2em;
            overflow: hidden;
        }

        /* Consistent poster dimensions */
        .pv-cover {
            width: 100%;
            aspect-ratio: 3 / 4;
            overflow: hidden;

            background: #111326;
            border: 1px solid #39366B;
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
            aspect-ratio: 3 / 4;

            display: flex;
            align-items: center;
            justify-content: center;

            background: #17152F;
            border: 1px solid #39366B;
            border-radius: 5px;

            color: #48E6E6;
            font-size: 42px;
        }

        /* Featured labels */
        .pv-rank {
            font-family: 'VT323', monospace;
            font-size: 22px;
            margin-bottom: 8px;
        }

        /* Section heading */
        .pv-section-title {
            color: #48E6E6;
            font-family: 'Press Start 2P', monospace;
            font-size: 13px;
            line-height: 1.9;
            margin: 20px 0 16px;
            text-shadow: 2px 2px 0 #25205C;
        }

        /* Compact pagination */
        .pv-pagination-label {
            color: #48E6E6;
            font-family: 'VT323', monospace;
            font-size: 22px;
            margin: 12px 0 8px;
        }

        /* Slightly larger card buttons */
        [data-testid="stVerticalBlock"] .stButton button {
            font-size: 14px;
        }

        </style>
        """,
        unsafe_allow_html=True,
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
    """Rekomendasi game segenre menggunakan Breadth-First Search."""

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
                width=85,
            )
        else:
            st.markdown("🎮")

    with col_info:

        st.markdown(
            f"""
            **{game['name']}**

            <span style="font-size:17px;">
            <span style="color:#a78bfa;">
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
        <span style="color:#a78bfa; font-size:17px;">
        Global Sales
        </span>

        **:violet[{game['global_sales']}]**
        """,
        unsafe_allow_html=True,
    )


def _render_recommendations(game, all_games):

    st.markdown("---")
    st.markdown(
        f"**🔗 Similar {game['genre']} Games**"
    )

    recs = _get_recommendations(game, all_games)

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

        cols = st.columns(per_row, gap="small")

        for col, rec in zip(
            cols,
            recs[start:start + per_row],
        ):

            with col:

                if rec["cover"]:
                    st.image(
                        rec["cover"],
                        width=100,
                    )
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

        if st.button(
            "Close Details",
            use_container_width=True,
        ):
            st.session_state.selected_game = None
            st.rerun()

    show_dialog()


# =========================================================
# SHARED STATE
# =========================================================

def _initialize_game_state():

    if "selected_game" not in st.session_state:
        st.session_state.selected_game = None

    if "collection_page" not in st.session_state:
        st.session_state.collection_page = 1


# =========================================================
# OVERVIEW: TOP 10 CAROUSEL
# =========================================================

def show_top_100_collection(df):

    st.subheader("🏆 Top 10 Best-Selling Games")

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
        _show_game_details(
            selected_game,
            all_games,
        )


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

    st.markdown(
        '<div class="pv-pagination-label">SELECT PAGE</div>',
        unsafe_allow_html=True,
    )

    pagination_items = _get_pagination_items(
        current_page,
        total_pages,
    )

    # Tombol Prev + nomor halaman + tombol Next.
    weights = (
        [1.4]
        + [0.65] * len(pagination_items)
        + [1.4]
    )

    columns = st.columns(
        weights,
        gap="small",
    )

    next_page = current_page

    # Previous
    with columns[0]:

        if st.button(
            "‹ Prev",
            key="collection_prev",
            disabled=current_page <= 1,
            type="secondary",
            width="content",
        ):
            next_page = current_page - 1

    # Page numbers
    for index, (col, page_number) in enumerate(
        zip(columns[1:-1], pagination_items)
    ):

        with col:

            if page_number is None:

                st.markdown(
                    """
                    <div style="
                        text-align:center;
                        padding-top:7px;
                        color:#AAA9C5;
                        font-size:18px;
                    ">…</div>
                    """,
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
                width="content",
            ):
                next_page = page_number

    # Next
    with columns[-1]:

        if st.button(
            "Next ›",
            key="collection_next",
            disabled=current_page >= total_pages,
            type="secondary",
            width="content",
        ):
            next_page = current_page + 1

    return next_page


# =========================================================
# COLLECTION CARD
# =========================================================

def _render_collection_card(game, key, featured=False):

    with st.container(border=True):

        # Rank label
        if featured:

            rank = game["rank"]

            if rank == "1":
                label = "🥇 TOP 1"
                label_color = "#FFD84D"

            elif rank == "2":
                label = "🥈 TOP 2"
                label_color = "#D8D8EB"

            else:
                label = "🥉 TOP 3"
                label_color = "#FFAD70"

            st.markdown(
                f"""
                <div class="pv-rank" style="color:{label_color};">
                    {label}
                </div>
                """,
                unsafe_allow_html=True,
            )

        # Cover: fixed aspect ratio for every card.
        if game["cover"]:

            cover_url = escape(
                str(game["cover"]),
                quote=True,
            )

            st.markdown(
                f"""
                <div class="pv-cover">
                    <img
                        src="{cover_url}"
                        alt="Game cover"
                        loading="lazy"
                    >
                </div>
                """,
                unsafe_allow_html=True,
            )

        else:

            st.markdown(
                """
                <div class="pv-no-cover">
                    🎮
                </div>
                """,
                unsafe_allow_html=True,
            )

        # Title: fixed two-line height.
        safe_name = escape(str(game["name"]))

        st.markdown(
            f"""
            <div class="pv-card-title" title="{safe_name}">
                {safe_name}
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Sales and metadata: fixed height.
        st.markdown(
            f"""
            <div class="pv-card-sales">
                Global: {escape(game['global_sales'])}
            </div>

            <div class="pv-card-meta">
                {escape(game['platform'])} · {escape(game['year'])}
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.button(
            "VIEW DETAILS",
            key=key,
            on_click=_go_to_game,
            args=(game,),
            use_container_width=True,
        )


# =========================================================
# GAME COLLECTION PAGE
# =========================================================

def show_game_collection(df):

    show_page_header(
        "Game Collection",
        "Explore video games ranked by global sales.",
    )

    _apply_collection_style()
    _initialize_game_state()

    all_games = _get_unique_games(df)
    total_games = len(all_games)

    st.subheader("🎮 Complete Game Collection")

    st.caption(
        f"Total game titles: {total_games:,}"
    )

    if total_games == 0:
        st.info(
            "Tidak ada data game untuk ditampilkan."
        )
        return

    # =====================================================
    # TOP 3 FEATURED
    # =====================================================

    st.markdown(
        """
        <div class="pv-section-title">
            ★ TOP 3 BEST-SELLING GAMES
        </div>
        """,
        unsafe_allow_html=True,
    )

    top_3 = _prepare_game_data(
        all_games.head(3)
    )

    featured_columns = st.columns(
        3,
        gap="medium",
    )

    for index, (col, game) in enumerate(
        zip(featured_columns, top_3)
    ):

        with col:
            _render_collection_card(
                game,
                key=f"featured_game_{index}",
                featured=True,
            )

    st.markdown("---")

    # =====================================================
    # GAME LIBRARY
    # =====================================================

    st.markdown(
        """
        <div class="pv-section-title">
            🎮 GAME LIBRARY
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Top 3 tidak dimasukkan kembali ke library.
    remaining_games = all_games.iloc[3:].reset_index(
        drop=True
    )

    total_remaining = len(remaining_games)

    total_pages = (
        total_remaining + PAGE_SIZE - 1
    ) // PAGE_SIZE

    current_page = st.session_state.collection_page

    current_page = max(
        1,
        min(current_page, max(total_pages, 1)),
    )

    st.session_state.collection_page = current_page

    start = (current_page - 1) * PAGE_SIZE
    end = start + PAGE_SIZE

    page_games = remaining_games.iloc[start:end]
    page_data = _prepare_game_data(page_games)

    # =====================================================
    # POSTER GRID: 5 COLUMNS
    # =====================================================

    if not page_data:

        st.info(
            "Tidak ada game lain untuk ditampilkan."
        )

    else:

        for row_start in range(0, len(page_data), 5):

            row_games = page_data[row_start:row_start + 5]

            columns = st.columns(
                5,
                gap="small",
            )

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

    # =====================================================
    # PAGINATION
    # =====================================================

    st.markdown("---")

    new_page = _render_pagination(
        current_page,
        total_pages,
    )

    if new_page != current_page:

        st.session_state.collection_page = new_page
        st.rerun()

    # =====================================================
    # PAGE INFORMATION
    # =====================================================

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

    # =====================================================
    # GAME DETAILS
    # =====================================================

    selected_game = st.session_state.get("selected_game")

    if selected_game is not None:

        _get_game_graph(all_games)

        _show_game_details(
            selected_game,
            all_games,
        )
