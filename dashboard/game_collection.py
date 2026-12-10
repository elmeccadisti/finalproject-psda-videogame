
import html
from urllib.parse import quote

import streamlit as st
import streamlit.components.v1 as components

from src.sorting_sales import quick_sort_sales
from src.steamgriddb import get_game_covers
from dashboard.layout import show_page_header


PAGE_SIZE = 20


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
    """Popup detail game dengan ukuran font lebih kecil."""

    @st.dialog("🎮 GAME DETAILS", width="large")
    def game_dialog():

        st.markdown(
            """
            <style>
            [data-testid="stDialog"] h1 {
                font-size: 1.3rem !important;
            }

            [data-testid="stDialog"] h2 {
                font-size: 1.1rem !important;
            }

            [data-testid="stDialog"] h3 {
                font-size: 0.95rem !important;
            }

            [data-testid="stDialog"] p {
                font-size: 0.85rem !important;
            }

            [data-testid="stDialog"] [data-testid="stMetricValue"] {
                font-size: 1.2rem !important;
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
                st.image(cover_url, use_container_width=True)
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

        if st.button("Close Details", use_container_width=True):
            if "selected_game" in st.query_params:
                del st.query_params["selected_game"]

            st.rerun()

    game_dialog()


def _render_carousel(games):
    """Carousel horizontal dengan efek smooth scrolling."""

    names = games["Name"].astype(str).tolist()

    with st.spinner("Menyiapkan cover game..."):
        cover_map = get_game_covers(names)

    cards = []

    for _, game in games.iterrows():
        name = str(game.get("Name", "Unknown"))
        safe_name = html.escape(name)

        cover_url = cover_map.get(name)

        safe_sales = html.escape(
            _format_sales(game.get("Global_Sales"))
        )

        detail_url = "?selected_game=" + quote(name, safe="")

        if cover_url:
            cover_html = f"""
                <img
                    class="game-cover"
                    src="{html.escape(str(cover_url), quote=True)}"
                    alt="{safe_name}"
                    loading="lazy"
                >
            """
        else:
            cover_html = """
                <div class="no-cover">
                    🎮
                </div>
            """

        cards.append(f"""
            <a class="game-card"
               href="{detail_url}"
               target="_top">

                {cover_html}

                <div class="game-name">{safe_name}</div>

                <div class="game-sales">
                    Global: {safe_sales}
                </div>
            </a>
        """)

    cards_html = "\n".join(cards)

    html_code = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="UTF-8">

    <style>
        * {{
            box-sizing: border-box;
        }}

        body {{
            margin: 0;
            padding: 8px 2px 12px;
            background: transparent;
            color: #f1f5f9;
            font-family: Arial, sans-serif;
        }}

        .hint {{
            color: #94a3b8;
            font-size: 12px;
            margin: 0 0 10px 3px;
        }}

        .carousel-wrapper {{
            position: relative;
            width: 100%;
        }}

        .carousel {{
            display: flex;
            gap: 16px;
            overflow-x: auto;
            overflow-y: hidden;
            padding: 12px 8px 18px;

            scroll-behavior: smooth;
            scroll-snap-type: x mandatory;

            scrollbar-width: none;
            -webkit-overflow-scrolling: touch;
        }}

        .carousel::-webkit-scrollbar {{
            display: none;
        }}

        .game-card {{
            flex: 0 0 150px;
            width: 150px;
            min-width: 150px;

            color: #f1f5f9;
            text-decoration: none;

            scroll-snap-align: start;

            transition:
                transform 0.3s ease,
                opacity 0.3s ease;
        }}

        .game-card:hover {{
            transform: scale(1.06);
            z-index: 2;
        }}

        .game-cover {{
            width: 150px;
            height: 210px;
            object-fit: cover;

            border-radius: 9px;
            border: 1px solid #334155;
            background: #1e293b;

            display: block;

            box-shadow: 0 3px 10px rgba(0,0,0,0.25);

            transition:
                box-shadow 0.3s ease,
                border-color 0.3s ease;
        }}

        .game-card:hover .game-cover {{
            border-color: #8b78ff;
            box-shadow: 0 8px 22px rgba(108,76,255,0.35);
        }}

        .no-cover {{
            width: 150px;
            height: 210px;

            border-radius: 9px;
            background: #1e293b;
            border: 1px solid #334155;

            display: flex;
            align-items: center;
            justify-content: center;

            font-size: 42px;
        }}

        .game-name {{
            margin-top: 9px;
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

        .arrow {{
            position: absolute;
            z-index: 5;

            top: 75px;

            width: 42px;
            height: 55px;

            border: none;
            border-radius: 7px;

            background: rgba(15, 23, 42, 0.88);
            color: white;

            font-size: 30px;
            font-weight: bold;

            cursor: pointer;

            opacity: 0.8;

            transition:
                opacity 0.2s ease,
                background 0.2s ease,
                transform 0.2s ease;
        }}

        .arrow:hover {{
            opacity: 1;
            background: #6c4cff;
            transform: scale(1.08);
        }}

        .arrow-left {{
            left: 5px;
        }}

        .arrow-right {{
            right: 5px;
        }}

        @media (prefers-reduced-motion: reduce) {{
            .carousel {{
                scroll-behavior: auto;
            }}
        }}
    </style>
    </head>

    <body>

        <p class="hint">
            Scroll untuk menjelajahi game atau klik cover untuk melihat detail.
        </p>

        <div class="carousel-wrapper">

            <button class="arrow arrow-left"
                onclick="scrollCarousel(-1)">‹</button>

            <button class="arrow arrow-right"
                onclick="scrollCarousel(1)">›</button>

            <div class="carousel" id="carousel">
                {cards_html}
            </div>

        </div>

        <script>
            const carousel = document.getElementById("carousel");

            function scrollCarousel(direction) {{
                const card = carousel.querySelector(".game-card");

                if (!card) return;

                const cardWidth = card.getBoundingClientRect().width;
                const gap = 16;

                const distance = (cardWidth + gap) * 3;

                carousel.scrollBy({{
                    left: direction * distance,
                    behavior: "smooth"
                }});
            }}
        </script>

    </body>
    </html>
    """

    components.html(
        html_code,
        height=340,
        scrolling=False,
    )


def _open_selected_game(games):
    """Membuka dialog ketika cover game diklik."""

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
        "Sepuluh game dengan Global Sales tertinggi."
    )

    if unique_games.empty:
        st.info("Tidak ada data game.")
        return

    _render_carousel(unique_games)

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
        "Pili
import html
from urllib.parse import quote

import streamlit as st
import streamlit.components.v1 as components

from src.sorting_sales import quick_sort_sales
from src.steamgriddb import get_game_covers
from dashboard.layout import show_page_header


PAGE_SIZE = 20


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
    """Menampilkan popup detail game."""

    @st.dialog("🎮 GAME DETAILS", width="large")
    def game_dialog():

        st.markdown(
            """
            <style>
            [data-testid="stDialog"] h1 {
                font-size: 1.3rem !important;
            }

            [data-testid="stDialog"] h2 {
                font-size: 1.1rem !important;
            }

            [data-testid="stDialog"] h3 {
                font-size: 0.95rem !important;
            }

            [data-testid="stDialog"] p {
                font-size: 0.85rem !important;
            }

            [data-testid="stDialog"] [data-testid="stMetricValue"] {
                font-size: 1.2rem !important;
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
                st.image(cover_url, use_container_width=True)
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

        if st.button("Close Details", use_container_width=True):
            if "selected_game" in st.query_params:
                del st.query_params["selected_game"]

            st.rerun()

    game_dialog()


def _render_carousel(games):
    """Carousel horizontal dengan smooth scrolling."""

    names = games["Name"].astype(str).tolist()

    with st.spinner("Menyiapkan cover game..."):
        cover_map = get_game_covers(names)

    # URL halaman utama Streamlit, termasuk path halaman aktif.
    # st.context.url tidak menyertakan query parameter.
    page_url = st.context.url

    cards = []

    for _, game in games.iterrows():
        name = str(game.get("Name", "Unknown"))
        safe_name = html.escape(name)

        cover_url = cover_map.get(name)

        safe_sales = html.escape(
            _format_sales(game.get("Global_Sales"))
        )

        # Gunakan URL absolut agar klik dari iframe
        # diarahkan ke halaman utama Streamlit.
        detail_url = (
            f"{page_url}?selected_game={quote(name, safe='')}"
        )

        safe_detail_url = html.escape(
            detail_url,
            quote=True,
        )

        if cover_url:
            cover_html = f"""
                <img
                    class="game-cover"
                    src="{html.escape(str(cover_url), quote=True)}"
                    alt="{safe_name}"
                    loading="lazy"
                >
            """
        else:
            cover_html = """
                <div class="no-cover">
                    🎮
                </div>
            """

        cards.append(f"""
            <a class="game-card"
               href="{safe_detail_url}"
               target="_top">

                {cover_html}

                <div class="game-name">{safe_name}</div>

                <div class="game-sales">
                    Global: {safe_sales}
                </div>
            </a>
        """)

    cards_html = "\n".join(cards)

    html_code = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="UTF-8">

    <style>
        * {{
            box-sizing: border-box;
        }}

        body {{
            margin: 0;
            padding: 8px 2px 12px;
            background: transparent;
            color: #f1f5f9;
            font-family: Arial, sans-serif;
        }}

        .hint {{
            color: #94a3b8;
            font-size: 12px;
            margin: 0 0 10px 3px;
        }}

        .carousel-wrapper {{
            position: relative;
            width: 100%;
        }}

        .carousel {{
            display: flex;
            gap: 16px;
            overflow-x: auto;
            overflow-y: hidden;
            padding: 12px 8px 18px;

            scroll-behavior: smooth;
            scroll-snap-type: x mandatory;

            scrollbar-width: none;
            -webkit-overflow-scrolling: touch;
        }}

        .carousel::-webkit-scrollbar {{
            display: none;
        }}

        .game-card {{
            flex: 0 0 150px;
            width: 150px;
            min-width: 150px;

            color: #f1f5f9;
            text-decoration: none;

            scroll-snap-align: start;

            transition:
                transform 0.3s ease,
                opacity 0.3s ease;
        }}

        .game-card:hover {{
            transform: scale(1.06);
            z-index: 2;
        }}

        .game-cover {{
            width: 150px;
            height: 210px;
            object-fit: cover;

            border-radius: 9px;
            border: 1px solid #334155;
            background: #1e293b;

            display: block;

            box-shadow: 0 3px 10px rgba(0,0,0,0.25);

            transition:
                box-shadow 0.3s ease,
                border-color 0.3s ease;
        }}

        .game-card:hover .game-cover {{
            border-color: #8b78ff;
            box-shadow: 0 8px 22px rgba(108,76,255,0.35);
        }}

        .no-cover {{
            width: 150px;
            height: 210px;

            border-radius: 9px;
            background: #1e293b;
            border: 1px solid #334155;

            display: flex;
            align-items: center;
            justify-content: center;

            font-size: 42px;
        }}

        .game-name {{
            margin-top: 9px;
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

        .arrow {{
            position: absolute;
            z-index: 5;

            top: 75px;

            width: 42px;
            height: 55px;

            border: none;
            border-radius: 7px;

            background: rgba(15, 23, 42, 0.88);
            color: white;

            font-size: 30px;
            font-weight: bold;

            cursor: pointer;

            opacity: 0.8;

            transition:
                opacity 0.2s ease,
                background 0.2s ease,
                transform 0.2s ease;
        }}

        .arrow:hover {{
            opacity: 1;
            background: #6c4cff;
            transform: scale(1.08);
        }}

        .arrow-left {{
            left: 5px;
        }}

        .arrow-right {{
            right: 5px;
        }}

        @media (prefers-reduced-motion: reduce) {{
            .carousel {{
                scroll-behavior: auto;
            }}
        }}
    </style>
    </head>

    <body>

        <p class="hint">
            Scroll untuk menjelajahi game atau klik cover untuk melihat detail.
        </p>

        <div class="carousel-wrapper">

            <button class="arrow arrow-left"
                onclick="scrollCarousel(-1)">‹</button>

            <button class="arrow arrow-right"
                onclick="scrollCarousel(1)">›</button>

            <div class="carousel" id="carousel">
                {cards_html}
            </div>

        </div>

        <script>
            const carousel = document.getElementById("carousel");

            function scrollCarousel(direction) {{
                const card = carousel.querySelector(".game-card");

                if (!card) return;

                const cardWidth = card.getBoundingClientRect().width;
                const gap = 16;

                const distance = (cardWidth + gap) * 3;

                carousel.scrollBy({{
                    left: direction * distance,
                    behavior: "smooth"
                }});
            }}
        </script>

    </body>
    </html>
    """

    components.html(
        html_code,
        height=340,
        scrolling=False,
    )


def _open_selected_game(games):
    """Membuka dialog ketika cover game diklik."""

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
        "Sepuluh game dengan Global Sales tertinggi."
    )

    if unique_games.empty:
        st.info("Tidak ada data game.")
        return

    _render_carousel(unique_games)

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

    _render_carousel(current_games)

    _open_selected_game(unique_games)
h kelompok game",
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

    _render_carousel(current_games)

    _open_selected_game(unique_games)
