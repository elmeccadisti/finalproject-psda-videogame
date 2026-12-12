
import streamlit as st

from dashboard.layout import show_arcade_banner
from src.game_tree import build_game_tree
from src.sorting_sales import quick_sort_sales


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
        format_func=lambda name: f"{name} ({tree.find(*path, name).count:,})",
        placeholder=f"Pilih {label}",
        disabled=disabled,
        key=key,
    )


def show_tree_explorer(df):

    # ==========================================
    # ARCADE BANNER
    # ==========================================

    show_arcade_banner(
        active_page="tree_explorer",
        subtitle=f"Arsip penjualan video game dari {len(df):,} judul.",
    )

    # ==========================================
    # MEMBANGUN GAME TREE
    # ==========================================

    tree = _get_tree(df)

    # ==========================================
    # FILTER HIERARKIS
    # GENRE → PLATFORM → PUBLISHER
    # ==========================================

    col_genre, col_platform, col_publisher = st.columns(3)

    with col_genre:
        genre = _pick(
            tree,
            "Genre",
            (),
            key="tree_genre",
        )

    # Key memuat pilihan induk, jadi pilihan anak
    # otomatis kosong lagi ketika induknya diganti.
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

    st.markdown(
        "**Jalur:** " + " → ".join(["Semua Game", *path])
    )

    # ==========================================
    # HASIL PENELUSURAN TREE
    # ==========================================

    if not path:
        st.info(
            "Pilih Genre terlebih dahulu untuk mulai menelusuri tree."
        )
        return

    result = quick_sort_sales(
        df.iloc[tree.collect_rows(*path)]
    )

    st.write(
        f"Ditemukan **{len(result):,} game records**, "
        "diurutkan dari Global Sales tertinggi."
    )

    st.dataframe(
        result,
        hide_index=True,
    )
