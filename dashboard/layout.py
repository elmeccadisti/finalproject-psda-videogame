
import streamlit as st


def apply_retro_style():
    st.markdown("""
        <style>
        /* ==============================
           PIXELVAULT DESIGN SYSTEM
        ============================== */

        :root {
            --pv-bg: #111827;
            --pv-card: #1E293B;
            --pv-card-hover: #263449;
            --pv-blue: #38BDF8;
            --pv-pink: #F472B6;
            --pv-yellow: #FBBF24;
            --pv-text: #F1F5F9;
            --pv-muted: #94A3B8;
            --pv-border: #334155;
        }

        /* MAIN BACKGROUND */
        .stApp {
            background-color: var(--pv-bg);
            color: var(--pv-text);
        }

        [data-testid="stHeader"] {
            background-color: transparent;
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1400px;
        }

        /* TYPOGRAPHY */
        h1, h2, h3 {
            color: var(--pv-text) !important;
            font-family: sans-serif;
            font-weight: 700 !important;
            text-shadow: none !important;
        }

        h1 {
            letter-spacing: -1px;
        }

        h2 {
            font-size: 1.5rem !important;
        }

        h3 {
            font-size: 1.15rem !important;
        }

        .stMarkdown p,
        .stMarkdown li {
            color: var(--pv-text);
        }

        label {
            color: var(--pv-muted) !important;
        }

        /* METRIC CARDS */
        [data-testid="stMetric"] {
            background: var(--pv-card);
            border: 1px solid var(--pv-border);
            border-left: 4px solid var(--pv-blue);
            border-radius: 12px;
            padding: 18px 20px;
            box-shadow: none;
        }

        [data-testid="stMetricLabel"] {
            color: var(--pv-muted) !important;
        }

        [data-testid="stMetricValue"] {
            color: var(--pv-text) !important;
            font-weight: 700;
        }

        /* INPUTS */
        [data-baseweb="select"] > div,
        [data-baseweb="input"] > div,
        [data-baseweb="textarea"] {
            background-color: var(--pv-card);
            border-color: var(--pv-border);
            border-radius: 8px;
        }

        /* BUTTONS */
        .stButton > button {
            background-color: var(--pv-blue);
            color: #0F172A;
            border: 1px solid var(--pv-blue);
            border-radius: 8px;
            font-weight: 700;
            transition: 0.2s ease;
        }

        .stButton > button:hover {
            background-color: #7DD3FC;
            border-color: #7DD3FC;
            color: #0F172A;
        }

        /* DATAFRAME */
        [data-testid="stDataFrame"] {
            border: 1px solid var(--pv-border);
            border-radius: 10px;
            overflow: hidden;
        }

        /* DIVIDER */
        hr {
            border-color: var(--pv-border);
        }

        /* TOP NAVIGATION */
        [data-testid="stPageLink-NavLink"] {
            border-radius: 8px;
        }

        /* LINKS */
        a {
            color: var(--pv-blue) !important;
        }

        /* SCROLLBAR */
        ::-webkit-scrollbar {
            width: 8px;
        }

        ::-webkit-scrollbar-track {
            background: var(--pv-bg);
        }

        ::-webkit-scrollbar-thumb {
            background: #475569;
            border-radius: 10px;
        }

        </style>
    """, unsafe_allow_html=True)


def show_page_header(title, subtitle):
    st.markdown(
        f"""
        <div style="
            padding: 26px 28px;
            background: linear-gradient(120deg, #1E293B, #172554);
            border: 1px solid #334155;
            border-left: 5px solid #38BDF8;
            border-radius: 14px;
            margin-bottom: 28px;
        ">
            <div style="
                color: #38BDF8;
                font-family: monospace;
                font-size: 12px;
                letter-spacing: 3px;
                margin-bottom: 8px;
            ">
                PIXELVAULT / GAME DATA CENTER
            </div>

            <h1 style="
                color: #F1F5F9;
                font-size: 32px;
                margin: 0;
                font-weight: 800;
            ">
                {title}
            </h1>

            <p style="
                color: #94A3B8;
                font-size: 15px;
                margin: 8px 0 0 0;
            ">
                {subtitle}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
