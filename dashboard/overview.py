import streamlit as st
import plotly.express as px
import pandas as pd
from pathlib import Path

from dashboard.layout import show_page_header
from src.sorting_sales import quick_sort_sales


def show_overview(df):
    # =========================
    # RETRO ARCADE STYLE
    # =========================
    st.markdown("""
        <style>
        .main {
            background-color: #101020;
        }

        .stat-card {
            background: linear-gradient(145deg, #202044, #15152D);
            border: 2px solid #00F5FF;
            border-radius: 14px;
            padding: 25px 15px;
            text-align: center;
            box-shadow: 0 0 12px rgba(0, 245, 255, 0.25),
                        4px 4px 0px #FF2E97;
            transition: 0.3s ease;
            min-height: 150px;
        }

        .stat-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 0 20px rgba(0, 245, 255, 0.5),
                        5px 5px 0px #FF2E97;
        }

        .stat-icon {
            font-size: 28px;
            margin-bottom: 10px;
            filter: drop-shadow(2px 2px #F72585);
        }

        .stat-label {
            color: #00F5FF;
            font-size: 13px;
            font-weight: bold;
            letter-spacing: 2px;
            margin-bottom: 12px;
        }

        .stat-value {
            color: #FFE66D;
            font-size: 30px;
            font-weight: 900;
            font-family: monospace;
            text-shadow: 2px 2px #FF2E97;
        }
        </style>
    """, unsafe_allow_html=True)

    # =========================
    # HEADER
    # =========================
    show_page_header(
        "🎮 PIXELVAULT",
        "Your ultimate video game sales archive."
    )

    st.write("")
    st.divider()

    # =========================
    # DATA PREPARATION
    # =========================
    total_games = len(df)
    total_sales = df["Global_Sales"].sum()
    total_genres = df["Genre"].nunique()

    # =========================
    # STATISTICS
    # =========================
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon">🕹️</div>
                <div class="stat-label">TOTAL GAMES</div>
                <div class="stat-value">{total_games:,}</div>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon">💰</div>
                <div class="stat-label">GLOBAL SALES</div>
                <div class="stat-value">{total_sales:,.2f} M</div>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon">🎮</div>
                <div class="stat-label">TOTAL GENRES</div>
                <div class="stat-value">{total_genres}</div>
            </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.divider()

    # =========================
    # TOP 10 GAMES
    # Uses Orang 2's manual Quick Sort
    # =========================
    st.subheader("🏆 TOP 10 BEST SELLING GAMES")

    top_games = quick_sort_sales(df).head(10).copy()

    fig_top = px.bar(
        top_games,
        x="Global_Sales",
        y="Name",
        orientation="h",
        color="Global_Sales",
        color_continuous_scale=[
            "#7B2CBF",
            "#F72585",
            "#00F5D4"
        ],
        labels={
            "Global_Sales": "Global Sales (Million)",
            "Name": "Game Title"
        }
    )

    fig_top.update_traces(
        marker_line_color="#00F5FF",
        marker_line_width=1.5,
        texttemplate="%{x:.2f} M",
        textposition="outside",
        textfont=dict(color="#FFE66D", size=11),
        hovertemplate=(
            "<b>%{y}</b><br>"
            "Global Sales: %{x:.2f} Million"
            "<extra></extra>"
        )
    )

    fig_top.update_layout(
        template="plotly_dark",
        yaxis=dict(
            categoryorder="total ascending",
            title="",
            tickfont=dict(color="#00F5FF", size=11)
        ),
        xaxis=dict(
            title="GLOBAL SALES (MILLION)",
            title_font=dict(color="#FFE66D"),
            tickfont=dict(color="#00F5FF"),
            gridcolor="#303050",
            zerolinecolor="#00F5FF"
        ),
        height=500,
        coloraxis_showscale=False,
        plot_bgcolor="#15152D",
        paper_bgcolor="#101020",
        font=dict(family="monospace", color="#F5F5F5"),
        margin=dict(l=20, r=80, t=30, b=40)
    )

    st.plotly_chart(fig_top, use_container_width=True)

    st.divider()

    # =========================
    # SALES BY GENRE
    # Uses the same manual Quick Sort on aggregated sales
    # =========================
    st.subheader("🎮 GLOBAL SALES BY GENRE")

    genre_sales = (
        df.groupby("Genre", as_index=False)["Global_Sales"]
        .sum()
    )
    genre_sales = quick_sort_sales(genre_sales)

    fig_genre = px.bar(
        genre_sales,
        x="Genre",
        y="Global_Sales",
        color="Global_Sales",
        color_continuous_scale=[
            "#7B2CBF",
            "#F72585",
            "#00F5D4"
        ],
        labels={
            "Global_Sales": "Global Sales (Million)"
        }
    )

    fig_genre.update_traces(
        marker_line_color="#00F5FF",
        marker_line_width=1.5,
        texttemplate="%{y:.2f} M",
        textposition="outside",
        textfont=dict(color="#FFE66D", size=11),
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Global Sales: %{y:.2f} Million"
            "<extra></extra>"
        )
    )

    fig_genre.update_layout(
        template="plotly_dark",
        height=450,
        coloraxis_showscale=False,
        plot_bgcolor="#15152D",
        paper_bgcolor="#101020",
        font=dict(family="monospace", color="#F5F5F5"),
        xaxis=dict(
            title="GAME GENRE",
            title_font=dict(color="#FFE66D"),
            tickfont=dict(color="#00F5FF"),
            tickangle=-30
        ),
        yaxis=dict(
            title="GLOBAL SALES (MILLION)",
            title_font=dict(color="#FFE66D"),
            tickfont=dict(color="#00F5FF"),
            gridcolor="#303050"
        ),
        margin=dict(l=20, r=30, t=30, b=80)
    )

    st.plotly_chart(fig_genre, use_container_width=True)

    st.divider()

    # =========================
    # SALES BY REGION
    # =========================
    st.subheader("🌍 VIDEO GAME SALES BY REGION")

    region_sales = pd.DataFrame({
        "Region": [
            "North America",
            "Europe",
            "Japan",
            "Other"
        ],
        "Sales": [
            df["NA_Sales"].sum(),
            df["EU_Sales"].sum(),
            df["JP_Sales"].sum(),
            df["Other_Sales"].sum()
        ]
    })

    fig_region = px.pie(
        region_sales,
        names="Region",
        values="Sales",
        hole=0.55,
        color_discrete_sequence=[
            "#F72585",
            "#7B2CBF",
            "#00F5D4",
            "#F9C80E"
        ]
    )

    fig_region.update_traces(
        textposition="inside",
        textinfo="percent",
        insidetextfont=dict(
            color="#FFFFFF",
            size=13,
            family="monospace"
        ),
        marker=dict(
            line=dict(color="#101020", width=3)
        ),
        hovertemplate=(
            "<b>%{label}</b><br>"
            "Sales: %{value:.2f} Million<br>"
            "Percentage: %{percent}"
            "<extra></extra>"
        )
    )

    fig_region.update_layout(
        template="plotly_dark",
        height=430,
        paper_bgcolor="#101020",
        font=dict(family="monospace", color="#F5F5F5"),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.15,
            xanchor="center",
            x=0.5,
            font=dict(color="#00F5FF", size=12)
        ),
        margin=dict(l=30, r=30, t=30, b=70)
    )

    st.plotly_chart(fig_region, use_container_width=True)

    # =========================
    # GAME COLLECTION
    # Local cover test; no API request or automatic sorting
    # =========================
    st.divider()
    st.subheader("🎮 GAME COLLECTION")
    st.caption("Explore selected games from the PIXELVAULT archive.")

    project_root = Path(__file__).resolve().parent.parent
    cover_folder = project_root / "assets" / "game_covers"

    cover_file = cover_folder / (
        "Wii Sports [Nintendo Wii] - box art 760x1080 - box scan, Australia.png"
    )

    if cover_file.exists():
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            with st.container(border=True):
                st.image(str(cover_file), use_container_width=True)
                st.markdown("**Wii Sports**")
                st.caption("Nintendo Wii")
    else:
        st.info(
            "Cover Wii Sports belum ditemukan. "
            "Periksa nama file di folder assets/game_covers."
        )
