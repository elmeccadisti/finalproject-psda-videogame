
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

        /* =====================================
           MAIN BACKGROUND
        ===================================== */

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
        .stApp span {
            font-family: 'VT323', monospace;
        }

        .block-container {
            max-width: 1450px;
            padding-top: 1.5rem;
            padding-bottom: 2.5rem;
        }

        /* =====================================
           HEADINGS
        ===================================== */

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

        p, li, label {
            color: var(--pv-white);
            font-size: 1.15rem;
        }

        /* =====================================
           TOP NAVIGATION
           PIXELVAULT NEON OUTLINE STYLE
        ===================================== */

        [data-testid="stTopNavLinkContainer"] {
            flex: 1 1 0 !important;
            min-width: 0 !important;
            box-sizing: border-box !important;
        }

        [data-testid="stTopNavLink"] {
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;

            width: 100% !important;
            min-width: 0 !important;
            min-height: 44px !important;
            box-sizing: border-box !important;

            padding: 10px 12px !important;

            font-family: 'VT323', monospace !important;
            font-size: 1.3rem !important;
            font-weight: normal !important;
            line-height: 1.2 !important;

            text-align: center !important;
            white-space: nowrap !important;

            color: var(--pv-muted) !important;
            background: #111326 !important;

            border: 1px solid var(--pv-border) !important;
            border-radius: 0 !important;

            text-decoration: none !important;
            box-shadow: none !important;

            transition: all 0.18s ease !important;
        }

        /* Sudut kiri */
        [data-testid="stTopNavLinkContainer"]:first-child
        [data-testid="stTopNavLink"] {
            border-radius: 5px 0 0 5px !important;
        }

        /* Sudut kanan */
        [data-testid="stTopNavLinkContainer"]:last-child
        [data-testid="stTopNavLink"] {
            border-radius: 0 5px 5px 0 !important;
        }

        /* HOVER */
        [data-testid="stTopNavLink"]:hover {
            color: var(--pv-cyan) !important;
            background: rgba(54, 92, 255, 0.12) !important;
            border-color: var(--pv-blue) !important;

            box-shadow:
                inset 0 0 8px rgba(54, 92, 255, 0.12),
                0 0 7px rgba(54, 92, 255, 0.2) !important;
        }

        /* ACTIVE PAGE - PINK NEON OUTLINE */
        [data-testid="stTopNavLink"][aria-current="page"] {
            color: var(--pv-white) !important;
            background: #111326 !important;

            border: 2px solid var(--pv-pink) !important;

            font-weight: bold !important;

            box-shadow:
                inset 0 0 8px rgba(255, 92, 168, 0.08),
                0 0 8px rgba(255, 92, 168, 0.3) !important;
        }

        /* ACTIVE PAGE WHEN HOVERED */
        [data-testid="stTopNavLink"][aria-current="page"]:hover {
            color: var(--pv-white) !important;
            background: #17132d !important;

            border-color: var(--pv-pink) !important;

            box-shadow:
                inset 0 0 10px rgba(255, 92, 168, 0.12),
                0 0 12px rgba(255, 92, 168, 0.4) !important;
        }

        /* NAVIGATION ICONS */
        [data-testid="stTopNavLink"] svg {
            width: 17px !important;
            height: 17px !important;
            flex-shrink: 0 !important;
        }

        /* =====================================
           BUTTONS
        ===================================== */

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

        /* =====================================
           INPUTS
        ===================================== */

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

        /* =====================================
           DATAFRAMES
        ===================================== */

        [data-testid="stDataFrame"] {
            border: 1px solid var(--pv-border);
            border-radius: 4px;
            overflow: hidden;
        }

        /* =====================================
           METRICS
        ===================================== */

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

        /* =====================================
           DIVIDERS
        ===================================== */

        hr {
            border-color: var(--pv-border) !important;
        }

        .pv-pixel-divider {
            width: 100%;
            border-top: 2px dashed #45416e;
            margin: 22px 0;
        }

        /* =====================================
           CAPTIONS
        ===================================== */

        [data-testid="stCaptionContainer"] {
            color: var(--pv-muted) !important;
            font-family: 'VT323', monospace !important;
            font-size: 1rem !important;
        }

        /* =====================================
           EXPANDERS
        ===================================== */

        [data-testid="stExpander"] {
            background: var(--pv-card);
            border: 1px solid var(--pv-border);
            border-radius: 4px;
        }

        /* =====================================
           ALERTS
        ===================================== */

        [data-testid="stAlert"] {
            background: #15152c;
            border: 1px solid var(--pv-blue);
            color: var(--pv-white);
        }

        /* =====================================
           PAGE HEADER
        ===================================== */

        .pv-page-hero {
            position: relative;
            overflow: hidden;
            background: linear-gradient(115deg, #111326, #17132d);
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

        /* =====================================
           SECTION HEADINGS
        ===================================== */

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

        /* =====================================
           OVERVIEW CARDS
        ===================================== */

        .pv-stat-card {
            background: linear-gradient(135deg, #15152d, #10101d);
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

        /* =====================================
           CHART PANELS
        ===================================== */

        .pv-chart-panel {
            background: rgba(17, 19, 38, 0.85);
            border: 1px solid #39366b;
            border-radius: 4px;
            padding: 12px 14px 4px 14px;
        }

        /* =====================================
           FOOTER
        ===================================== */

        .pv-footer {
            text-align: center;
            color: var(--pv-muted);
            font-family: 'VT323', monospace;
            font-size: 1rem;
            line-height: 1.7;
            padding: 22px 10px 8px 10px;
            margin-top: 28px;
            border-top: 1px solid var(--pv-border);
        }

        /* =====================================
           RESPONSIVE
        ===================================== */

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

            [data-testid="stTopNavLink"] {
                font-size: 1.1rem !important;
                padding: 8px 5px !important;
            }
        }

        @media (max-width: 480px) {
            [data-testid="stTopNavLink"] {
                font-size: 0.95rem !important;
                white-space: normal !important;
                padding: 7px 3px !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def show_page_header(title, subtitle):
    html = f"""
    <div class="pv-page-hero">
        <div class="pv-page-eyebrow">PIXELVAULT / GAME DATA CENTER</div>
        <div class="pv-page-title">{title}</div>
        <p class="pv-page-subtitle">{subtitle}</p>
        <div class="pv-hero-decoration">🕹️</div>
    </div>
    """

    st.markdown(html, unsafe_allow_html=True)
