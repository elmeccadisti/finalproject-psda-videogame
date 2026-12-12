
import streamlit as st

from dashboard.layout import show_arcade_banner
from dashboard.game_collection import (
    _apply_collection_style,
    _prepare_game_data,
    _render_collection_card,
)
from src.game_tree import build_game_tree
from src.sorting_sales import quick_sort_sales


PAGE_SIZE = 15


# =========================================================
# GAME TREE
# =========================================================

@st.cache_resource(show_spinner="Menyusun tree game...")
def _get_tree(df):
    return build_game_tree(df)


def _pick(tree, label, path, key, disabled=False):
    """Dropdown yang pilihannya hanya berasal dari anak node saat ini."""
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

def _render_explorer_pagination(current_page, total_pages):
    if total_pages <= 1:
        return current_page

    col_prev, col_info, col_next = st.columns(
        [1, 2, 1],
        vertical_alignment="center",
    )

    new_page = current_page

    with col_prev:
        if st.button(
            "‹ Sebelumnya",
            disabled=current_page <= 1,
            use_container_width=True,
            key="explorer_prev",
        ):
            new_page = current_page - 1

    with col_info:
        st.markdown(
            (
                f"<div style='text-align:center; "
                f"padding-top:8px; color:#9DA4C9;'>"
                f"Page <b>{current_page}</b> of "
                f"<b>{total_pages}</b></div>"
            ),
            unsafe_allow_html=True,
        )

    with col_next:
        if st.button(
            "Berikutnya ›",
            disabled=current_page >= total_pages,
            use_container_width=True,
            key="explorer_next",
        ):
            new_page = current_page + 1

    return new_page


# =========================================================
# MAIN GAME EXPLORER
# =========================================================

def show_tree_explorer(df):

    _apply_collection_style()

    # ==========================================
    # ARCADE BANNER
    # ==========================================

    show_arcade_banner(
        active_page="tree_explorer",
        subtitle=(
            f"Explore your game universe from "
            f"{len(df):,} game records."
        ),
    )

    # ==========================================
    # MEMBANGUN GAME TREE
    # ==========================================

    tree = _get_tree(df)

    # ==========================================
    # FILTER HIERARKIS
    # GENRE → PLATFORM → PUBLISHER
    # ==========================================

    st.markdown("**🌳 EXPLORE GAME COLLECTION**")

    col_genre, col_platform, col_publisher = st.columns(
        3,
        gap="medium",
    )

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
            key=f"tree_platform_{genre}",
            disabled=genre is None,
        )

    with col_publisher:
        publisher = _pick(
            tree,
            "Publisher",
            (genre, platform),
            key=f"tree_publisher_{genre}_{platform}",
            disabled=platform is None,
        )

    # ==========================================
    # MENAMPILKAN JALUR TREE
    # ==========================================

    path = []

    for value in (genre, platform, publisher):
        if value is None:
            break

        path.append(value)

    path_label = " → ".join(["All Games", *path])

    st.markdown(
        f"""
        <div style="
            background:#10142C;
            border:1px solid #38499E;
            border-left:4px solid #48E6E6;
            border-radius:5px;
            padding:10px 14px;
            margin:12px 0 18px 0;
            color:#F5F3FF;
            font-family:'VT323', monospace;
            font-size:20px;
        ">
            <span style="color:#48E6E6;">CURRENT PATH:</span>
            {path_label}
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ==========================================
    # HASIL PENELUSURAN TREE
    # ==========================================

    if not path:
        st.info(
            "Pilih Genre terlebih dahulu untuk mulai "
            "menjelajahi koleksi game."
        )
        return

    result = quick_sort_sales(
        df.iloc[tree.collect_rows(*path)]
    ).reset_index(drop=True)

    total_results = len(result)

    st.markdown("---")
    st.markdown("**🎮 DISCOVERED GAMES**")

    if total_results == 0:
        st.info("Tidak ada game yang ditemukan pada kategori ini.")
        return

    st.caption(
        f"Found {total_results:,} game records "
        f"· Sorted by Global Sales (Highest to Lowest)"
    )

    # ==========================================
    # RESET PAGE SAAT FILTER BERUBAH
    # ==========================================

    current_path = tuple(path)

    if st.session_state.get("explorer_previous_path") != current_path:
        st.session_state.explorer_previous_path = current_path
        st.session_state.explorer_page = 1

    # ==========================================
    # PAGINATION
    # ==========================================

    total_pages = max(
        1,
        (total_results + PAGE_SIZE - 1) // PAGE_SIZE,
    )

    current_page = st.session_state.get("explorer_page", 1)
    current_page = max(1, min(current_page, total_pages))

    st.session_state.explorer_page = current_page

    start = (current_page - 1) * PAGE_SIZE
    end = min(start + PAGE_SIZE, total_results)

    page_result = result.iloc[start:end]

    # ==========================================
    # MENYIAPKAN COVER GAME
    # ==========================================

    game_data = _prepare_game_data(page_result)

    # ==========================================
    # GAME COLLECTION GRID
    # ==========================================

    st.caption(
        f"Showing {start + 1:,}–{end:,} "
        f"of {total_results:,} games"
    )

    for row_start in range(0, len(game_data), 5):
        row_games = game_data[row_start:row_start + 5]
        columns = st.columns(5, gap="small")

        for offset, (col, game) in enumerate(
            zip(columns, row_games)
        ):
            game_index = start + row_start + offset

            with col:
                _render_collection_card(
                    game,
                    key=f"explorer_game_{current_page}_{game_index}",
                )

    # ==========================================
    # PAGINATION CONTROLS
    # ==========================================

    st.markdown(
        "<div style='height:12px'></div>",
        unsafe_allow_html=True,
    )

    new_page = _render_explorer_pagination(
        current_page,
        total_pages,
    )

    if new_page != current_page:
        st.session_state.explorer_page = new_page
        st.rerun()
