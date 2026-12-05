
import streamlit as st
import pandas as pd

from dashboard.layout import apply_retro_style
from dashboard.overview import show_overview
from dashboard.sorting_searching import show_sorting_searching

st.set_page_config(
    page_title="PixelVault | Video Game Sales",
    page_icon="🎮",
    layout="wide"
)

apply_retro_style()

# Load dataset
@st.cache_data
def load_dataset():
    return pd.read_csv("data/vgsales.csv")

df = load_dataset()

# Navigation
page = st.sidebar.radio(
    "🎮 NAVIGATION",
    ["Overview", "Sorting & Searching"]
)

if page == "Overview":
    show_overview(df)
elif page == "Sorting & Searching":
    show_sorting_searching(df)
