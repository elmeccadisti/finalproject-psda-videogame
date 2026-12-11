
import streamlit as st


def apply_retro_style():
    st.markdown(
        """
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap" rel="stylesheet">

        <style>
        :root {
            --pv-bg: #08080d;
            --pv-bg-secondary: #10101d;
            --pv-card: #111326;
            --pv-card-hover: #191b36;
            --pv-blue: #365cff;
            --pv-blue-bright: #526fff;
            --pv-purple: #a34cff;
            --pv-cyan: #48e6e6;
            --pv-pink: #ff5ca8;
            --pv-yellow: #ffd84d;
            --pv-white: #f5f3ff;
            --pv-muted: #aaa9c5;
            --pv-border: #343b91;
        }

        /* =========================================
           MAIN BACKGROUND
        ========================================= */

        .stApp {
            background:
                radial-gradient(
                    ellipse at 50% 0%,
                    #15132b 0%,
                    transparent 48%
                ),
                var(--pv-bg);
            color: var(--pv-white);
            font-family: 'VT323', monospace;
        }

        .stApp p,
        .stApp label,
        .stApp li,
        .stApp span,
        .stApp div {
            font-family: 'VT323', monospace;
        }

        .block-container {
            max-width: 1450px;
            padding-top: 1.5rem;
            padding-bottom: 2.5rem;
        }

        /* =========================================
           HEADINGS
        ========================================= */

        h1, h2, h3 {
            font-family: 'Press Start 2P', monospace !important;
            color: var(--pv-white) !important;
            line-height: 1.7 !important;
        }

        h1 {
            font-size: 1.45rem !important;
            text-shadow: 3px 3px 0 var(--pv-blue);
        }

        h2 {
            font-size: 0.95rem !important;
        }

        h3 {
            font-size: 0.72rem !important;
        }

        p, li, label, .stMarkdown {
            color: var(--pv-white);
            font-size: 1.15rem;
        }

        /* =========================================
           TOP NAVIGATION - FIXED
        ========================================= */

        [data-testid="stNavigation"] {
            display: block !important;
            width: 100% !important;
            max-width: 100% !important;
            box-sizing: border-box !important;
            overflow: visible !important;

            background: rgba(12, 12, 25, 0.96);
            border: 1px solid var(--pv-border);
            border-radius: 5px;
            padding: 10px 12px !important;

            box-shadow:
                0 0 12px rgba(54, 92, 255, 0.15);
        }

        /* Area yang menampung daftar menu */
        [data-testid="stNavigation"] [role="list"] {
            display: flex !important;
            flex-direction: row !important;
            flex-wrap: wrap !important;
            align-items: center !important;
            justify-content: flex-start !important;

            gap: 9px !important;
            width: 100% !important;
        }

        /* Mencegah setiap item menu mengecil */
        [data-testid="stNavigation"] [role="listitem"] {
            display: flex !important;
            flex: 0 0 auto !important;
            width: auto !important;
            min-width: max-content !important;
            margin: 0 !important;
        }

        /* Tombol menu */
        [data-testid="stNavigation"] a {
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;

            flex: 0 0 auto !important;
            width: auto !important;
            min-width: max-content !important;
            max-width: 100% !important;

            box-sizing: border-box !important;
            white-space: nowrap !important;
            overflow: visible !important;

            padding: 9px 16px !important;
            margin: 0 !important;

            font-family: 'VT323', monospace !important;
            font-size: 1.25rem !important;
            font-weight: normal !important;
            line-height: 1.2 !important;

            color: var(--pv-muted) !important;
            background: #111326 !important;

            border: 1px solid transparent !important;
            border-radius: 3px !important;

            transition: all 0.15s ease;
        }

        /* Ikon menu */
        [data-testid="stNavigation"] a svg {
            flex: 0 0 auto !important;
            width: 18px !important;
            height: 18px !important;
            margin-right: 7px !important;
        }

        /* Hover */
        [data-testid="stNavigation"] a:hover {
            color: var(--pv-cyan) !important;
            border-color: var(--pv-blue) !important;
            background: rgba(54, 92, 255, 0.15) !important;
        }

        /* Menu aktif */
        [data-testid="stNavigation"] a[aria-current="page"] {
            color: #08080d !important;
            background: var(--pv-yellow) !important;
            border-color: var(--pv-yellow) !important;
            font-weight: bold !important;
            box-shadow: 2px 2px 0 #76601d;
        }

        [data-testid="stNavigation"] a[aria-current="page"]:hover {
            color: #08080d !important;
            background: var(--pv-yellow) !important;
        }

        /* =========================================
           BUTTONS
        ========================================= */

        .stButton > button {
            font-family: 'VT323', monospace !important;
            font-size: 1.2rem !important;
            color: var(--pv-white) !important;
            background: #15152c !important;
            border: 2px solid var(--pv-blue) !important;
            border-radius: 3px !important;
            box-shadow: 3px 3px 0 #17104c;
            transition: 0.15s ease;
        }

        .stButton > button:hover {
            color: #08080d !important;
            background: var(--pv-cyan) !important;
            border-color: var(--pv-cyan) !important;
            box-shadow: 3px 3px 0 var(--pv-blue);
        }

        /* =========================================
           INPUTS
        ========================================= */

        .stTextInput input,
        .stNumberInput input,
        .stSelectbox div[data-baseweb="select"],
        .stMultiSelect div[data-baseweb="select"] {
            font-family: 'VT323', monospace !important;
            font-size: 1.15rem !important;
            color: var(--pv-white) !important;
            background: #10101d !important;
            border-color: var(--pv-border) !important;
        }

        [data-baseweb="popover"] {
            background: #111326 !important;
        }

        /* =========================================
           DATAFRAMES
        ========================================= */

        [data-testid="stDataFrame"] {
            border: 1px solid var(--pv-border);
            border-radius: 4px;
            overflow: hidden;
        }

        /* =========================================
           METRICS
        ========================================= */

        [data-testid="stMetric"] {
            background: var(--pv-card);
            border: 1px solid var(--pv-border);
            border-radius: 4px;
            padding: 14px;
        }

        [data-testid="stMetricLabel"] {
            color: var(--pv-cyan) !important;
            font-family: 'VT323', monospace !important;
            font-size: 1.15rem !important;
        }

        [data-testid="stMetricValue"] {
            color: var(--pv-yellow) !important;
            font-family: 'VT323', monospace !important;
        }

        /* =========================================
           DIVIDERS
        ========================================= */

        hr {
            border-color: var(--pv-border) !important;
        }

        .pv-pixel-divider {
            width: 100%;
            border-top: 2px dashed #45416e;
            margin: 22px 0;
        }

        /* =========================================
           CAPTIONS
        ========================================= */

        [data-testid="stCaptionContainer"] {
            color: var(--pv-muted) !important;
            font-family: 'VT323', monospace !important;
            font-size: 1rem !important;
        }

        /* =========================================
           EXPANDERS
        ========================================= */

        [data-testid="stExpander"] {
            background: var(--pv-card);
            border: 1px solid var(--pv-border);
            border-radius: 4px;
        }

        /* =========================================
           ALERTS
        ========================================= */

        [data-testid="stAlert"] {
            background: #15152c;
            border: 1px solid var(--pv-blue);
            color: var(--pv-white);
        }

        /* =========================================
           PAGE HEADER
        ========================================= */

        .pv-page-hero {
            position: relative;
            overflow: hidden;
            background: linear-gradient(
                115deg,
                #111326,
                #17132d
            );
            border: 2px solid var(--pv-blue);
            border-radius: 4px;
            padding: 24px 28px;
            margin: 8px 0 20px 0;
            box-shadow:
                0 0 0 3px #171044,
                0 0 18px rgba(54, 92, 255, 0.25);
        }

        .pv-page-eyebrow {
            color: var(--pv-cyan);
            font-family: 'Press Start 2P', monospace !important;
            font-size: 0.52rem;
            letter-spacing: 1px;
            margin-bottom: 16px;
        }

        .pv-page-title {
            color: var(--pv-white);
            font-family: 'Press Start 2P', monospace !important;
            font-size: 1.15rem;
            line-height: 1.8;
            text-shadow: 3px 3px 0 var(--pv-blue);
            margin-bottom: 10px;
        }

        .pv-page-subtitle {
            color: var(--pv-muted);
            font-family: 'VT323', monospace !important;
            font-size: 1.3rem;
            margin: 0;
        }

        .pv-hero-decoration {
            position: absolute;
            right: 24px;
            top: 20px;
            font-size: 2rem;
            letter-spacing: 12px;
            opacity: 0.9;
        }

        /* =========================================
           SECTION HEADINGS
        ========================================= */

        .pv-section-title {
            color: var(--pv-cyan);
            font-family: 'Press Start 2P', monospace !important;
            font-size: 0.63rem;
            line-height: 1.8;
            margin: 12px 0 8px 0;
            text-shadow: 2px 2px 0 #25205c;
        }

        .pv-section-description {
            color: var(--pv-muted);
            font-family: 'VT323', monospace !important;
            font-size: 1.05rem;
            margin-bottom: 12px;
        }

        /* =========================================
           OVERVIEW CARDS
        ========================================= */

        .pv-stat-card {
            background: linear-gradient(
                135deg,
                #15152d,
                #10101d
            );
            border: 1px solid var(--pv-blue);
            border-radius: 4px;
            padding: 16px 18px;
            min-height: 100px;
            box-shadow: 3px 3px 0 #171044;
        }

        .pv-stat-card.primary {
            border: 2px solid var(--pv-yellow);
            box-shadow:
                3px 3px 0 #51401b,
                0 0 12px rgba(255, 216, 77, 0.1);
            min-height: 118px;
        }

        .pv-stat-label {
            color: var(--pv-cyan);
            font-family: 'Press Start 2P', monospace !important;
            font-size: 0.48rem;
            line-height: 1.8;
            margin-bottom: 10px;
        }

        .pv-stat-card.primary .pv-stat-label {
            color: var(--pv-yellow);
        }

        .pv-stat-value {
            color: var(--pv-white);
            font-family: 'VT323', monospace !important;
            font-size: 2rem;
            line-height: 1.1;
        }

        .pv-stat-card.primary .pv-stat-value {
            color: var(--pv-yellow);
            font-size: 2.45rem;
        }

        .pv-stat-description {
            color: var(--pv-muted);
            font-family: 'VT323', monospace !important;
            font-size: 1rem;
            margin-top: 7px;
        }

        .pv-stat-icon {
            float: right;
            font-size: 1.35rem;
        }

        /* =========================================
           CHART PANELS
        ========================================= */

        .pv-chart-panel {
            background: rgba(17, 19, 38, 0.85);
            border: 1px solid #39366b;
            border-radius: 4px;
            padding: 12px 14px 4px 14px;
        }

        /* =========================================
           RESPONSIVE
        ========================================= */

        @media (max-width: 768px) {

            .block-container {
                padding-left: 1rem;
                padding-right: 1rem;
            }

            .pv-page-title {
                font-size: 0.85rem;
            }

            .pv-hero-decoration {
                display: none;
            }

            .pv-stat-card.primary .pv-stat-value {
                font-size: 1.8rem;
            }

            [data-testid="stNavigation"] {
                padding: 8px !important;
            }

            [data-testid="stNavigation"] [role="list"] {
                gap: 6px !important;
            }

            [data-testid="stNavigation"] a {
                padding: 8px 10px !important;
                font-size: 1.1rem !important;
            }
        }

        @media (max-width: 480px) {

            [data-testid="stNavigation"] [role="list"] {
                justify-content: flex-start !important;
            }

            [data-testid="stNavigation"] a {
                font-size: 1rem !important;
                padding: 7px 9px !important;
            }
        }

        </style>
        """,
        unsafe_allow_html=True,
    )


def show_page_header(title, subtitle):
    st.markdown(
        f"""
        <div class="pv-page-hero">
            <div class="pv-page-eyebrow">
                PIXELVAULT / GAME DATA CENTER
            </div>

            <div class="pv-page-title">
                {title}
            </div>

            <p class="pv-page-subtitle">
                {subtitle}
            </p>

            <div class="pv-hero-decoration">
                 🕹️
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
