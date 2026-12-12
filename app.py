
import streamlit as st

from src.data_loader import load_data
from dashboard.layout import apply_retro_style
from dashboard.music_player import render_music_player
from dashboard.game_collection import show_game_collection
from dashboard.overview import show_overview
from dashboard.sorting_searching import show_sorting_searching
from dashboard.tree_explorer import show_tree_explorer


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="PixelVault | Video Game Sales",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="collapsed",
)

apply_retro_style()


# =====================================
# LOAD DATASET
# =====================================

@st.cache_data
def get_dataset():
    return load_data()


try:
    df = get_dataset()

except FileNotFoundError:
    st.error(
        "File vgsales.csv tidak ditemukan. "
        "Pastikan file berada di folder data/."
    )
    st.stop()

except Exception as e:
    st.error(f"Dataset gagal dimuat: {e}")
    st.stop()


# =====================================
# PAGE FUNCTIONS
# =====================================

def overview_page():
    show_overview(df)


def sorting_searching_page():
    show_sorting_searching(df)


def tree_explorer_page():
    show_tree_explorer(df)


def game_collection_page():
    show_game_collection(df)


# =====================================
# PAGE NAVIGATION
# =====================================

pages = [
    st.Page(
        overview_page,
        title="Overview",
        url_path="overview",
        default=True,
    ),
    st.Page(
        game_collection_page,
        title="Game Collection",
        url_path="game-collection",
    ),
    st.Page(
        sorting_searching_page,
        title="Sorting & Searching",
        url_path="sorting-searching",
    ),
    st.Page(
        tree_explorer_page,
        title="Tree Explorer",
        url_path="tree-explorer",
    ),
]

st.session_state["pv_pages"] = {
    "overview": pages[0],
    "game_collection": pages[1],
    "sorting_searching": pages[2],
    "tree_explorer": pages[3],
}

nav = st.navigation(
    pages,
    position="top",
)


# =====================================
# MUSIC PLAYER POSITION
# =====================================

# Menyiapkan tempat pemutar musik.
# Posisi container berada setelah navigasi
# dan sebelum konten halaman.
music_player_slot = st.container()


# =====================================
# RUN SELECTED PAGE
# =====================================

nav.run()


# =====================================
# GLOBAL MUSIC PLAYER
# =====================================

# Mengisi container yang sudah disiapkan.
# Pemutar tetap berada di atas konten halaman.
with music_player_slot:

    st.markdown(
        """
        <div style="
            height: 18px;
            width: 100%;
        "></div>
        """,
        unsafe_allow_html=True,
    )

    render_music_player()

    st.markdown(
        """
        <div style="
            height: 12px;
            width: 100%;
        "></div>
        """,
        unsafe_allow_html=True,
    )


# =====================================
# FOOTER
# =====================================

st.markdown(
    f"""
    <div class="pv-footer">
        <div class="pv-footer-text">
            PIXELVAULT | {len(df):,} game records dari Video Game Sales Dataset.
        </div>
        <div class="pv-footer-hearts">♥ ♥ ♥</div>
    </div>
    """,
    unsafe_allow_html=True,
)
