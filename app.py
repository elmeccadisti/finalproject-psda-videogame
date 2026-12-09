
import streamlit as st

# Import Data Loader dari Orang 1
from src.data_loader import load_data

# Import halaman dashboard
from dashboard.layout import apply_retro_style
from dashboard.overview import show_overview
from dashboard.sorting_searching import show_sorting_searching


# =====================================
# KONFIGURASI HALAMAN
# =====================================
st.set_page_config(
    page_title="PixelVault | Video Game Sales",
    page_icon="🎮",
    layout="wide"
)


# =====================================
# RETRO STYLE
# =====================================
apply_retro_style()


# =====================================
# LOAD DATASET
# Menggunakan fungsi milik Orang 1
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
    st.error(f"Terjadi kesalahan saat memuat dataset: {e}")
    st.stop()


# =====================================
# INFORMASI DATASET
# =====================================
st.sidebar.markdown("---")
st.sidebar.caption("PIXELVAULT DATA CENTER")
st.sidebar.metric("Total Game Records", f"{len(df):,}")
st.sidebar.markdown("---")


# =====================================
# NAVIGATION
# =====================================
page = st.sidebar.radio(
    "🎮 NAVIGATION",
    ["Overview", "Sorting & Searching"]
)


# =====================================
# MENAMPILKAN HALAMAN
# =====================================
if page == "Overview":

    show_overview(df)

elif page == "Sorting & Searching":

    show_sorting_searching(df)

st.subheader("🎮 Test Game Cover")

st.image(
    "assets/game_covers/Wii Sports [Nintendo Wii] - box art 760x1080 - box scan, Australia.png",
    caption="Wii Sports",
    width=200
)