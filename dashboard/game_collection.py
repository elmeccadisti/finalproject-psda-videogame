
import html
from urllib.parse import quote

import streamlit as st

from src.sorting_sales import quick_sort_sales
from src.steamgriddb import get_game_covers
from dashboard.layout import show_page_header


PAGE_SIZE = 20
CARDS_PER_VIEW = 5


def _get_unique_games(df):
    """Mengambil game unik berdasarkan Global_Sales tertinggi."""
    ranked = quick_sort_sales(df)

    unique_games = ranked.drop_duplicates(
        subset=["Name"],
        keep="first",
    )

    return unique_games.reset_index(drop=True)


def _format_sales(value):
    try:
        return f"{float(value):,.2f} million"
    except (TypeError, ValueError):
        return "-"


def _show_game_details(game, cover_url=None):
    """Popup detail game dengan ukuran teks lebih proporsional."""

    @st.dialog("🎮 GAME DETAILS", width="large")
    def game_dialog():

        st.markdown(
            """
            <style>
            [data-testid="stDialog"] h1 {
                font-size: 1.35rem !important;
            }

            [data-testid="stDialog"] h2 {
                font-size: 1.15rem !important;
            }

            [data-testid="stDialog"] h3 {
                font-size: 1rem !important;
            }

            [data-testid="stDialog"] p,
            [data-testid="stDialog"] label,
            [data-testid="stDialog"] .stMarkdown {
                font-size: 0.88rem !important;
            }

            [data-testid="stDialog"] [data-testid="stMetricValue"] {
                font-size: 1.25rem !important;
            }

            [data-testid="stDialog"] [data-testid="stMetricLabel"] {
                font-size: 0.75rem !important;
            }

            [data-testid="stDialog"] [data-testid="stCaptionContainer"] {
                font-size: 0.75rem !important;
            }
            </style>
            """,
            unsafe_allow_html=True,
        )

        left, right = st.columns([0.8, 1.7], gap="large")

        with left:
            if cover_url:
                st.image(
                    cover_url,
                    use_container_width=True,
                )
            else:
                st.markdown(
                    """
                    <div style="
                        height:300px;
                        display:flex;
                        align-items:center;
                        justify-content:center;
                        background:#1e293b;
                        border-radius:12px;
                        font-size:48px;">
                        🎮
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        with right:
            st.subheader(str(game.get("Name", "Unknown")))

            st.markdown(
                f"**Global Rank:** #{game.get('Rank', '-')}"
            )

            st.divider()

            info_left, info_right = st.columns(2)

            with info_left:
                st.caption("PLATFORM")
                st.write(str(game.get("Platform", "-")))

                st.caption("RELEASE YEAR")
                st.write(str(game.get("Year", "-")))

            with info_right:
                st.caption("GENRE")
                st.write(str(game.get("Genre", "-")))

                st.caption("PUBLISHER")
                st.write(str(game.get("Publisher", "-")))

        st.divider()

        st.markdown("### 📊 Regional Sales Performance")

        sales = [
            ("North America", game.get("NA_Sales")),
            ("Europe", game.get("EU_Sales")),
            ("Japan", game.get("JP_Sales")),
            ("Other Regions", game.get("Other_Sales")),
        ]

        sales_columns = st.columns(4)

        for column, (label, value) in zip(sales_columns, sales):
            with column:
                st.metric(label, _format_sales(value))

        st.write("")

        st.metric(
            "🌐 GLOBAL SALES",
            _format_sales(game.get("Global_Sales")),
        )

        st.divider()

        if st.button(
            "Close Details",
            use_container_width=True,
        ):
            if "selected_game" in st.query_params:
                del st.query_params["selected_game"]

            st.rerun()

    game_dialog()


def _render_carousel(games, key_prefix="games"):
    """Carousel horizontal dengan gambar yang bisa diklik."""

    if games.empty:
        st.info("Tidak ada data game.")
        return

    names = games["Name"].astype(str).tolist()

    with st.spinner("Menyiapkan cover game..."):
        cover_map = get_game_covers(names)

    index_key = f"{key_prefix}_carousel_index"

    if index_key not in st.session_state:
        st.session_state[index_key] = 0

    max_start = max(0, len(games) - CARDS_PER_VIEW)

    start = min(
        st.session_state[index_key],
        max_start,
    )

    st.session_state[index_key] = start

    end = min(start + CARDS_PER_VIEW, len(games))

    # Navigasi carousel
    nav_left, nav_info, nav_right = st.columns([1, 5, 1])

    with nav_left:
        if st.button(
            "◀",
            key=f"{key_prefix}_previous",
            disabled=(start == 0),
            use_container_width=True,
        ):
            st.session_state[index_key] = max(
                0,
                start - CARDS_PER_VIEW,
            )
            st.rerun()

    with nav_info:
        st.caption(
            f"Games {start + 1}–{end} of {len(games)}"
        )

    with nav_right:
        if st.button(
            "▶",
            key=f"{key_prefix}_next",
            disabled=(end >= len(games)),
            use_container_width=True,
        ):
            st.session_state[index_key] = min(
                max_start,
                start + CARDS_PER_VIEW,
            )
            st.rerun()

    # Membuat card HTML
    cards = []

    for _, game in games.iloc[start:end].iterrows():
        name = str(game.get("Name", "Unknown"))
        safe_name = html.escape(name)
        cover_url = cover_map.get(name)

        sales = html.escape(
            _format_sales(game.get("Global_Sales"))
        )

        detail_url = "?selected_game=" + quote(name, safe="")

        if cover_url:
            image_content = f"""
                <img
                    class="game-cover"
                    src="{html.escape(str(cover_url), quote=True)}"
                    alt="{safe_name}"
                >
            """
        else:
            image_content = """
                <div class="no-cover">🎮</div>
            """

        cards.append(f"""
            <div class="game-card">
                <a href="{detail_url}" class="game-link">
                    {image_content}
                    <div class="game-name">{safe_name}</div>
                    <div class="game-sales">
                        Global: {sales}
                    </div>
                </a>
            </div>
        """)

    cards_html = "\n".join(cards)

    carousel_html = f"""
    <style>
        .game-carousel {{
            display: flex;
            gap: 16px;
            width: 100%;
            overflow-x: auto;
            padding: 8px 4px 16px;
            scrollbar-width: thin;
            scrollbar-color: #64748b #1e293b;
        }}

        .game-carousel::-webkit-scrollbar {{
            height: 7px;
        }}

        .game-carousel::-webkit-scrollbar-thumb {{
            background: #64748b;
            border-radius: 10px;
        }}

        .game-card {{
            flex: 0 0 150px;
            width: 150px;
            min-width: 150px;
        }}

        .game-link {{
            display: block;
            color: inherit;
            text-decoration: none;
        }}

        .game-cover {{
            width: 150px;
            height: 210px;
            object-fit: cover;
            border-radius: 9px;
            border: 1px solid #334155;
            background: #1e293b;
            display: block;
            transition: transform 0.2s ease;
        }}

        .game-link:hover .game-cover {{
            transform: translateY(-5px);
            border-color: #8b78ff;
        }}

        .no-cover {{
            width: 150px;
            height: 210px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 9px;
            font-size: 42px;
        }}

        .game-name {{
            margin-top: 8px;
            font-size: 12px;
            line-height: 1.4;
            font-weight: bold;
            min-height: 34px;
            overflow-wrap: anywhere;
        }}

        .game-sales {{
            color: #94a3b8;
            font-size: 11px;
            margin-top: 3px;
        }}
    </style>

    <div class="game-carousel">
        {cards_html}
    </div>
    """

    st.html(carousel_html)


def _open_selected_game(games):
    """Membuka dialog ketika gambar game diklik."""

    selected_name = st.query_params.get("selected_game")

    if not selected_name:
        return

    matched = games[
        games["Name"].astype(str) == str(selected_name)
    ]

    if matched.empty:
        del st.query_params["selected_game"]
        return

    game = matched.iloc[0].to_dict()

    with st.spinner("Memuat informasi game..."):
        cover_map = get_game_covers([str(selected_name)])

    _show_game_details(
        game,
        cover_map.get(str(selected_name)),
    )


def show_top_100_collection(df):
    """Menampilkan Top 10 Best-Selling Games."""

    unique_games = _get_unique_games(df).head(10)

    st.subheader("🏆 Top 10 Best-Selling Games")

    st.caption(
        "Klik langsung cover game untuk melihat informasi lengkap."
    )

    if unique_games.empty:
        st.info("Tidak ada data game.")
        return

    _render_carousel(
        unique_games,
        key_prefix="top10_game",
    )

    _open_selected_game(unique_games)


def show_game_collection(df):
    """Menampilkan koleksi game dengan pagination."""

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

    current_games = unique_games.iloc[start:end]

    _render_carousel(
        current_games,
        key_prefix=f"collection_page_{page}",
    )

    _open_selected_game(unique_games)
