
import streamlit as st

from src.sorting_sales import quick_sort_sales
from src.steamgriddb import get_game_covers
from dashboard.layout import show_page_header


PAGE_SIZE = 20
CARDS_PER_ROW = 5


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
    """Menampilkan detail game menggunakan native Streamlit Dialog."""

    @st.dialog("🎮 GAME DETAILS", width="large")
    def game_dialog():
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
                        font-size:60px;">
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
            st.session_state.pop("selected_game", None)
            st.rerun()

    game_dialog()


def _render_carousel(games, key_prefix="games"):
    """
    Menampilkan card game dengan tombol native Streamlit.
    Setiap tombol memilih game untuk ditampilkan dalam dialog.
    """

    names = games["Name"].astype(str).tolist()

    with st.spinner("Menyiapkan cover game..."):
        cover_map = get_game_covers(names)

    for start in range(0, len(games), CARDS_PER_ROW):
        row_games = games.iloc[start:start + CARDS_PER_ROW]
        columns = st.columns(CARDS_PER_ROW)

        for offset, (_, game) in enumerate(row_games.iterrows()):
            card_index = start + offset
            name = str(game.get("Name", "Unknown"))
            cover_url = cover_map.get(name)

            with columns[offset]:
                if cover_url:
                    st.image(
                        cover_url,
                        use_container_width=True,
                    )
                else:
                    st.markdown(
                        """
                        <div style="
                            height:190px;
                            display:flex;
                            align-items:center;
                            justify-content:center;
                            background:#1e293b;
                            border:1px solid #334155;
                            border-radius:9px;
                            font-size:42px;">
                            🎮
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                st.markdown(
                    f"**{name}**"
                )

                st.caption(
                    f"Global Sales: "
                    f"{_format_sales(game.get('Global_Sales'))}"
                )

                if st.button(
                    "🔎 View Details",
                    key=f"{key_prefix}_{card_index}",
                    use_container_width=True,
                ):
                    st.session_state["selected_game"] = name
                    st.rerun()


def _open_selected_game(games):
    """Membuka dialog berdasarkan game yang dipilih."""

    selected_name = st.session_state.get("selected_game")

    if not selected_name:
        return

    matched = games[
        games["Name"].astype(str) == str(selected_name)
    ]

    if matched.empty:
        st.session_state.pop("selected_game", None)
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
        "Sepuluh game dengan Global Sales tertinggi. "
        "Klik View Details untuk melihat informasi lengkap."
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
