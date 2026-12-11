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
            padding: 24px 24px 175px 24px;
            margin-top: 6px;
            margin-bottom: -145px;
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

        /* Lapisan SVG pixel art di belakang teks & tombol */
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
        .pv-banner-menu .stButton > button {
            background: transparent !important;
            border: none !important;
            box-shadow: none !important;
            font-family: 'Press Start 2P', monospace !important;
            font-size: 0.72rem !important;
            letter-spacing: 1.5px !important;
            padding: 6px 10px !important;
            min-height: 32px !important;
            color: rgba(235, 240, 255, 0.72) !important;
            text-shadow: 2px 2px 0 #161C4F !important;
            transition: transform 0.12s ease, color 0.12s ease !important;
        }

        .pv-banner-menu .stButton > button:hover {
            background: rgba(12, 16, 44, 0.35) !important;
            color: #FFFFFF !important;
            transform: scale(1.03);
        }

        .pv-banner-menu .stButton > button[kind="primary"] {
            color: var(--pv-yellow) !important;
            text-shadow:
                2px 2px 0 #161C4F,
                0 0 10px rgba(255, 216, 77, 0.55) !important;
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

        /* Styling st.container(border=True) agar bergaya pixel frame */
        [data-testid="stVerticalBlockBorderWrapper"] {
            background: #10142C !important;
            border: 3px solid var(--pv-blue) !important;
            border-radius: 6px !important;
            box-shadow:
                inset 0 0 0 2px #1C255E,
                0 4px 0 #182052 !important;
        }

        /* =====================================
           BUTTONS
        ===================================== */

        .stButton > button {
            font-family: 'VT323', monospace !important;
            font-size: 1.2rem !important;
            color: var(--pv-white) !important;
            background: #1B2459 !important;
            border: 2px solid var(--pv-blue-bright) !important;
            border-radius: 4px !important;
            box-shadow: 0 3px 0 #141B45;
            transition: 0.15s ease;
        }

        .stButton > button:hover {
            color: #101326 !important;
            background: var(--pv-yellow) !important;
            border-color: #FFF0A6 !important;
            box-shadow: 0 3px 0 var(--pv-yellow-dark);
        }

        /* =====================================
           SECTION HEADINGS & DIVIDERS
        ===================================== */

        .pv-section-title {
            color: var(--pv-yellow);
            font-family: 'Press Start 2P', monospace !important;
            font-size: 0.68rem;
            line-height: 1.8;
            margin: 14px 0 6px 0;
            text-shadow: 2px 2px 0 #1B2359;
        }

        .pv-section-description {
            color: var(--pv-muted);
            font-family: 'VT323', monospace !important;
            font-size: 1.15rem;
            margin-bottom: 12px;
        }

        .pv-pixel-divider {
            width: 100%;
            border-top: 2px dashed #2E3B85;
            margin: 22px 0;
        }

        /* =====================================
           FOOTER
        ===================================== */

        .pv-footer {
            display: flex;
            justify-content: space-between;
            align-items: center;
            color: var(--pv-muted);
            font-family: 'VT323', monospace;
            font-size: 1.1rem;
            padding: 18px 8px 6px 8px;
            margin-top: 28px;
            border-top: 2px solid #232E6B;
        }

        .pv-footer-hearts {
            color: #FF5CA8;
            font-size: 1.25rem;
            letter-spacing: 4px;
        }

        /* =====================================
           RESPONSIVE
        ===================================== */

        @media (max-width: 768px) {
            .pv-arcade-title {
                font-size: 1.25rem;
            }
            .pv-stat-card.primary .pv-stat-value {
                font-size: 1.15rem;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def show_arcade_banner(active_page="overview", subtitle="Arsip penjualan video game dari 16.597 judul."):
    """
    Banner utama bergaya 16-bit retro arcade dengan pemandangan langit & kaktus
    yang memudar ke latar gelap, serta menu pilihan vertikal yang bisa diklik.
    """
    scenery_svg = """
    <svg class="pv-arcade-scenery" viewBox="0 0 1200 420" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
        <defs>
            <linearGradient id="pvFadeBottom" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#080914" stop-opacity="0"/>
                <stop offset="72%" stop-color="#080914" stop-opacity="0.15"/>
                <stop offset="100%" stop-color="#080914" stop-opacity="1"/>
            </linearGradient>
        </defs>

        <!-- Bintang piksel -->
        <rect x="240" y="95" width="6" height="6" fill="#FFFFFF"/>
        <rect x="237" y="98" width="12" height="2" fill="#FFFFFF"/>
        <rect x="242" y="92" width="2" height="12" fill="#FFFFFF"/>

        <rect x="830" y="65" width="6" height="6" fill="#FFFFFF"/>
        <rect x="827" y="68" width="12" height="2" fill="#FFFFFF"/>
        <rect x="832" y="62" width="2" height="12" fill="#FFFFFF"/>

        <rect x="935" y="105" width="4" height="4" fill="#FFD84D"/>
        <rect x="365" y="190" width="4" height="4" fill="#FFD84D"/>

        <!-- Awan piksel kiri -->
        <g fill="#E5B8F4">
            <rect x="75" y="62" width="70" height="12"/>
            <rect x="90" y="52" width="40" height="12"/>
            <rect x="65" y="70" width="90" height="8" fill="#8C9EFF"/>
        </g>
        <!-- Awan piksel tengah -->
        <g fill="#E5B8F4">
            <rect x="550" y="55" width="66" height="10"/>
            <rect x="565" y="47" width="34" height="10"/>
            <rect x="542" y="63" width="82" height="7" fill="#8C9EFF"/>
        </g>
        <!-- Awan piksel kanan -->
        <g fill="#E5B8F4">
            <rect x="1030" y="72" width="84" height="12"/>
            <rect x="1048" y="60" width="46" height="14"/>
            <rect x="1018" y="82" width="106" height="8" fill="#8C9EFF"/>
        </g>

        <!-- Kaktus kiri -->
        <g>
            <rect x="122" y="210" width="20" height="120" fill="#2ECC71"/>
            <rect x="126" y="210" width="6" height="120" fill="#7BED9F"/>
            <rect x="96" y="235" width="26" height="16" fill="#2ECC71"/>
            <rect x="96" y="215" width="14" height="24" fill="#2ECC71"/>
            <rect x="142" y="248" width="24" height="16" fill="#2ECC71"/>
            <rect x="152" y="226" width="14" height="26" fill="#2ECC71"/>
        </g>

        <!-- Kaktus kanan -->
        <g>
            <rect x="1058" y="210" width="20" height="120" fill="#2ECC71"/>
            <rect x="1062" y="210" width="6" height="120" fill="#7BED9F"/>
            <rect x="1034" y="245" width="24" height="16" fill="#2ECC71"/>
            <rect x="1034" y="224" width="14" height="25" fill="#2ECC71"/>
            <rect x="1078" y="232" width="26" height="16" fill="#2ECC71"/>
            <rect x="1090" y="212" width="14" height="24" fill="#2ECC71"/>
        </g>

        <!-- Batu piksel -->
        <polygon points="210,330 245,295 285,295 315,330" fill="#6C7A9C"/>
        <polygon points="245,295 275,295 290,312 235,312" fill="#95A5C6"/>
        <polygon points="885,330 920,295 960,295 990,330" fill="#6C7A9C"/>
        <polygon points="920,295 950,295 965,312 910,312" fill="#95A5C6"/>

        <!-- Lapisan rumput piksel -->
        <rect x="0" y="325" width="1200" height="14" fill="#2ED573"/>
        <rect x="0" y="339" width="1200" height="18" fill="#1E905A"/>
        <rect x="0" y="357" width="1200" height="63" fill="#132A3E"/>

        <!-- Gradasi halus ke warna latar halaman -->
        <rect x="0" y="250" width="1200" height="170" fill="url(#pvFadeBottom)"/>
    </svg>
    """

    st.markdown(
        f"""
        <div class="pv-arcade-hero-wrap">
            {scenery_svg}
            <div class="pv-arcade-content">
                <div class="pv-arcade-hud">
                    <span class="pv-hud-hearts">♥ ♥ ♥</span>
                    <span class="pv-hud-coins">🪙 x 3</span>
                </div>
                <div class="pv-arcade-title">PIXELVAULT</div>
                <div class="pv-arcade-subtitle">{subtitle}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Menu pilihan bertumpuk di dalam area banner yang bisa diklik
    menu_items = [
        ("overview", "OVERVIEW"),
        ("game_collection", "GAME COLLECTION"),
        ("sorting_searching", "SORTING & SEARCHING"),
        ("tree_explorer", "TREE EXPLORER"),
    ]

    _, center_col, _ = st.columns([1.4, 1.2, 1.4])
    with center_col:
        st.markdown('<div class="pv-banner-menu">', unsafe_allow_html=True)
        for key, label in menu_items:
            is_active = key == active_page
            display_label = f"▶  {label}  ◀" if is_active else label
            if st.button(
                display_label,
                key=f"banner_nav_{active_page}_{key}",
                type="primary" if is_active else "secondary",
                use_container_width=True,
            ):
                if not is_active and "pv_pages" in st.session_state:
                    st.switch_page(st.session_state["pv_pages"][key])
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div style='height: 36px'></div>", unsafe_allow_html=True)


def show_page_header(title, subtitle):
    """Fallback header untuk halaman lain sebelum diperbarui."""
    html = f"""
    <div class="pv-stat-card" style="margin-bottom: 18px;">
        <div class="pv-stat-label">PIXELVAULT / GAME DATA CENTER</div>
        <div class="pv-stat-value" style="font-size: 1.25rem;">{title}</div>
        <div class="pv-stat-description">{subtitle}</div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)
