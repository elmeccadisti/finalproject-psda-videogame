
import streamlit as st


def apply_retro_style():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap');

        :root {
            --pv-bg: #1b1422;
            --pv-bg-deep: #100b17;
            --pv-card: #261b31;
            --pv-card-light: #30223c;
            --pv-yellow: #ffd45c;
            --pv-purple: #a78bfa;
            --pv-pink: #f472b6;
            --pv-cyan: #67d9ef;
            --pv-green: #70e0a0;
            --pv-text: #f7efff;
            --pv-muted: #b9a9c7;
            --pv-border: #59466b;
        }

        /* GLOBAL */
        .stApp {
            background: var(--pv-bg);
            color: var(--pv-text);
        }

        [data-testid="stHeader"] {
            background: transparent;
        }

        .block-container {
            max-width: 1450px;
            padding-top: 1.5rem;
            padding-bottom: 2.5rem;
        }

        /* TYPOGRAPHY */
        html, body, [class*="css"] {
            font-family: 'VT323', monospace !important;
        }

        h1, h2, h3 {
            font-family: 'Press Start 2P', monospace !important;
            color: var(--pv-text) !important;
            line-height: 1.8 !important;
        }

        h1 {
            font-size: clamp(18px, 2vw, 27px) !important;
        }

        h2 {
            font-size: clamp(12px, 1.4vw, 17px) !important;
        }

        h3 {
            font-size: 12px !important;
        }

        p, li, label, .stMarkdown, .stCaption {
            font-family: 'VT323', monospace !important;
            color: var(--pv-text);
            font-size: 20px;
        }

        [data-testid="stCaptionContainer"] {
            color: var(--pv-muted);
            font-size: 17px;
        }

        /* TOP NAVIGATION */
        [data-testid="stTopNav"] {
            background: var(--pv-bg);
        }

        [data-testid="stPageLink-NavLink"] {
            border: 1px solid var(--pv-border);
            border-radius: 3px;
            background: var(--pv-card);
            font-family: 'VT323', monospace !important;
            font-size: 19px !important;
        }

        [data-testid="stPageLink-NavLink"]:hover {
            border-color: var(--pv-yellow);
            color: var(--pv-yellow) !important;
        }

        /* PAGE HEADER */
        .pv-page-header {
            position: relative;
            overflow: hidden;
            background: linear-gradient(110deg, #30213d, #21172d);
            border: 1px solid #80618e;
            border-left: 5px solid var(--pv-yellow);
            padding: 22px 25px;
            margin-bottom: 18px;
            box-shadow: 4px 4px 0 #100b17;
        }

        .pv-header-kicker {
            color: var(--pv-yellow);
            font-family: 'Press Start 2P', monospace;
            font-size: 9px;
            letter-spacing: 1px;
            margin-bottom: 17px;
        }

        .pv-header-title {
            color: #fff4dc;
            font-family: 'Press Start 2P', monospace;
            font-size: clamp(15px, 2vw, 23px);
            line-height: 1.8;
            margin-bottom: 10px;
            text-shadow: 3px 3px #563b8e;
        }

        .pv-header-subtitle {
            color: #d3c4df;
            font-family: 'VT323', monospace;
            font-size: 21px;
            line-height: 1.3;
        }

        /* SECTION LABELS */
        .pv-section-kicker {
            color: var(--pv-cyan);
            font-family: 'Press Start 2P', monospace;
            font-size: 8px;
            letter-spacing: 1px;
            margin-top: 8px;
            margin-bottom: 10px;
        }

        /* METRICS */
        [data-testid="stMetric"] {
            background: var(--pv-card);
            border: 1px solid var(--pv-border);
            border-radius: 3px;
            padding: 15px 18px;
            box-shadow: 3px 3px 0 var(--pv-bg-deep);
        }

        [data-testid="stMetricLabel"] {
            color: var(--pv-muted) !important;
            font-family: 'VT323', monospace !important;
            font-size: 18px !important;
        }

        [data-testid="stMetricValue"] {
            color: var(--pv-yellow) !important;
            font-family: 'VT323', monospace !important;
            font-size: 32px !important;
        }

        /* INPUTS */
        [data-baseweb="select"] > div,
        [data-baseweb="input"] > div,
        [data-baseweb="textarea"] {
            background: var(--pv-card) !important;
            border-color: var(--pv-border) !important;
            border-radius: 3px !important;
            color: var(--pv-text) !important;
        }

        /* BUTTONS */
        .stButton > button,
        .stFormSubmitButton > button {
            background: var(--pv-yellow);
            color: #21172d;
            border: 1px solid var(--pv-yellow);
            border-radius: 3px;
            font-family: 'VT323', monospace !important;
            font-size: 21px !important;
            font-weight: bold;
            box-shadow: 3px 3px 0 #76552c;
            transition: 0.15s ease;
        }

        .stButton > button:hover,
        .stFormSubmitButton > button:hover {
            background: #ffe69a;
            border-color: #ffe69a;
            color: #21172d;
            transform: translate(-1px, -1px);
            box-shadow: 4px 4px 0 #76552c;
        }

        /* DATAFRAME */
        [data-testid="stDataFrame"] {
            border: 1px solid var(--pv-border);
            border-radius: 3px;
        }

        /* ALERTS */
        [data-testid="stAlert"] {
            border-radius: 3px;
            border: 1px solid var(--pv-border);
        }

        /* DIVIDERS */
        hr {
            border: none;
            border-top: 2px dashed #59466b;
            margin-top: 22px;
            margin-bottom: 22px;
        }

        /* LINKS */
        a {
            color: var(--pv-cyan) !important;
        }

        /* FOOTER */
        .pv-footer {
            text-align: center;
            color: var(--pv-muted);
            font-family: 'VT323', monospace;
            font-size: 18px;
            padding: 18px 0 5px 0;
            border-top: 2px dashed var(--pv-border);
        }

        /* SCROLLBAR */
        ::-webkit-scrollbar {
            width: 8px;
        }

        ::-webkit-scrollbar-track {
            background: var(--pv-bg-deep);
        }

        ::-webkit-scrollbar-thumb {
            background: #725987;
            border-radius: 2px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def show_page_header(title, subtitle):
    st.markdown(
        f"""
        <div class="pv-page-header">
            <div class="pv-header-kicker">
                PIXELVAULT / GAME DATA CENTER
            </div>
            <div class="pv-header-title">{title}</div>
            <div class="pv-header-subtitle">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
