import streamlit as st
import plotly.express as px
import pandas as pd
from pathlib import Path

from dashboard.layout import show_page_header
from src.sorting_sales import quick_sort_sales


# Palet visual PIXELVAULT
BG = "#111827"
CARD = "#1E293B"
BORDER = "#334155"
BLUE = "#38BDF8"
PINK = "#F472B6"
YELLOW = "#FBBF24"
TEXT = "#F1F5F9"
MUTED = "#94A3B8"


def _apply_overview_style():
    """Style khusus komponen Overview; mengikuti palet di dashboard/layout.py."""
    st.markdown(
        """
        <style>
        .pv-stat-card {
            background: linear-gradient(145deg, #1E293B, #172338);
            border: 1px solid #334155;
            border-top: 3px solid #38BDF8;
            border-radius: 13px;
            padding: 20px 20px 18px 20px;
            min-height: 132px;
        }
        .pv-stat-label {
            color: #94A3B8;
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 1.3px;
            margin-bottom: 12px;
        }
        .pv-stat-value {
            color: #F1F5F9;
            font-size: clamp(23px, 2.2vw, 31px);
            font-weight: 750;
            line-height: 1.2;
            overflow-wrap: anywhere;
        }
        .pv-stat-icon {
            font-size: 20px;
            margin-bottom: 9px;
        }
        .pv-section-kicker {
            color: #38BDF8;
            font-family: monospace;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 2px;
            margin-bottom: 4px;
        }
        .pv-chart-panel {
            background: #1E293B;
            border: 1px solid #334155;
            border-radius: 13px;
            padding: 12px 12px 4px 12px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _style_chart(fig, height=420):
    """Terapkan styling Plotly yang konsisten pada semua grafik."""
    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Arial, sans-serif", color=TEXT, size=12),
        margin=dict(l=18, r=24, t=24, b=42),
        coloraxis_showscale=False,
        hoverlabel=dict(
            bgcolor=CARD,
            bordercolor=BORDER,
            font=dict(color=TEXT, family="Arial, sans-serif"),
        ),
    )
    return fig


def show_overview(df):
    _apply_overview_style()

    show_page_header(
        "PIXELVAULT",
        "Video game sales archive · Explore the history of gaming sales.",
    )

    # =========================
    # DATA PREPARATION
    # =========================
    total_games = len(df)
    total_sales = pd.to_numeric(df["Global_Sales"], errors="coerce").sum()
    total_genres = df["Genre"].nunique()

    # =========================
    # KEY METRICS
    # =========================
    st.markdown('<div class="pv-section-kicker">DATABASE SNAPSHOT</div>', unsafe_allow_html=True)
    st.subheader("At a glance")

    metric_columns = st.columns(3, gap="medium")
    metrics = [
        ("🕹️", "TOTAL GAME RECORDS", f"{total_games:,}"),
        ("🌐", "GLOBAL SALES", f"{total_sales:,.2f} M"),
        ("🎯", "GAME GENRES", f"{total_genres:,}"),
    ]

    for column, (icon, label, value) in zip(metric_columns, metrics):
        with column:
            st.markdown(
                f"""
                <div class="pv-stat-card">
                    <div class="pv-stat-icon">{icon}</div>
                    <div class="pv-stat-label">{label}</div>
                    <div class="pv-stat-value">{value}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.write("")

    # =========================
    # TOP 10 BEST-SELLING GAMES
    # Uses Orang 2's manual Quick Sort
    # =========================
    st.markdown('<div class="pv-section-kicker">BEST SELLERS</div>', unsafe_allow_html=True)
    st.subheader("Top 10 best-selling games")
    st.caption("Game dengan Global Sales tertinggi di seluruh dataset.")

    top_games = quick_sort_sales(df).head(10).copy()

    fig_top = px.bar(
        top_games,
        x="Global_Sales",
        y="Name",
        orientation="h",
        color="Global_Sales",
        color_continuous_scale=[BLUE, PINK],
        labels={
            "Global_Sales": "Global sales (million)",
            "Name": "Game title",
        },
        hover_data={"Platform": True, "Year": True, "Global_Sales": ":.2f"},
    )
    fig_top.update_traces(
        marker_line_width=0,
        texttemplate="%{x:.2f} M",
        textposition="outside",
        textfont=dict(color=TEXT, size=11),
        cliponaxis=False,
        hovertemplate=(
            "<b>%{y}</b><br>"
            "Global sales: %{x:.2f} million"
            "<extra></extra>"
        ),
    )
    fig_top.update_layout(
        yaxis=dict(
            categoryorder="total ascending",
            title="",
            tickfont=dict(color=TEXT, size=11),
        ),
        xaxis=dict(
            title="GLOBAL SALES (MILLION)",
            title_font=dict(color=MUTED, size=10),
            tickfont=dict(color=MUTED),
            gridcolor="#293548",
            zeroline=False,
        ),
        margin=dict(l=12, r=70, t=18, b=42),
    )
    st.plotly_chart(fig_top, use_container_width=True)

    st.write("")

    # =========================
    # GENRE + REGION ANALYSIS
    # =========================
    genre_column, region_column = st.columns([1.25, 1], gap="large")

    with genre_column:
        st.markdown('<div class="pv-section-kicker">GENRE BREAKDOWN</div>', unsafe_allow_html=True)
        st.subheader("Sales by genre")
        st.caption("Total Global Sales untuk setiap genre.")

        genre_sales = (
            df.groupby("Genre", as_index=False)["Global_Sales"]
            .sum()
        )
        # Tetap memakai Quick Sort manual milik anggota tim.
        genre_sales = quick_sort_sales(genre_sales)

        fig_genre = px.bar(
            genre_sales,
            x="Global_Sales",
            y="Genre",
            orientation="h",
            color="Global_Sales",
            color_continuous_scale=[BLUE, PINK],
            labels={"Global_Sales": "Sales (million)", "Genre": "Genre"},
            text="Global_Sales",
        )
        fig_genre.update_traces(
            marker_line_width=0,
            texttemplate="%{x:.1f} M",
            textposition="outside",
            textfont=dict(color=TEXT, size=10),
            cliponaxis=False,
            hovertemplate="<b>%{y}</b><br>Sales: %{x:.2f} million<extra></extra>",
        )
        fig_genre.update_layout(
            yaxis=dict(
                title="",
                categoryorder="total ascending",
                tickfont=dict(color=TEXT, size=10),
            ),
            xaxis=dict(
                title="GLOBAL SALES (MILLION)",
                title_font=dict(color=MUTED, size=9),
                tickfont=dict(color=MUTED, size=9),
                gridcolor="#293548",
                zeroline=False,
            ),
            margin=dict(l=8, r=55, t=18, b=40),
            height=430,
        )
        st.plotly_chart(fig_genre, use_container_width=True)

    with region_column:
        st.markdown('<div class="pv-section-kicker">REGIONAL PERFORMANCE</div>', unsafe_allow_html=True)
        st.subheader("Sales by region")
        st.caption("Kontribusi penjualan dari setiap wilayah.")

        region_sales = pd.DataFrame(
            {
                "Region": ["North America", "Europe", "Japan", "Other"],
                "Sales": [
                    df["NA_Sales"].sum(),
                    df["EU_Sales"].sum(),
                    df["JP_Sales"].sum(),
                    df["Other_Sales"].sum(),
                ],
            }
        )

        fig_region = px.pie(
            region_sales,
            names="Region",
            values="Sales",
            hole=0.62,
            color="Region",
            color_discrete_map={
                "North America": BLUE,
                "Europe": PINK,
                "Japan": YELLOW,
                "Other": "#818CF8",
            },
        )
        fig_region.update_traces(
            textposition="inside",
            textinfo="percent",
            insidetextfont=dict(color=TEXT, size=11),
            marker=dict(line=dict(color=BG, width=3)),
            hovertemplate="<b>%{label}</b><br>Sales: %{value:.2f} million<br>Share: %{percent}<extra></extra>",
        )
        fig_region.update_layout(
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.18,
                xanchor="center",
                x=0.5,
                font=dict(color=MUTED, size=10),
            ),
            margin=dict(l=8, r=8, t=18, b=55),
            height=430,
        )
        st.plotly_chart(fig_region, use_container_width=True)

    # =========================
    # GAME COLLECTION
    # Display game covers from local assets
    # =========================
    st.write("")
    st.markdown(
        '<div class="pv-section-kicker">FROM THE ARCHIVE</div>',
        unsafe_allow_html=True
    )
    st.subheader("Game collection")
    st.caption(
        "Explore game covers from the PIXELVAULT archive."
    )

    # Lokasi folder cover
    project_root = Path(__file__).resolve().parent.parent
    cover_folder = project_root / "assets" / "game_covers"

    if cover_folder.exists():

        # Ambil 12 game terlaris dengan nama unik
        top_games = quick_sort_sales(df)
        top_games = top_games.drop_duplicates(subset=["Name"]).head(12)

        # Ambil semua file gambar di folder cover
        image_extensions = {".png", ".jpg", ".jpeg", ".webp"}
        cover_files = [
           file for file in cover_folder.iterdir()
            if file.is_file() and file.suffix.lower() in image_extensions    
        ]
        st.write("Jumlah cover ditemukan:", len(cover_files))
        st.write("Nama file cover:", [file.name for file in cover_files])

        # Tampilkan cover dalam 4 kolom
        collection_columns = st.columns(4, gap="medium")

        displayed_count = 0

        for _, game in top_games.iterrows():
            game_name = str(game["Name"])

            # Cari cover yang nama filenya diawali nama game
            matching_covers = [
                file for file in cover_files
                if file.stem.lower().startswith(game_name.lower())
            ]

            if matching_covers:
                cover_file = matching_covers[0]

                column = collection_columns[displayed_count % 4]

                with column:
                    st.image(
                        str(cover_file),
                        use_container_width=True
                    )

                    st.markdown(f"**{game_name}**")
                    st.caption(
                        f"{game['Platform']} · "
                        f"{game['Global_Sales']} million sales"
                    )

                displayed_count += 1

        if displayed_count == 0:
            st.info(
                "Belum ada cover yang cocok dengan game di dataset. "
                "Periksa nama file di assets/game_covers."
            )

    else:
        st.warning("Folder assets/game_covers tidak ditemukan.")