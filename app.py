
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
# HIDE OLD STREAMLIT NAVIGATION
# =====================================

st.markdown(
    """
    <style>
    [data-testid="stNavigation"] {
        display: none !important;
    }

    [data-testid="stSidebarNav"] {
        display: none !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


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
# CUSTOM HORIZONTAL NAVIGATION
# =====================================

st.markdown(
    """
    <div style="
        color: #48e6e6;
        font-family: 'Press Start 2P', monospace;
        font-size: 0.55rem;
        margin-bottom: 12px;
    ">
        PIXELVAULT MENU
    </div>
    """,
    unsafe_allow_html=True,
)

selected_page = st.segmented_control(
    "Navigasi halaman",
    options=[
        "Overview",
        "Sorting & Searching",
        "Tree Explorer",
        "Game Collection",
    ],
    default="Overview",
    selection_mode="single",
    label_visibility="collapsed",
    width="stretch",
    key="pixelvault_navigation",
)


# =====================================
# PAGE CONTENT
# =====================================

if selected_page == "Overview":
    show_overview(df)

elif selected_page == "Sorting & Searching":
    show_sorting_searching(df)

elif selected_page == "Tree Explorer":
    show_tree_explorer(df)

elif selected_page == "Game Collection":
    show_game_collection(df)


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
