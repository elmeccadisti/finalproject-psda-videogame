
import streamlit as st
import pandas as pd
import plotly.express as px

from dashboard.layout import show_page_header
from dashboard.game_collection import show_top_100_collection
from src.sorting_sales import benchmark_quick_sort_sales


# =========================================================
# PIXELVAULT COLOR PALETTE
# =========================================================

BG = "#08080D"
CARD = "#111326"
BORDER = "#39366B"

BLUE = "#526FFF"
PURPLE = "#A34CFF"
CYAN = "#48E6E6"
PINK = "#FF5CA8"
YELLOW = "#FFD84D"

TEXT = "#F5F3FF"
MUTED = "#AAA9C5"


# =========================================================
# OVERVIEW STYLE
# =========================================================

def _apply_overview_style():
    st.markdown(
        """
        <style>
        .pv-overview-section {
            margin-top: 8px;
            margin-bottom: 12px;
        }

        .pv-overview-kicker {
            color: #48E6E6;
            font-family: 'Press Start 2P', monospace;
            font-size: 0.58rem;
            line-height: 1.9;
            margin-bottom: 6px;
            text-shadow: 2px 2px 0 #25205c;
        }

        .pv-overview-caption {
            color: #AAA9C5;
            font-family: 'VT323', monospace;
            font-size: 1.05rem;
            margin-bottom: 10px;
        }

        .pv-overview-divider {
            border-top: 2px dashed #45416e;
            margin: 20px 0;
        }

        .pv-overview-panel {
            background: #111326;
            border: 1px solid #39366B;
            border-radius: 4px;
            padding: 10px 12px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# =========================================================
# HTML COMPONENTS
# =========================================================

def _metric_card(label, value, description="", icon="", primary=False):
    card_class = "pv-stat-card primary" if primary else "pv-stat-card"

    st.markdown(
        f"""
        <div class="{card_class}">
            <span class="pv-stat-icon">{icon}</span>
            <div class="pv-stat-label">{label}</div>
            <div class="pv-stat-value">{value}</div>
            <div class="pv-stat-description">{description}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _section_heading(title, description=""):
    st.markdown(
        f"""
        <div class="pv-overview-section">
            <div class="pv-overview-kicker">{title}</div>
            <div class="pv-overview-caption">{description}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _pixel_divider():
    st.markdown(
        '<div class="pv-overview-divider"></div>',
        unsafe_allow_html=True,
    )


# =========================================================
# PLOTLY STYLE
# =========================================================

def _style_chart(fig, height=360):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="VT323, monospace",
            color=TEXT,
            size=18,
        ),
        margin=dict(
            l=10,
            r=35,
            t=15,
            b=10,
        ),
        legend=dict(
            font=dict(
                family="VT323, monospace",
                color=TEXT,
                size=18,
            ),
            bgcolor="rgba(0,0,0,0)",
        ),
        hoverlabel=dict(
            bgcolor="#17132D",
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
        gridcolor="rgba(130, 130, 180, 0.15)",
        zeroline=False,
        linecolor=BORDER,
        tickfont=dict(
            family="VT323, monospace",
            color=MUTED,
            size=17,
        ),
        title_font=dict(
            family="VT323, monospace",
            color=MUTED,
            size=19,
        ),
    )

    fig.update_yaxes(
        showgrid=False,
        zeroline=False,
        linecolor=BORDER,
        tickfont=dict(
            family="VT323, monospace",
            color=TEXT,
            size=18,
        ),
        title_font=dict(
            family="VT323, monospace",
            color=MUTED,
            size=19,
        ),
    )

    return fig


# =========================================================
# OVERVIEW PAGE
# =========================================================

def show_overview(df):

    _apply_overview_style()

    # -----------------------------------------------------
    # 1. HEADER
    # -----------------------------------------------------

    show_page_header(
        "PIXELVAULT",
        "Arsip penjualan video game dari berbagai generasi. "
        "Jelajahi data, genre, dan pasar video game dunia.",
    )

    # -----------------------------------------------------
    # 2. KPI CARDS
    # -----------------------------------------------------

    total_records = len(df)
    total_sales = df["Global_Sales"].sum()
    total_genres = df["Genre"].nunique()

    sales_text = f"{total_sales:,.2f} M"

    left_column, right_column = st.columns(
        [2, 1],
        gap="medium",
    )

    with left_column:

        _metric_card(
            label="GLOBAL SALES",
            value=sales_text,
            description="Total penjualan semua platform dalam jutaan unit.",
            icon="🪙",
            primary=True,
        )

    with right_column:

        _metric_card(
            label="GAME RECORDS",
            value=f"{total_records:,}",
            description="Total data game",
            icon="🎮",
        )

        st.markdown(
            "<div style='height: 10px'></div>",
            unsafe_allow_html=True,
        )

        _metric_card(
            label="GENRES",
            value=f"{total_genres:,}",
            description="Genre yang tersedia",
            icon="💎",
        )

    _pixel_divider()

    # -----------------------------------------------------
    # 3. TOP 10 BEST-SELLING GAMES
    # -----------------------------------------------------

    _section_heading(
        "🏆 TOP 10 BEST-SELLING GAMES",
        "Peringkat game berdasarkan total penjualan global.",
    )

    sorted_games, _ = benchmark_quick_sort_sales(df)

    top_10 = sorted_games.head(10).copy()

    fig_top10 = px.bar(
        top_10.sort_values(
            "Global_Sales",
            ascending=True,
        ),
        x="Global_Sales",
        y="Name",
        orientation="h",
        text="Global_Sales",
        color="Global_Sales",
        color_continuous_scale=[
            "#8B70C9",
            "#526FFF",
            "#FFD84D",
        ],
    )

    fig_top10.update_traces(
        texttemplate="%{text:.2f}",
        textposition="outside",
        cliponaxis=False,
        marker_line_width=0,
        textfont=dict(
            family="VT323, monospace",
            color=TEXT,
            size=18,
        ),
        hoverlabel=dict(
            font=dict(
                family="VT323, monospace",
                size=18,
                color=TEXT,
            ),
        ),
    )

    fig_top10.update_layout(
        coloraxis_showscale=False,
        yaxis=dict(
            categoryorder="total ascending",
            title=None,
            tickfont=dict(
                family="VT323, monospace",
                color=TEXT,
                size=18,
            ),
        ),
        xaxis=dict(
            title="Global Sales (Million Units)",
            tickfont=dict(
                family="VT323, monospace",
                color=MUTED,
                size=17,
            ),
            title_font=dict(
                family="VT323, monospace",
                color=MUTED,
                size=19,
            ),
        ),
    )

    fig_top10 = _style_chart(
        fig_top10,
        height=390,
    )

    with st.container(border=True):

        st.plotly_chart(
            fig_top10,
            use_container_width=True,
            config={"displayModeBar": False},
        )

    _pixel_divider()

    # -----------------------------------------------------
    # 4. GAME BREAKDOWN DAN REGIONAL PERFORMANCE
    # -----------------------------------------------------

    genre_column, region_column = st.columns(
        2,
        gap="medium",
    )

    # -----------------------------------------------------
    # 4A. SALES BY GENRE
    # -----------------------------------------------------

    with genre_column:

        _section_heading(
            "💠 GAME BREAKDOWN",
            "Total penjualan berdasarkan genre game.",
        )

        genre_sales = (
            df.groupby(
                "Genre",
                as_index=False,
            )["Global_Sales"]
            .sum()
        )

        sorted_genres, _ = benchmark_quick_sort_sales(
            genre_sales
        )

        fig_genre = px.bar(
            sorted_genres.sort_values(
                "Global_Sales",
                ascending=True,
            ),
            x="Global_Sales",
            y="Genre",
            orientation="h",
            text="Global_Sales",
            color="Genre",
            color_discrete_sequence=[
                YELLOW,
                BLUE,
                PURPLE,
                PINK,
                CYAN,
            ],
        )

        fig_genre.update_traces(
            texttemplate="%{text:.1f}",
            textposition="outside",
            cliponaxis=False,
            marker_line_width=0,
            textfont=dict(
                family="VT323, monospace",
                color=TEXT,
                size=18,
            ),
        )

        fig_genre.update_layout(
            showlegend=False,
            xaxis_title="Global Sales (Million Units)",
            yaxis_title=None,
        )

        fig_genre = _style_chart(
            fig_genre,
            height=350,
        )

        with st.container(border=True):

            st.plotly_chart(
                fig_genre,
                use_container_width=True,
                config={"displayModeBar": False},
            )

    # -----------------------------------------------------
    # 4B. REGIONAL PERFORMANCE
    # -----------------------------------------------------

    with region_column:

        _section_heading(
            "🌐 REGIONAL PERFORMANCE",
            "Perbandingan penjualan berdasarkan wilayah.",
        )

        regional_sales = {
            "North America": df["NA_Sales"].sum(),
            "Europe": df["EU_Sales"].sum(),
            "Japan": df["JP_Sales"].sum(),
            "Other": df["Other_Sales"].sum(),
        }

        region_df = pd.DataFrame(
            list(regional_sales.items()),
            columns=["Region", "Sales"],
        )

        fig_region = px.pie(
            region_df,
            names="Region",
            values="Sales",
            hole=0.58,
            color="Region",
            color_discrete_map={
                "North America": BLUE,
                "Europe": PINK,
                "Japan": CYAN,
                "Other": YELLOW,
            },
        )

        fig_region.update_traces(
            textposition="inside",
            textinfo="percent",
            marker=dict(
                line=dict(
                    color=BG,
                    width=3,
                )
            ),
            textfont=dict(
                family="VT323, monospace",
                color=TEXT,
                size=18,
            ),
        )

        fig_region = _style_chart(
            fig_region,
            height=350,
        )

        with st.container(border=True):

            st.plotly_chart(
                fig_region,
                use_container_width=True,
                config={"displayModeBar": False},
            )

    _pixel_divider()

    # -----------------------------------------------------
    # 5. GAME COLLECTION
    # -----------------------------------------------------

    _section_heading(
        "🎮 GAME COLLECTION",
        "Jelajahi game populer berdasarkan penjualan global.",
    )

    show_top_100_collection(df)
