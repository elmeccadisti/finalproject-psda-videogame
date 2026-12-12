
import streamlit as st

from dashboard.layout import show_arcade_banner
from dashboard.game_collection import (
    _apply_collection_style,
    _prepare_game_data,
    _render_collection_card,
    _get_unique_games,
    _show_game_details,
)
from src.game_tree import build_game_tree
from src.sorting_sales import quick_sort_sales


# =========================================================
# CONFIGURATION
# =========================================================

ITEMS_PER_PAGE = 15
CARDS_PER_ROW = 5


# =========================================================
# TREE DATA
# =========================================================

@st.cache_resource(show_spinner="Menyusun koleksi game...")
def _get_tree(df):
    return build_game_tree(df)


def _pick(tree, label, path, key, disabled=False):
    """
    Menampilkan dropdown berdasarkan anak node
    pada tree yang sedang dipilih.
    """
    options = [] if disabled else tree.options(*path)

    return st.selectbox(
        label,
        options=options,
        index=None,
        format_func=lambda name: (
            f"{name} ({tree.find(*path, name).count:,})"
        ),
        placeholder=f"Pilih {label}",
        disabled=disabled,
        key=key,
    )


# =========================================================
# PAGINATION
# =========================================================

def _show_pagination(total_items, total_pages):

    if total_pages <= 1:
        return

    current_page = st.session_state.explorer_page

    col_prev, col_info, col_next = st.columns([1, 2, 1])

    with col_prev:
        if st.button(
            "← Sebelumnya",
            disabled=current_page <= 1,
            use_container_width=True,
            key="explorer_prev",
        ):
            st.session_state.explorer_page -= 1
            st.rerun()

    with col_info:
        st.markdown(
            f"""
            <div style="
                text-align:center;
                padding:8px;
                font-weight:bold;
            ">
                Halaman {current_page} dari {total_pages}
                <br>
                <small>{total_items:,} game ditemukan</small>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_next:
        if st.button(
            "Selanjutnya →",
            disabled=current_page >= total_pages,
            use_container_width=True,
            key="explorer_next",
        ):
            st.session_state.explorer_page += 1
            st.rerun()


# =========================================================
# GAME EXPLORER
# =========================================================

def show_tree_explorer(df):

    # -----------------------------------------------------
    # INITIALIZE STATE
    # -----------------------------------------------------

    if "explorer_page" not in st.session_state:
        st.session_state.explorer_page = 1

    if "explorer_previous_path" not in st.session_state:
        st.session_state.explorer_previous_path = None

    if "selected_game" not in st.session_state:
        st.session_state.selected_game = None

    # -----------------------------------------------------
    # HEADER
    # -----------------------------------------------------

    show_arcade_banner(
        active_page="tree_explorer",
        subtitle=(
            f"Jelajahi koleksi dari {len(df):,} "
            "data penjualan video game."
        ),
    )

    # -----------------------------------------------------
    # COLLECTION STYLE
    # -----------------------------------------------------

    # Gunakan CSS asli dari Game Collection.
    # Jangan menuliskan ulang CSS di halaman ini.
    _apply_collection_style()

    # -----------------------------------------------------
    # BUILD TREE
    # -----------------------------------------------------

    tree = _get_tree(df)

    st.markdown(
        """
        <div style="
            margin: 18px 0 12px 0;
            font-size: 1.05rem;
            font-weight: bold;
        ">
            🧭 Jelajahi Berdasarkan Kategori
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_genre, col_platform, col_publisher = st.columns(3)

    with col_genre:
        genre = _pick(
            tree,
            "Genre",
            (),
            key="tree_genre",
        )

    with col_platform:
        platform = _pick(
            tree,
            "Platform",
            (genre,),
            key="tree_platform",
            disabled=genre is None,
        )

    with col_publisher:
        publisher = _pick(
            tree,
            "Publisher",
            (genre, platform),
            key="tree_publisher",
            disabled=platform is None,
        )

    # -----------------------------------------------------
    # SELECTED PATH
    # -----------------------------------------------------

    path = []

    for value in (genre, platform, publisher):
        if value is None:
            break

        path.append(value)

    path_label = " → ".join(["Semua Game"] + path)

    st.markdown(
        f"""
        <div style="
            background: rgba(15, 20, 45, 0.75);
            border: 1px solid #6554c0;
            border-radius: 10px;
            padding: 12px 16px;
            margin: 14px 0 20px 0;
        ">
            <div style="
                color: #9da9d8;
                font-size: 0.8rem;
                margin-bottom: 5px;
            ">
                LOKASI PENELUSURAN
            </div>

            <div style="
                color: #ffffff;
                font-weight: bold;
            ">
                {path_label}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # -----------------------------------------------------
    # EMPTY SELECTION
    # -----------------------------------------------------

    if not path:
        st.info(
            "Silakan pilih genre terlebih dahulu "
            "untuk mulai menjelajahi koleksi game."
        )
        return

    # -----------------------------------------------------
    # GET TREE RESULT
    # -----------------------------------------------------

    row_indices = tree.collect_rows(*path)

    if not row_indices:
        st.warning(
            "Tidak ada game yang ditemukan pada kategori ini."
        )
        return

    result = quick_sort_sales(
        df.iloc[row_indices]
    ).reset_index(drop=True)

    total_items = len(result)

    if total_items == 0:
        st.warning(
            "Tidak ada game yang ditemukan pada kategori ini."
        )
        return

    # -----------------------------------------------------
    # RESULT INFORMATION
    # -----------------------------------------------------

    st.markdown(
        f"""
        <div style="
            margin: 12px 0 18px 0;
            padding: 15px;
            border-radius: 10px;
            background: rgba(20, 35, 65, 0.65);
            border-left: 4px solid #00d9ff;
        ">
            <div style="
                font-size: 1.15rem;
                font-weight: bold;
                color: #00e5ff;
            ">
                {total_items:,} game ditemukan!
            </div>

            <div style="
                color: #c5cbe3;
                font-size: 0.9rem;
                margin-top: 5px;
            ">
                Daftar game diurutkan berdasarkan total
                penjualan global tertinggi.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # -----------------------------------------------------
    # RESET PAGINATION WHEN CATEGORY CHANGES
    # -----------------------------------------------------

    current_path = tuple(path)

    if st.session_state.explorer_previous_path != current_path:
        st.session_state.explorer_page = 1
        st.session_state.explorer_previous_path = current_path

    # -----------------------------------------------------
    # PAGINATION CALCULATION
    # -----------------------------------------------------

    total_pages = (
        total_items + ITEMS_PER_PAGE - 1
    ) // ITEMS_PER_PAGE

    st.session_state.explorer_page = min(
        max(st.session_state.explorer_page, 1),
        total_pages,
    )

    current_page = st.session_state.explorer_page

    start_index = (current_page - 1) * ITEMS_PER_PAGE
    end_index = min(
        start_index + ITEMS_PER_PAGE,
        total_items,
    )

    page_result = result.iloc[
        start_index:end_index
    ].copy()

    # -----------------------------------------------------
    # GAME CARDS
    # -----------------------------------------------------

    st.markdown(
        """
        <div style="
            margin: 18px 0 12px 0;
            font-size: 1.05rem;
            font-weight: bold;
        ">
            🎮 Hasil Penelusuran Game
        </div>
        """,
        unsafe_allow_html=True,
    )

    # PENTING:
    # Fungsi ini mengembalikan SATU list dictionary game.
    # Setiap dictionary sudah memiliki cover dan informasi game.
    games = _prepare_game_data(page_result)

    # -----------------------------------------------------
    # RENDER GAME GRID
    # -----------------------------------------------------

    for row_start in range(
        0,
        len(games),
        CARDS_PER_ROW,
    ):

        columns = st.columns(
            CARDS_PER_ROW,
            gap="small",
        )

        row_games = games[
            row_start:row_start + CARDS_PER_ROW
        ]

        for col, game in zip(columns, row_games):

            with col:
                _render_collection_card(
                    game,
                    key=(
                        f"explorer_{current_page}_"
                        f"{row_start}_{game['rank']}"
                    ),
                )

    # -----------------------------------------------------
    # PAGINATION
    # -----------------------------------------------------

    st.markdown("---")

    _show_pagination(
        total_items=total_items,
        total_pages=total_pages,
    )

    st.caption(
        f"Menampilkan game {start_index + 1:,}–{end_index:,} "
        f"dari total {total_items:,} game."
    )

    # -----------------------------------------------------
    # GAME DETAILS
    # -----------------------------------------------------

    selected_game = st.session_state.get("selected_game")

    if selected_game is not None:

        all_games = _get_unique_games(df)

        _show_game_details(
            selected_game,
            all_games,
        )
