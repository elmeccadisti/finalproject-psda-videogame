
import streamlit as st


def apply_retro_style():
    st.markdown("""
        <style>
        /* BACKGROUND UTAMA */
        .stApp {
            background-color: #101020;
            color: #F5F5F5;
        }

        /* SIDEBAR */
        [data-testid="stSidebar"] {
            background-color: #191932;
            border-right: 2px solid #00F5FF;
        }

        /* JUDUL UTAMA */
        h1 {
            color: #00F5FF !important;
            font-family: monospace;
            font-weight: 900;
            text-shadow: 3px 3px #FF2E97;
        }

        /* SUBJUDUL */
        h2, h3 {
            color: #FFE66D !important;
            font-family: monospace;
        }

        /* TEKS */
        p, label, span {
            color: #F5F5F5;
        }

        /* KARTU METRIK */
        [data-testid="stMetric"] {
            background-color: #202044;
            border: 1px solid #00F5FF;
            border-radius: 10px;
            padding: 15px;
            box-shadow: 3px 3px #FF2E97;
        }

        /* INPUT DAN DROPDOWN */
        [data-baseweb="select"] > div,
        [data-baseweb="input"] > div {
            background-color: #202044;
            border-color: #00F5FF;
        }

        /* TOMBOL */
        .stButton > button {
            background-color: #FF2E97;
            color: white;
            border: 2px solid #00F5FF;
            border-radius: 8px;
            font-weight: bold;
        }

        .stButton > button:hover {
            background-color: #00F5FF;
            color: #101020;
            border-color: #FFE66D;
        }

        /* GARIS PEMISAH */
        hr {
            border-color: #00F5FF;
        }

        </style>
    """, unsafe_allow_html=True)


def show_page_header(title, subtitle):
    st.markdown(
        f"""
        <div style="
            padding: 20px;
            background: #191932;
            border: 2px solid #00F5FF;
            border-radius: 12px;
            margin-bottom: 25px;
            box-shadow: 5px 5px #FF2E97;
        ">
            <h1 style="margin:0;">{title}</h1>
            <p style="color:#FFE66D; margin-bottom:0;">
                {subtitle}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
