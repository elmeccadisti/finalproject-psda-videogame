import streamlit as st
import pandas as pd
import plotly.express as px

from dashboard.layout import show_arcade_banner
from dashboard.game_collection import show_top_100_collection
from src.sorting_sales import benchmark_quick_sort_sales


# =========================================================
# PIXELVAULT COLOR PALETTE
# =========================================================

BG = "#080914"
CARD = "#11152E"
BORDER = "#38499E"

BLUE = "#4B6BFF"
BLUE_LIGHT = "#7A95FF"
PURPLE = "#A34CFF"
CYAN = "#48E6E6"
PINK = "#FF5CA8"
YELLOW = "#FFD84D"

TEXT = "#F5F3FF"
MUTED = "#9DA4C9"


# =========================================================
# HTML COMPONENTS
# =========================================================

def _metric_card(label, value, description="", icon="", primary=False):
    card_class = "pv-stat-card primary" if primary else "pv-stat-card"
    icon_html = f"{icon} " if icon else ""

    html = (
        f'<div class="{card_class}">'
        f'<div class="pv-stat-label">{icon_html}{label}</div>'
        f'<div class="pv-stat-value">{value}</div>'
        f'<div class="pv-stat-description">{description}</div>'
        '</div>'
    )
    st.markdown(html, unsafe_allow_html=True)


def _section_heading(title, description=""):
    html = (
        '<div style="margin-top: 6px; margin-bottom: 10px;">'
        f'<div class="pv-section-title">{title}</div>'
        f'<div class="pv-section-description">{description}</div>'
        '</div>'
    )
    st.markdown(html, unsafe_allow_html=True)


def _pixel_divider():
    st.markdown('<div class="pv-pixel-divider"></div>', unsafe_allow_html=True)


# =========================================================
# PLOTLY STYLE
# =========================================================

def _style_chart(fig, height=340):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="VT323, monospace",
            color=TEXT,
            size=18,
        ),
        margin=dict(l=10, r=30, t=12, b=10),
        legend=dict(
            font=dict(
                family="VT323, monospace",
                color=TEXT,
                size=18,
            ),
            bgcolor="rgba(0,0,0,0)",
        ),
        hoverlabel=dict(
            bgcolor="#14193B",
            bordercolor=BLUE,
            font=dict(
                family="VT323, monospace",
                color=TEXT,
                size=18,
            ),
        ),
    )

    fig.update_xaxes(
        showgrid=True,
        gridcolor="rgba(122, 149, 255, 0.12)",
        zeroline=False,
        linecolor=BORDER,
        tickfont=dict(family="VT323, monospace", color=MUTED, size=17),
        title_font=dict(family="VT323, monospace", color=MUTED, size=18),
    )

    fig.update_yaxes(
        showgrid=False,
        zeroline=False,
        linecolor=BORDER,
        tickfont=dict(family="VT323, monospace", color=TEXT, size=18),
        title_font=dict(family="VT323, monospace", color=MUTED, size=18),
    )

    return fig


# =========================================================
# OVERVIEW PAGE
# =========================================================

def show_overview(df):

    total_records = len(df)
    total_sales = df["Global_Sales"].sum()
    total_genres = df["Genre"].nunique()

    # -----------------------------------------------------
    # 1. ARCADE BANNER + STACKED CLICKABLE MENU
    # -----------------------------------------------------

    show_arcade_banner(
        active_page="overview",
        subtitle=f"Arsip penjualan video game dari {total_records:,} judul.",
    )

    # -----------------------------------------------------
    # 2. KPI CARDS (TENGAH LEBIH BESAR & MENONJOL)
    # -----------------------------------------------------

    sales_text = f"{total_sales:,.2f} M"

    col_left, col_center, col_right = st.columns(
        [1, 1.65, 1],
        gap="medium",
        vertical_alignment="center",
    )

    with col_left:
        _metric_card(
            label="GAME RECORDS",
            value=f"{total_records:,}",
            description="Total judul tercatat",
        )

    with col_center:
        _metric_card(
            label="GLOBAL SALES",
            value=sales_text,
            description="Total semua platform dan wilayah.",
            icon="🪙",
            primary=True,
        )

    with col_right:
        _metric_card(
            label="GENRES",
            value=f"{total_genres:,}",
            description="Kategori genre game",
        )

    # -----------------------------------------------------
    # 3. TOP 10 BEST-SELLING GAMES (CAROUSEL KARTU SAMPUL)
    # -----------------------------------------------------

    show_top_100_collection(df)

    _pixel_divider()

    # -----------------------------------------------------
    # 4. GAME BREAKDOWN & REGIONAL PERFORMANCE
    # -----------------------------------------------------

    _section_heading(
        "💎 GAME BREAKDOWN",
        "Ringkasan performa penjualan berdasarkan genre dan wilayah.",
    )

    genre_column, region_column = st.columns(2, gap="medium")

    # -----------------------------------------------------
    # 4A. SALES BY GENRE (TERBESAR KE TERKECIL)
    # -----------------------------------------------------

    with genre_column:
        with st.container(border=True):
            genre_sales = (
                df.groupby("Genre", as_index=False)["Global_Sales"]
                .sum()
            )
            sorted_genres, _ = benchmark_quick_sort_sales(genre_sales)
            top_genres = sorted_genres.head(5).copy()

            top_name = top_genres.iloc[0]["Genre"]
            top_share = (top_genres.iloc[0]["Global_Sales"] / total_sales) * 100

            header_genre_html = (
                f'<div style="font-size:1.35rem; font-weight:bold; color:{TEXT};">'
                'Sales by genre'
                '</div>'
                f'<div style="font-size:1.05rem; color:{MUTED}; margin-bottom:6px;">'
                f'{top_name} memimpin dengan {top_share:.1f}% dari total penjualan global.'
                '</div>'
            )
            st.markdown(header_genre_html, unsafe_allow_html=True)

            fig_genre = px.bar(
                top_genres,
                x="Global_Sales",
                y="Genre",
                orientation="h",
                text="Global_Sales",
                color="Genre",
                color_discrete_sequence=[
                    YELLOW,
                    BLUE,
                    BLUE_LIGHT,
                    PURPLE,
                    PINK,
                ],
            )

            fig_genre.update_traces(
                texttemplate="%{text:,.0f}",
                textposition="outside",
                cliponaxis=False,
                marker_line_width=0,
                textfont=dict(family="VT323, monospace", color=TEXT, size=18),
            )

            fig_genre.update_layout(
                showlegend=False,
                xaxis_title=None,
                yaxis_title=None,
                yaxis=dict(
                    categoryorder="array",
                    categoryarray=top_genres["Genre"].tolist()[::-1],
                ),
            )

            fig_genre = _style_chart(fig_genre, height=290)

            st.plotly_chart(
                fig_genre,
                use_container_width=True,
                config={"displayModeBar": False},
            )

    # -----------------------------------------------------
    # 4B. REGIONAL PERFORMANCE
    # -----------------------------------------------------

    with region_column:
        with st.container(border=True):
            regional_sales = {
                "Amerika Utara": df["NA_Sales"].sum(),
                "Eropa": df["EU_Sales"].sum(),
                "Jepang": df["JP_Sales"].sum(),
                "Lainnya": df["Other_Sales"].sum(),
            }

            region_df = pd.DataFrame(
                list(regional_sales.items()),
                columns=["Region", "Sales"],
            )

            na_share = (regional_sales["Amerika Utara"] / total_sales) * 100

            header_region_html = (
                f'<div style="font-size:1.35rem; font-weight:bold; color:{TEXT};">'
                'Regional performance'
                '</div>'
                f'<div style="font-size:1.05rem; color:{MUTED}; margin-bottom:6px;">'
                f'Amerika Utara menyumbang {na_share:.1f}% dari total penjualan.'
                '</div>'
            )
            st.markdown(header_region_html, unsafe_allow_html=True)

            fig_region = px.pie(
                region_df,
                names="Region",
                values="Sales",
                hole=0.6,
                color="Region",
                color_discrete_map={
                    "Amerika Utara": BLUE,
                    "Eropa": CYAN,
                    "Jepang": PINK,
                    "Lainnya": PURPLE,
                },
            )

            fig_region.update_traces(
                textposition="inside",
                textinfo="percent",
                marker=dict(line=dict(color=CARD, width=3)),
                textfont=dict(family="VT323, monospace", color=TEXT, size=17),
            )

            fig_region = _style_chart(fig_region, height=290)

            st.plotly_chart(
                fig_region,
                use_container_width=True,
                config={"displayModeBar": False},
            )
