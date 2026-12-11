
import streamlit as st

from src.data_loader import load_data
from dashboard.layout import apply_retro_style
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
# HORIZONTAL NAVIGATION
# =====================================

pages = [
    st.Page(
        overview_page,
        title="Overview",
        icon=":material/dashboard:",
        url_path="overview",
        default=True,
    ),

    st.Page(
        sorting_searching_page,
        title="Sorting & Searching",
        icon=":material/manage_search:",
        url_path="sorting-searching",
    ),

    st.Page(
        tree_explorer_page,
        title="Tree Explorer",
        icon=":material/account_tree:",
        url_path="tree-explorer",
    ),

    st.Page(
        game_collection_page,
        title="Game Collection",
        icon=":material/sports_esports:",
        url_path="game-collection",
    ),
]

nav = st.navigation(
    pages,
    position="top",
)

nav.run()


# =====================================
# FOOTER
# =====================================

st.markdown(
    f"""
    <div class="pv-footer">
        ✦ PIXELVAULT ✦
        <br>
        {len(df):,} GAME RECORDS · VIDEO GAME SALES DATABASE
        <br>
        INSERT COIN TO EXPLORE
    </div>
    """,
    unsafe_allow_html=True,
)
