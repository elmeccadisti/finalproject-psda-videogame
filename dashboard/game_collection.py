
import streamlit as st
import pandas as pd

from src.sorting_sales import quick_sort_sales
from src.steamgriddb import get_game_covers
from dashboard.layout import show_page_header


# =====================================
# CONFIGURATION
# =====================================
PAGE_SIZE = 20


# =====================================
# CAROUSEL STYLE
# =====================================
def _apply_carousel_style():

    st.markdown(
        """
        <style>

        /* Horizontal scroll area */
        .st-key-top100_carousel {
            overflow-x: auto !important;
            overflow-y: hidden !important;
            scrollbar-width: thin;
            scrollbar-color: #38BDF8 #1E293B;
            padding-bottom: 15px;
        }

        /* Keep cards in one row */
        .st-key-top100_carousel [data-testid="stHorizontalBlock"] {
            display: flex !important;
            flex-wrap: nowrap !important;
            overflow-x: auto !important;
            overflow-y: hidden !important;
            gap: 16px !important;
            padding: 8px 4px 18px 4px;
            scroll-behavior: smooth;
            scrollbar-width: thin;
            scrollbar-color: #38BDF8 #1E293B;
        }

        /* Card width */
        .st-key-top100_carousel [data-testid="column"] {
            flex: 0 0 205px !important;
            min-width: 205px !important;
            max-width: 205px !important;
        }

        /* Game card */
        .st-key-top100_carousel [data-testid="stVerticalBlockBorderWrapper"] {
            background: #1E293B;
            border: 1px solid #334155;
            border-radius: 12px;
            padding: 8px;
            transition: transform 0.2s ease, border-color 0.2s ease;
        }

        .st-key-top100_carousel [data-testid="stVerticalBlockBorderWrapper"]:hover {
            border-color: #38BDF8;
            transform: translateY(-4px);
        }

        /* Cover image */
        .st-key-top100_carousel img {
            height: 245px;
            width: 100%;
            object-fit: cover;
            border-radius: 8px;
        }

        /* Scrollbar for Webkit browsers */
        .st-key-top100_carousel ::-webkit-scrollbar {
            height: 8px;
        }

        .st-key-top100_carousel ::-webkit-scrollbar-track {
            background: #1E293B;
            border-radius: 10px;
        }

        .st-key-top100_carousel ::-webkit-scrollbar-thumb {
            background: #38BDF8;
            border-radius: 10px;
        }

        </style>
        """,
        unsafe_allow_html=True
    )


# =====================================
# SORT GAMES
# =====================================
@st.cache_data(show_spinner=False)
def _get_unique_games(df):

    # Quick Sort buatan Orang 2
    ranked = quick_sort_sales(df)

    # Ambil satu record setiap judul game
    unique_games = ranked.drop_duplicates(
        subset=["Name"],
        keep="first"
    )

    return unique_games.reset_index(drop=True)


# =====================================
# GAME DETAIL
# =====================================
def _show_game_details(game):

    st.subheader(f"🎮 {game.get('Name', 'Unknown')}")

    st.divider()

    left, right = st.columns(2)

    with left:
        st.markdown("**GAME INFORMATION**")
        st.write(f"Rank: {_format_value(game.get('Rank'))}")
        st.write(f"Platform: {_format_value(game.get('Platform'))}")
        st.write(f"Year: {_format_value(game.get('Year'))}")

    with right:
        st.markdown("**GAME CATEGORY**")
        st.write(f"Genre: {_format_value(game.get('Genre'))}")
        st.write(f"Publisher: {_format_value(game.get('Publisher'))}")

    st.divider()

    st.markdown("**SALES PERFORMANCE**")

    sales = [
        ("North America", game.get("NA_Sales")),
        ("Europe", game.get("EU_Sales")),
        ("Japan", game.get("JP_Sales")),
        ("Other Regions", game.get("Other_Sales")),
        ("Global Sales", game.get("Global_Sales")),
    ]

    for region, value in sales:
        st.write(f"**{region}:** {_format_sales(value)}")


def _format_value(value):

    if pd.isna(value):
        return "-"

    return str(value)


def _format_sales(value):

    if pd.isna(value):
        return "-"

    return f"{float(value):,.2f} million"


# =====================================
# HORIZONTAL CAROUSEL
# =====================================
def _render_top_carousel(games):

    if games.empty:
        st.info("No games available.")
        return

    names = games["Name"].astype(str).tolist()

    with st.spinner("Loading game covers..."):
        cover_map = get_game_covers(names)

    # Container khusus carousel
    with st.container(
        key="top100_carousel",
        horizontal=True,
        height=440,
        gap="medium"
    ):

        for _, game in games.iterrows():

            name = str(game["Name"])
            cover = cover_map.get(name)

            with st.container(
                width=205,
                border=True,
                gap="small"
            ):

                if cover:
                    st.image(
                        cover,
                        use_container_width=True
                    )
                else:
                    st.markdown(
                        """
                        <div style="
                            height:245px;
                            display:flex;
                            align-items:center;
                            justify-content:center;
                            background:#111827;
                            color:#94A3B8;
                            border-radius:8px;
                        ">
                            Cover unavailable
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                st.markdown(
                    f"**{name}**"
                )

                st.caption(
                    f"{game.get('Platform', '-')} · "
                    f"{_format_sales(game.get('Global_Sales'))}"
                )

                with st.popover(
                    "View details",
                    use_container_width=True
                ):
                    _show_game_details(game.to_dict())


# =====================================
# TOP 100
# =====================================
def show_top_100_collection(df):

    _apply_carousel_style()

    st.write("")

    st.markdown(
        '<div class="pv-section-kicker">BEST SELLERS ARCHIVE</div>',
        unsafe_allow_html=True
    )

    st.subheader("Top 100 best-selling games")

    st.caption(
        "Discover the best-selling games. "
        "Scroll horizontally to explore the collection."
    )

    games = _get_unique_games(df).head(100)

    if games.empty:
        st.info("No games available.")
        return

    total_pages = (len(games) + PAGE_SIZE - 1) // PAGE_SIZE

    page = st.selectbox(
        "Collection page",
        options=list(range(1, total_pages + 1)),
        format_func=lambda x: f"Page {x} of {total_pages}",
        key="top100_carousel_page"
    )

    start = (page - 1) * PAGE_SIZE
    end = start + PAGE_SIZE

    current_games = games.iloc[start:end]

    st.caption(
        f"Showing {start + 1}–{min(end, len(games))} "
        f"of {len(games)} games"
    )

    _render_top_carousel(current_games)


# =====================================
# COMPLETE GAME COLLECTION
# =====================================
def _render_game_grid(games):

    if games.empty:
        st.info("No games found.")
        return

    names = games["Name"].astype(str).tolist()

    with st.spinner("Loading game covers..."):
        cover_map = get_game_covers(names)

    columns = st.columns(4, gap="medium")

    for index, (_, game) in enumerate(games.iterrows()):

        name = str(game["Name"])

        with columns[index % 4]:

            cover = cover_map.get(name)

            if cover:
                st.image(cover, use_container_width=True)
            else:
                st.info("Cover unavailable")

            st.markdown(f"**{name}**")

            st.caption(
                f"{game.get('Platform', '-')} · "
                f"{_format_sales(game.get('Global_Sales'))}"
            )

            with st.popover("View details"):
                _show_game_details(game.to_dict())


def _render_paginated_games(games):

    if games.empty:
        st.info("No games found.")
        return

    total_pages = (len(games) + PAGE_SIZE - 1) // PAGE_SIZE

    page = st.selectbox(
        "Choose page",
        options=list(range(1, total_pages + 1)),
        format_func=lambda x: f"Page {x} of {total_pages}",
        key="catalogue_page"
    )

    start = (page - 1) * PAGE_SIZE
    end = start + PAGE_SIZE

    st.caption(
        f"Showing {start + 1}–{min(end, len(games))} "
        f"of {len(games):,} games"
    )

    _render_game_grid(games.iloc[start:end])


# =====================================
# GAME COLLECTION PAGE
# =====================================
def show_game_collection(df):

    show_page_header(
        "Game Collection",
        "Explore the complete PIXELVAULT video game archive."
    )

    games = _get_unique_games(df)

    st.markdown(f"**{len(games):,} unique game titles**")

    query = st.text_input(
        "Search game title",
        placeholder="Search Super Mario, Pokemon, Wii Sports..."
    )

    if query.strip():

        games = games[
            games["Name"].astype(str).str.contains(
                query.strip(),
                case=False,
                na=False
            )
        ].reset_index(drop=True)

    st.caption(f"{len(games):,} games found.")

    _render_paginated_games(games)
