import streamlit as st


def apply_retro_style():
    st.markdown(
        """
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap" rel="stylesheet">

        <style>
        :root {
            --pv-bg: #080914;
            --pv-bg-secondary: #0F1228;
            --pv-card: #11152E;
            --pv-card-hover: #171D3F;
            --pv-blue: #4B6BFF;
            --pv-blue-dark: #25368A;
            --pv-blue-bright: #7A95FF;
            --pv-purple: #A34CFF;
            --pv-cyan: #48E6E6;
            --pv-pink: #FF5CA8;
            --pv-yellow: #FFD84D;
            --pv-yellow-dark: #B38A1E;
            --pv-white: #F5F3FF;
            --pv-muted: #9DA4C9;
            --pv-border: #38499E;
        }

        /* =====================================
           MAIN BACKGROUND
        ===================================== */

        .stApp {
            background: var(--pv-bg);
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
            max-width: 1320px;
            padding-top: 1.2rem;
            padding-bottom: 2rem;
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
            font-size: 1.4rem !important;
            text-shadow: 3px 3px 0 #1C2766;
        }

        h2 {
            font-size: 0.9rem !important;
        }

        h3 {
            font-size: 0.7rem !important;
        }

        p, li, label {
            color: var(--pv-white);
            font-size: 1.15rem;
        }

        /* =====================================
           TOP NAVIGATION (ARCADE TABS)
        ===================================== */

        [data-testid="stTopNavLinkContainer"] {
            flex: 0 1 auto !important;
            min-width: 0 !important;
            margin-right: 8px !important;
        }

        [data-testid="stTopNavLink"] {
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            min-height: 38px !important;
            padding: 6px 16px !important;
            font-family: 'VT323', monospace !important;
            font-size: 1.25rem !important;
            line-height: 1.2 !important;
            white-space: nowrap !important;
            color: var(--pv-muted) !important;
            background: #10142C !important;
            border: 2px solid var(--pv-border) !important;
            border-radius: 4px !important;
            box-shadow: inset 0 2px 0 rgba(122, 149, 255, 0.25) !important;
            text-decoration: none !important;
            transition: all 0.15s ease !important;
        }

        [data-testid="stTopNavLink"]:hover {
            color: var(--pv-white) !important;
            background: #182047 !important;
            border-color: var(--pv-blue-bright) !important;
        }

        [data-testid="stTopNavLink"][aria-current="page"] {
            color: #14121D !important;
            background: var(--pv-yellow) !important;
            border: 2px solid #FFF0A6 !important;
            font-weight: bold !important;
            box-shadow:
                0 3px 0 var(--pv-yellow-dark),
                0 0 12px rgba(255, 216, 77, 0.35) !important;
        }

        /* =====================================
           ARCADE HERO BANNER + STACKED MENU
        ===================================== */

        .pv-arcade-hero-wrap {
            position: relative;
            width: 100%;
            border: 4px solid var(--pv-blue);
            border-radius: 6px;
            background: linear-gradient(
                180deg,
                #1E1B5E 0%,
                #313896 42%,
                #4762C9 76%,
                #2C449E 90%,
                #080914 100%
            );
            box-shadow:
                inset 0 0 0 3px #182259,
                0 0 0 3px #121842,
                0 10px 28px rgba(37, 54, 138, 0.45);
            overflow: hidden;
            padding: 24px 24px 185px 24px;
            margin-top: 6px;
            margin-bottom: -165px;
            text-align: center;
        }

        .pv-arcade-hud {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 0 6px 10px 6px;
            font-family: 'Press Start 2P', monospace;
            font-size: 0.72rem;
        }

        .pv-hud-hearts {
            color: #FF4D79;
            letter-spacing: 4px;
            text-shadow: 2px 2px 0 #181338;
        }

        .pv-hud-coins {
            color: var(--pv-yellow);
            text-shadow: 2px 2px 0 #181338;
        }

        .pv-arcade-title {
            font-family: 'Press Start 2P', monospace !important;
            font-size: 2.15rem;
            color: #FFFFFF;
            letter-spacing: 3px;
            text-shadow:
                4px 4px 0 #151B4D,
                -2px -2px 0 #2D3FA3;
            margin: 6px 0 10px 0;
        }

        .pv-arcade-subtitle {
            font-family: 'VT323', monospace !important;
            font-size: 1.35rem;
            color: #E2E6FF;
            text-shadow: 1px 1px 0 #151B4D;
            margin-bottom: 6px;
        }

        .pv-arcade-scenery {
            position: absolute;
            inset: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 0;
        }

        .pv-arcade-content {
            position: relative;
            z-index: 2;
        }

        /* Tombol pilihan menu bertumpuk di dalam banner */
        [data-testid="stMainBlockContainer"] [data-testid="stHorizontalBlock"]:first-of-type .stButton > button {
            background: transparent !important;
            border: none !important;
            box-shadow: none !important;
            font-family: 'Press Start 2P', monospace !important;
            font-size: 0.78rem !important;
            letter-spacing: 1.5px !important;
            padding: 4px 8px !important;
            min-height: 30px !important;
            color: rgba(240, 244, 255, 0.78) !important;
            text-shadow: 2px 2px 0 #161C4F !important;
            transition: transform 0.12s ease, color 0.12s ease !important;
        }

        [data-testid="stMainBlockContainer"] [data-testid="stHorizontalBlock"]:first-of-type .stButton > button:hover {
            background: rgba(12, 16, 44, 0.3) !important;
            color: #FFFFFF !important;
            transform: scale(1.03);
        }

        [data-testid="stMainBlockContainer"] [data-testid="stHorizontalBlock"]:first-of-type .stButton > button[kind="primary"] {
            color: var(--pv-yellow) !important;
            text-shadow:
                2px 2px 0 #161C4F,
                0 0 12px rgba(255, 216, 77, 0.65) !important;
        }

        /* =====================================
           PIXEL-BEVELED CARDS & CONTAINERS
        ===================================== */

        .pv-stat-card {
            background: linear-gradient(180deg, #131836 0%, #0E1229 100%);
            border: 3px solid var(--pv-blue);
            border-radius: 6px;
            padding: 18px 20px;
            min-height: 118px;
            box-shadow:
                inset 0 0 0 2px #1D2763,
                0 4px 0 #1A2359;
        }

        .pv-stat-card.primary {
            border: 3px solid var(--pv-yellow);
            background: linear-gradient(180deg, #191B38 0%, #101329 100%);
            box-shadow:
                inset 0 0 0 2px #524118,
                0 4px 0 #5C4614,
                0 0 18px rgba(255, 216, 77, 0.18);
            min-height: 132px;
        }

        .pv-stat-label {
            color: #8E9EFF;
            font-family: 'Press Start 2P', monospace !important;
            font-size: 0.52rem;
            line-height: 1.8;
            margin-bottom: 10px;
        }

        .pv-stat-card.primary .pv-stat-label {
            color: var(--pv-yellow);
        }

        .pv-stat-value {
            color: var(--pv-white);
            font-family: 'Press Start 2P', monospace !important;
            font-size: 1.35rem;
            line-height: 1.3;
        }

        .pv-stat-card.primary .pv-stat-value {
            color: var(--pv-yellow);
            font-size: 1.55rem;
            text-shadow: 2px 2px 0 #47360E;
        }

        .pv-stat-description {
            color: var(--pv-muted);
            font-family: 'VT323', monospace !important;
            font-size: 1.1rem;
            margin-top: 8px;
        }

        [data-testid="stVerticalBlockBorderWrapper"] {
            background: #10142C !important;
            border: 3px solid var(--pv
