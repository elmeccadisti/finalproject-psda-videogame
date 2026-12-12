
import streamlit as st


def apply_retro_style():
    css = """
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

@keyframes pvGridDrift {
    0% { background-position: 0 0, 0 0; }
    100% { background-position: 64px 64px, -64px 64px; }
}

@keyframes pvFloat {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-4px); }
}

@keyframes pvPulse {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.1); }
}

@keyframes pvCursorBlink {
    0%, 49% { opacity: 1; }
    50%, 100% { opacity: 0.72; }
}

@keyframes pvCloudMove {
    0% { transform: translateX(-12px); }
    50% { transform: translateX(12px); }
    100% { transform: translateX(-12px); }
}

/* =====================================
   MAIN BACKGROUND + MOVING PIXEL GRID
===================================== */

.stApp {
    background-color: var(--pv-bg);
    background-image:
        radial-gradient(rgba(122, 149, 255, 0.16) 1.5px, transparent 1.5px),
        radial-gradient(rgba(255, 216, 77, 0.1) 1.5px, transparent 1.5px);
    background-size: 64px 64px;
    background-position: 0 0, 32px 32px;
    animation: pvGridDrift 24s linear infinite;
    color: var(--pv-white);
    font-family: 'VT323', monospace;
    overflow-x: hidden;
}

/* CRT Scanlines tipis di seluruh layar */
.stApp::after {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 9999;
    background: repeating-linear-gradient(
        0deg,
        rgba(0, 0, 0, 0) 0px,
        rgba(0, 0, 0, 0) 2px,
        rgba(8, 9, 20, 0.16) 3px,
        rgba(8, 9, 20, 0.16) 4px
    );
}

.stApp p,
.stApp label,
.stApp li,
.stApp span {
    font-family: 'VT323', monospace;
}

.block-container {
    max-width: 1320px;
    padding-top: 0.5rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    font-family: 'Press Start 2P', monospace !important;
    color: var(--pv-white) !important;
    line-height: 1.7 !important;
}

h1 {
    font-size: 1.5rem !important;
    text-shadow: 3px 3px 0 #1C2766;
}

h2, h3,
[data-testid="stSubheader"],
[data-testid="stHeading"] h2,
[data-testid="stHeading"] h3 {
    font-family: 'Press Start 2P', monospace !important;
    font-size: 1.05rem !important;
    color: var(--pv-yellow) !important;
    text-shadow: 2px 2px 0 #1B2359;
    line-height: 1.7 !important;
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
   FULL-BLEED ARCADE HERO BANNER
===================================== */

.pv-arcade-hero-wrap {
    position: relative;
    width: 100vw;
    margin-left: calc(50% - 50vw);
    border: none !important;
    border-radius: 0 !important;
    background: linear-gradient(
        180deg,
        #0D0F2B 0%,
        #1F246B 25%,
        #3544A8 58%,
        #222E78 82%,
        #080914 100%
    );
    overflow: hidden;
    padding: 26px 24px 245px 24px;
    margin-top: -0.5rem;
    margin-bottom: -220px;
    text-align: center;
}

.pv-arcade-hud {
    max-width: 1320px;
    margin: 0 auto;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0 16px 12px 16px;
    font-family: 'Press Start 2P', monospace;
    font-size: 0.78rem;
}

.pv-hud-hearts {
    display: inline-block;
    color: #FF4D79;
    letter-spacing: 4px;
    text-shadow: 2px 2px 0 #13163B;
    animation: pvPulse 1.8s ease-in-out infinite;
}

.pv-hud-coins {
    display: inline-block;
    color: var(--pv-yellow);
    text-shadow: 2px 2px 0 #13163B;
    animation: pvFloat 2.2s ease-in-out infinite;
}

.pv-arcade-title {
    font-family: 'Press Start 2P', monospace !important;
    font-size: 2.45rem;
    color: #FFFFFF;
    letter-spacing: 3px;
    text-shadow:
        4px 4px 0 #131845,
        -2px -2px 0 #2D3FA3,
        0 0 22px rgba(122, 149, 255, 0.45);
    margin: 8px 0 10px 0;
}

.pv-arcade-subtitle {
    font-family: 'VT323', monospace !important;
    font-size: 1.45rem;
    color: #E2E6FF;
    text-shadow: 1px 1px 0 #131845;
    margin-bottom: 8px;
}

.pv-arcade-scenery {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 0;
}

.pv-cloud-drift {
    animation: pvCloudMove 9s ease-in-out infinite;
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
    font-size: 1.05rem !important;
    letter-spacing: 2px !important;
    padding: 6px 12px !important;
    min-height: 38px !important;
    color: rgba(240, 244, 255, 0.82) !important;
    text-shadow: 2px 2px 0 #131845 !important;
    transition: transform 0.14s ease, color 0.14s ease !important;
}

[data-testid="stMainBlockContainer"] [data-testid="stHorizontalBlock"]:first-of-type .stButton > button:hover {
    background: rgba(12, 16, 44, 0.35) !important;
    color: #FFFFFF !important;
    transform: scale(1.04);
}

[data-testid="stMainBlockContainer"] [data-testid="stHorizontalBlock"]:first-of-type .stButton > button[kind="primary"] {
    font-size: 1.12rem !important;
    color: var(--pv-yellow) !important;
    text-shadow:
        3px 3px 0 #131845,
        0 0 14px rgba(255, 216, 77, 0.75) !important;
    animation: pvCursorBlink 1.1s steps(2, start) infinite;
}

/* =====================================
   PIXEL-BEVELED KPI CARDS + HOVER LIFT
===================================== */

.pv-stat-card {
    background: linear-gradient(180deg, #131836 0%, #0E1229 100%);
    border: 3px solid var(--pv-blue);
    border-radius: 6px;
    padding: 18px 20px;
    min-height: 122px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    box-shadow:
        inset 0 0 0 2px #1D2763,
        0 4px 0 #1A2359;
    transition: transform 0.16s ease, box-shadow 0.16s ease, border-color 0.16s ease;
}

.pv-stat-card:hover {
    transform: translateY(-4px);
    border-color: var(--pv-cyan);
    box-shadow:
        inset 0 0 0 2px #1D2763,
        0 8px 0 #1A2359,
        0 0 18px rgba(72, 230, 230, 0.25);
}

.pv-stat-card.primary {
    border: 4px solid var(--pv-yellow);
    background: linear-gradient(180deg, #1F2042 0%, #11142E 100%);
    padding: 24px 26px;
    min-height: 162px;
    box-shadow:
        inset 0 0 0 3px #5C4716,
        0 6px 0 #6B5114,
        0 0 26px rgba(255, 216, 77, 0.28);
}

.pv-stat-card.primary:hover {
    transform: translateY(-4px);
    border-color: #FFF0A6;
    box-shadow:
        inset 0 0 0 3px #5C4716,
        0 10px 0 #6B5114,
        0 0 32px rgba(255, 216, 77, 0.45);
}

.pv-stat-label {
    color: #8E9EFF;
    font-family: 'Press Start 2P', monospace !important;
    font-size: 0.56rem;
    line-height: 1.6;
    margin-bottom: 10px;
}

.pv-stat-card.primary .pv-stat-label {
    color: var(--pv-yellow);
    font-size: 0.72rem;
    margin-bottom: 14px;
}

.pv-stat-value {
    color: var(--pv-white);
    font-family: 'Press Start 2P', monospace !important;
    font-size: 1.35rem;
    line-height: 1.25;
}

.pv-stat-card.primary .pv-stat-value {
    color: var(--pv-yellow);
    font-size: 2.05rem;
    text-shadow: 3px 3px 0 #47360E;
}

.pv-stat-description {
    color: var(--pv-muted);
    font-family: 'VT323', monospace !important;
    font-size: 1.12rem;
    margin-top: 8px;
}

.pv-stat-card.primary .pv-stat-description {
    color: #E2E6FF;
    font-size: 1.25rem;
    margin-top: 12px;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #10142C !important;
    border: 3px solid var(--pv-blue) !important;
    border-radius: 6px !important;
    box-shadow:
        inset 0 0 0 2px #1C255E,
        0 4px 0 #182052 !important;
    transition: transform 0.16s ease, border-color 0.16s ease, box-shadow 0.16s ease !important;
}

[data-testid="stVerticalBlockBorderWrapper"]:hover {
    border-color: var(--pv-blue-bright) !important;
    box-shadow:
        inset 0 0 0 2px #263482,
        0 6px 0 #182052,
        0 0 18px rgba(75, 107, 255, 0.25) !important;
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
    font-size: 1.05rem;
    line-height: 1.7;
    margin: 14px 0 6px 0;
    text-shadow: 2px 2px 0 #1B2359;
}

.pv-section-description {
    color: var(--pv-muted);
    font-family: 'VT323', monospace !important;
    font-size: 1.25rem;
    margin-bottom: 12px;
}

.pv-pixel-divider {
    width: 100%;
    border-top: 2px dashed #2E3B85;
    margin: 24px 0;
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
    animation: pvPulse 1.8s ease-in-out infinite;
}

@media (max-width: 768px) {
    .pv-arcade-title {
        font-size: 1.4rem;
    }
    [data-testid="stMainBlockContainer"] [data-testid="stHorizontalBlock"]:first-of-type .stButton > button {
        font-size: 0.85rem !important;
    }
    .pv-stat-card.primary .pv-stat-value {
        font-size: 1.45rem;
    }
    .pv-section-title,
    h2, h3, [data-testid="stSubheader"] {
        font-size: 0.85rem !important;
    }
}
</style>
"""
    st.markdown(css, unsafe_allow_html=True)


def show_arcade_banner(
    active_page="overview",
    subtitle="Arsip penjualan video game dari 16.597 judul.",
):
    banner_html = f"""
<div class="pv-arcade-hero-wrap">
<svg class="pv-arcade-scenery" viewBox="0 0 1440 460" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="pvFadeBottom" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#080914" stop-opacity="0"/>
<stop offset="62%" stop-color="#080914" stop-opacity="0.12"/>
<stop offset="84%" stop-color="#080914" stop-opacity="0.72"/>
<stop offset="100%" stop-color="#080914" stop-opacity="1"/>
</linearGradient>
<linearGradient id="pvFadeTop" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#080914" stop-opacity="0.75"/>
<stop offset="100%" stop-color="#080914" stop-opacity="0"/>
</linearGradient>
</defs>
<rect x="0" y="0" width="1440" height="45" fill="url(#pvFadeTop)"/>
<rect x="300" y="95" width="6" height="6" fill="#FFFFFF"/>
<rect x="297" y="98" width="12" height="2" fill="#FFFFFF"/>
<rect x="302" y="92" width="2" height="12" fill="#FFFFFF"/>
<rect x="1020" y="68" width="6" height="6" fill="#FFFFFF"/>
<rect x="1017" y="71" width="12" height="2" fill="#FFFFFF"/>
<rect x="1022" y="65" width="2" height="12" fill="#FFFFFF"/>
<rect x="1140" y="110" width="4" height="4" fill="#FFD84D"/>
<rect x="440" y="195" width="4" height="4" fill="#FFD84D"/>
<g class="pv-cloud-drift" fill="#E5B8F4">
<rect x="110" y="62" width="76" height="12"/>
<rect x="126" y="52" width="44" height="12"/>
<rect x="98" y="70" width="98" height="8" fill="#8C9EFF"/>
</g>
<g class="pv-cloud-drift" fill="#E5B8F4">
<rect x="680" y="55" width="70" height="10"/>
<rect x="696" y="47" width="38" height="10"/>
<rect x="670" y="63" width="90" height="7" fill="#8C9EFF"/>
</g>
<g class="pv-cloud-drift" fill="#E5B8F4">
<rect x="1230" y="72" width="88" height="12"/>
<rect x="1248" y="60" width="50" height="14"/>
<rect x="1218" y="82" width="112" height="8" fill="#8C9EFF"/>
</g>
<g>
<rect x="165" y="225" width="22" height="135" fill="#2ECC71"/>
<rect x="169" y="225" width="6" height="135" fill="#7BED9F"/>
<rect x="137" y="250" width="28" height="16" fill="#2ECC71"/>
<rect x="137" y="230" width="15" height="24" fill="#2ECC71"/>
<rect x="187" y="264" width="26" height="16" fill="#2ECC71"/>
<rect x="198" y="242" width="15" height="26" fill="#2ECC71"/>
</g>
<g>
<rect x="1255" y="225" width="22" height="135" fill="#2ECC71"/>
<rect x="1259" y="225" width="6" height="135" fill="#7BED9F"/>
<rect x="1229" y="260" width="26" height="16" fill="#2ECC71"/>
<rect x="1229" y="239" width="15" height="25" fill="#2ECC71"/>
<rect x="1277" y="248" width="28" height="16" fill="#2ECC71"/>
<rect x="1290" y="228" width="15" height="24" fill="#2ECC71"/>
</g>
<polygon points="265,358 300,320 342,320 374,358" fill="#6C7A9C"/>
<polygon points="300,320 332,320 348,338 290,338" fill="#95A5C6"/>
<polygon points="1065,358 1100,320 1142,320 1174,358" fill="#6C7A9C"/>
<polygon points="1100,320 1132,320 1148,338 1090,338" fill="#95A5C6"/>
<rect x="0" y="354" width="1440" height="14" fill="#2ED573"/>
<rect x="0" y="368" width="1440" height="18" fill="#1E905A"/>
<rect x="0" y="386" width="1440" height="74" fill="#112438"/>
<rect x="0" y="270" width="1440" height="190" fill="url(#pvFadeBottom)"/>
</svg>
<div class="pv-arcade-content">
<div class="pv-arcade-hud">
<span class="pv-hud-hearts">♥ ♥ ♥</span>
<span class="pv-hud-coins">🪙 x 3</span>
</div>
<div class="pv-arcade-title">PIXELVAULT</div>
<div class="pv-arcade-subtitle">{subtitle}</div>
</div>
</div>
"""
    st.markdown(banner_html, unsafe_allow_html=True)

    # =====================================
    # BANNER NAVIGATION
    # =====================================

    menu_items = [
        ("overview", "OVERVIEW"),
        ("game_collection", "GAME COLLECTION"),
        ("sorting_searching", "SORTING & SEARCHING"),
        ("tree_explorer", "GAME EXPLORER"),
    ]

    _, center_col, _ = st.columns([0.9, 2.2, 0.9])

    with center_col:
        for key, label in menu_items:
            is_active = key == active_page
            display_label = (
                f"▶  {label}  ◀" if is_active else label
            )

            if st.button(
                display_label,
                key=f"banner_nav_{active_page}_{key}",
                type="primary" if is_active else "secondary",
                use_container_width=True,
            ):
                if (
                    not is_active
                    and "pv_pages" in st.session_state
                    and key in st.session_state["pv_pages"]
                ):
                    st.switch_page(
                        st.session_state["pv_pages"][key]
                    )

    st.markdown(
        "<div style='height: 44px'></div>",
        unsafe_allow_html=True,
    )


def show_page_header(title, subtitle):
    html = f"""
<div class="pv-stat-card" style="margin-bottom: 18px;">
<div class="pv-stat-label">PIXELVAULT / GAME DATA CENTER</div>
<div class="pv-stat-value" style="font-size: 1.25rem;">{title}</div>
<div class="pv-stat-description">{subtitle}</div>
</div>
"""
    st.markdown(html, unsafe_allow_html=True)
