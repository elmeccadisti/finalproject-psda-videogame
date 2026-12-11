
import streamlit as st
import plotly.express as px
import pandas as pd

from dashboard.game_collection import show_top_100_collection
from dashboard.layout import show_page_header
from src.sorting_sales import quick_sort_sales


# =====================================
# PIXELVAULT COLOR PALETTE
# =====================================

BG = "#1b1422"
CARD = "#261b31"
BORDER = "#59466b"
YELLOW = "#ffd45c"
PURPLE = "#a78bfa"
PINK = "#f472b6"
CYAN = "#67d9ef"
TEXT = "#f7efff"
MUTED = "#b9a9c7"


# =====================================
# OVERVIEW CUSTOM STYLE
# =====================================

def _apply_overview_style():

    st.markdown(
        """
        <style>
        .pv-hero {
            background: linear-gradient(110deg, #30213d, #21172d);
            border: 1px solid #80618e;
            border-radius: 4px;
            padding: 20px 24px;
            position: relative;
            overflow: hidden;
            box-shadow: 4px 4px 0 #100b17;
        }

        .pv-hero-title {
            font-family: 'Press Start 2P', monospace;
            font-size: clamp(14px, 1.7vw, 20px);
            line-height: 1.9;
            color: #fff4dc;
            margin-bottom: 12px;
        }

        .pv-hero-description {
            font-family: 'VT323', monospace;
            font-size: 21px;
            color: #d7c9e2;
            line-height: 1.3;
            max-width: 760px;
        }

        .pv-hero-icons {
            font-size: 27px;
            text-align: right;
            line-height: 2;
        }

        .pv-stat-main {
            background: #2b2035;
            border: 1px solid #ffd45c;
            border-radius: 4px;
            padding: 20px;
            min-height: 142px;
            box-shadow: 3px 3px 0 #100b17;
        }

        .pv-stat-small {
            background: #261b31;
            border: 1px solid #59466b;
            border-radius: 4px;
            padding: 12px 15px;
            min-height: 65px;
            box-shadow: 3px 3px 0 #100b17;
        }

        .pv-stat-label {
            font-family: 'Press Start 2P', monospace;
            color: #c8b5d6;
            font-size: 8px;
            letter-spacing: 1px;
            margin-bottom: 12px;
        }

        .pv-stat-main-value {
            font-family: 'VT323', monospace;
            font-size: clamp(30px, 3vw, 43px);
            color: #ffd45c;
            font-weight: bold;
        }

        .pv-stat-small-value {
            font-family: 'VT323', monospace;
            font-size: 26px;
            color: #ffffff;
        }

        .pv-stat-description {
            color: #b9a9c7;
            font-family: 'VT323', monospace;
            font-size: 17px;
            margin-top: 6px;
        }

        .pv-section-title {
            font-family: 'Press Start 2P', monospace;
            color: #ffd45c;
            font-size: 9px;
            letter-spacing: 1px;
            margin-top: 5px;
            margin-bottom: 8px;
        }

        .pv-section-description {
            color: #b9a9c7;
            font-family: 'VT323', monospace;
            font-size: 18px;
            margin-bottom: 12px;
        }

        .pv-panel {
            background: #261b31;
            border: 1px solid #59466b;
            border-radius: 4px;
            padding: 12px 15px 5px 15px;
            box-shadow: 3px 3px 0 #100b17;
        }

        .pv-pixel-divider {
            border-top: 2px dashed #59466b;
            margin: 22px 0;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# =====================================
# CHART STYLE
# =====================================

def _style_chart(fig, height=400):

    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="VT323, monospace",
            color=TEXT,
            size=17,
        ),
        margin=dict(
            l=15,
            r=35,
            t=20,
            b=40,
        ),
        coloraxis_showscale=False,
        hoverlabel=dict(
            bgcolor=CARD,
            bordercolor=BORDER,
            font=dict(
                color=TEXT,
                family="VT323, monospace",
                size=17,
            ),
        ),
    )

    return fig


# =====================================
# OVERVIEW PAGE
# =====================================

def show_overview(df):

    _apply_overview_style()

    # =====================================
    # HERO HEADER
    # =====================================

    st.markdown(
        """
        <div class="pv-hero">
            <div class="pv-hero-title">
                PIXELVAULT
            </div>
            <div class="pv-hero-description">
                Arsip penjualan video game dari 16.597 judul.
                Jelajahi sejarah industri game, mulai dari era
                klasik hingga game modern.
            </div>
            <div class="pv-hero-icons">
                ✦ 🕹️ 🎮
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")

    # =====================================
    # DATA PREPARATION
    # =====================================

    total_games = len(df)

    total_sales = pd.to_numeric(
        df["Global_Sales"],
        errors="coerce",
    ).sum()

    total_genres = df["Genre"].nunique()

    # =====================================
    # DATABASE SNAPSHOT
    # =====================================

    metric_left, metric_right = st.columns(
        [2, 1],
        gap="medium",
    )

    with metric_left:

        st.markdown(
            f"""
            <div class="pv-stat-main">
                <div class="pv-stat-label">
                    GLOBAL SALES
                </div>
                <div class="pv-stat-main-value">
                    {total_sales:,.2f} M
                </div>
                <div class="pv-stat-description">
                    Total penjualan seluruh platform dan wilayah.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with metric_right:

        st.markdown(
            f"""
            <div class="pv-stat-small">
                <div class="pv-stat-label">
                    GAME RECORDS
                </div>
                <div class="pv-stat-small-value">
                    {total_games:,}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.write("")

        st.markdown(
            f"""
            <div class="pv-stat-small">
                <div class="pv-stat-label">
                    GENRES
                </div>
                <div class="pv-stat-small-value">
                    {total_genres:,}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # =====================================
    # TOP 10 BEST SELLERS
    # =====================================

    st.markdown('<div class="pv-pixel-divider"></div>',
                unsafe_allow_html=True)

    st.markdown(
        '<div class="pv-section-title">🏆 TOP 10 BEST-SELLING GAMES</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="pv-section-description">'
        'Penjualan global dalam juta unit. Peringkat game '
        'ditentukan menggunakan Quick Sort.'
        '</div>',
        unsafe_allow_html=True,
    )

    top_games = quick_sort_sales(df).head(10).copy()

    fig_top = px.bar(
        top_games,
        x="Global_Sales",
        y="Name",
        orientation="h",
        color="Global_Sales",
        color_continuous_scale=[
            "#a78bfa",
            "#ffd45c",
        ],
        labels={
            "Global_Sales": "Global Sales (million)",
            "Name": "Game title",
        },
        hover_data={
            "Platform": True,
            "Year": True,
            "Global_Sales": ":.2f",
        },
    )

    fig_top.update_traces(
        marker_line_width=0,
        texttemplate="%{x:.2f} M",
        textposition="outside",
        textfont=dict(
            color=TEXT,
            size=13,
        ),
        cliponaxis=False,
        hovertemplate=(
            "<b>%{y}</b><br>"
            "Global Sales: %{x:.2f} million"
            "<extra></extra>"
        ),
    )

    fig_top.update_layout(
        yaxis=dict(
            categoryorder="total ascending",
            title="",
            tickfont=dict(
                color=TEXT,
                size=15,
            ),
        ),
        xaxis=dict(
            title="GLOBAL SALES (MILLION)",
            title_font=dict(
                color=MUTED,
                size=12,
            ),
            tickfont=dict(
                color=MUTED,
                size=13,
            ),
            gridcolor="#40314d",
            zeroline=False,
        ),
        margin=dict(
            l=15,
            r=75,
            t=15,
            b=40,
        ),
        height=440,
    )

    fig_top = _style_chart(fig_top, 440)

    st.markdown('<div class="pv-panel">', unsafe_allow_html=True)

    st.plotly_chart(
        fig_top,
        use_container_width=True,
    )

    st.markdown('</div>', unsafe_allow_html=True)

    # =====================================
    # GENRE + REGION ANALYSIS
    # =====================================

    st.markdown('<div class="pv-pixel-divider"></div>',
                unsafe_allow_html=True)

    st.markdown(
        '<div class="pv-section-title">💎 GAME BREAKDOWN</div>',
        unsafe_allow_html=True,
    )

    genre_column, region_column = st.columns(
        [1.15, 1],
        gap="medium",
    )

    # =====================================
    # SALES BY GENRE
    # =====================================

    with genre_column:

        st.markdown('<div class="pv-panel">', unsafe_allow_html=True)

        st.markdown(
            '<div class="pv-section-title">SALES BY GENRE</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="pv-section-description">'
            'Aktivitas penjualan berdasarkan genre permainan.'
            '</div>',
            unsafe_allow_html=True,
        )

        genre_sales = (
            df.groupby("Genre", as_index=False)["Global_Sales"]
            .sum()
        )

        genre_sales = quick_sort_sales(genre_sales)

        fig_genre = px.bar(
            genre_sales,
            x="Global_Sales",
            y="Genre",
            orientation="h",
            color="Global_Sales",
            color_continuous_scale=[
                "#a78bfa",
                "#ffd45c",
            ],
            labels={
                "Global_Sales": "Sales (million)",
                "Genre": "Genre",
            },
            text="Global_Sales",
        )

        fig_genre.update_traces(
            marker_line_width=0,
            texttemplate="%{x:.0f} M",
            textposition="outside",
            textfont=dict(
                color=TEXT,
                size=12,
            ),
            cliponaxis=False,
            hovertemplate=(
                "<b>%{y}</b><br>"
                "Sales: %{x:.2f} million"
                "<extra></extra>"
            ),
        )

        fig_genre.update_layout(
            yaxis=dict(
                title="",
                categoryorder="total ascending",
                tickfont=dict(
                    color=TEXT,
                    size=14,
                ),
            ),
            xaxis=dict(
                title="GLOBAL SALES (MILLION)",
                title_font=dict(
                    color=MUTED,
                    size=10,
                ),
                tickfont=dict(
                    color=MUTED,
                    size=11,
                ),
                gridcolor="#40314d",
                zeroline=False,
            ),
            margin=dict(
                l=8,
                r=55,
                t=10,
                b=35,
            ),
            height=420,
        )

        fig_genre = _style_chart(fig_genre, 420)

        st.plotly_chart(
            fig_genre,
            use_container_width=True,
        )

        st.markdown('</div>', unsafe_allow_html=True)

    # =====================================
    # REGIONAL PERFORMANCE
    # =====================================

    with region_column:

        st.markdown('<div class="pv-panel">', unsafe_allow_html=True)

        st.markdown(
            '<div class="pv-section-title">REGIONAL PERFORMANCE</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="pv-section-description">'
            'Kontribusi penjualan dari setiap wilayah.'
            '</div>',
            unsafe_allow_html=True,
        )

        region_sales = pd.DataFrame(
            {
                "Region": [
                    "North America",
                    "Europe",
                    "Japan",
                    "Other",
                ],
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
                "North America": YELLOW,
                "Europe": PURPLE,
                "Japan": PINK,
                "Other": CYAN,
            },
        )

        fig_region.update_traces(
            textposition="inside",
            textinfo="percent",
            insidetextfont=dict(
                color=TEXT,
                size=13,
            ),
            marker=dict(
                line=dict(
                    color=BG,
                    width=3,
                ),
            ),
            hovertemplate=(
                "<b>%{label}</b><br>"
                "Sales: %{value:.2f} million<br>"
                "Share: %{percent}"
                "<extra></extra>"
            ),
        )

        fig_region.update_layout(
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.18,
                xanchor="center",
                x=0.5,
                font=dict(
                    color=MUTED,
                    size=13,
                    family="VT323, monospace",
                ),
            ),
            margin=dict(
                l=8,
                r=8,
                t=15,
                b=55,
            ),
            height=420,
        )

        fig_region = _style_chart(fig_region, 420)

        st.plotly_chart(
            fig_region,
            use_container_width=True,
        )

        st.markdown('</div>', unsafe_allow_html=True)

    # =====================================
    # GAME COLLECTION
    # =====================================

    st.markdown('<div class="pv-pixel-divider"></div>',
                unsafe_allow_html=True)

    st.markdown(
        '<div class="pv-section-title">🎮 GAME COLLECTION</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="pv-section-description">'
        'Jelajahi koleksi game dengan penjualan global tertinggi. '
        'Klik cover untuk melihat informasi dan rekomendasi game.'
        '</div>',
        unsafe_allow_html=True,
    )

    show_top_100_collection(df)
