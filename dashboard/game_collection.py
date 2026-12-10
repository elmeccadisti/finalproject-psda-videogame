
import json

import streamlit as st
import streamlit.components.v1 as components

from src.sorting_sales import quick_sort_sales
from src.steamgriddb import get_game_covers
from dashboard.layout import show_page_header


PAGE_SIZE = 20


def _get_unique_games(df):
    ranked = quick_sort_sales(df)

    unique_games = ranked.drop_duplicates(
        subset=["Name"],
        keep="first",
    )

    return unique_games.reset_index(drop=True)


def _format_sales(value):
    try:
        return f"{float(value):,.2f} million"
    except (TypeError, ValueError):
        return "-"


def _render_carousel(games):
    names = games["Name"].astype(str).tolist()

    with st.spinner("Menyiapkan cover game..."):
        cover_map = get_game_covers(names)

    game_data = []

    for _, game in games.iterrows():
        name = str(game.get("Name", "Unknown"))

        game_data.append({
            "name": name,
            "cover": cover_map.get(name) or "",
            "rank": str(game.get("Rank", "-")),
            "platform": str(game.get("Platform", "-")),
            "year": str(game.get("Year", "-")),
            "genre": str(game.get("Genre", "-")),
            "publisher": str(game.get("Publisher", "-")),
            "na_sales": _format_sales(game.get("NA_Sales")),
            "eu_sales": _format_sales(game.get("EU_Sales")),
            "jp_sales": _format_sales(game.get("JP_Sales")),
            "other_sales": _format_sales(game.get("Other_Sales")),
            "global_sales": _format_sales(game.get("Global_Sales")),
        })

    json_data = json.dumps(game_data, ensure_ascii=False)
    json_data = (
        json_data
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )

    html_code = """
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="UTF-8">

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            padding: 8px 2px;
            background: transparent;
            color: #f1f5f9;
            font-family: Arial, sans-serif;
        }

        /* CAROUSEL */

        .hint {
            color: #94a3b8;
            font-size: 12px;
            margin: 0 0 8px 3px;
        }

        .carousel-wrapper {
            position: relative;
        }

        .carousel {
            display: flex;
            gap: 16px;
            overflow-x: auto;
            overflow-y: hidden;
            padding: 8px 5px 17px;
            scroll-behavior: smooth;
            scroll-snap-type: x proximity;
            scrollbar-width: thin;
            scrollbar-color: #64748b #1e293b;
            -webkit-overflow-scrolling: touch;
        }

        .carousel::-webkit-scrollbar {
            height: 7px;
        }

        .carousel::-webkit-scrollbar-track {
            background: #1e293b;
            border-radius: 10px;
        }

        .carousel::-webkit-scrollbar-thumb {
            background: #64748b;
            border-radius: 10px;
        }

        .game-card {
            flex: 0 0 150px;
            width: 150px;
            scroll-snap-align: start;
            cursor: pointer;
            transition: transform 0.2s ease;
            user-select: none;
        }

        .game-card:hover {
            transform: translateY(-5px);
        }

        .cover {
            width: 150px;
            height: 210px;
            object-fit: cover;
            border-radius: 9px;
            border: 1px solid #334155;
            background: #1e293b;
            display: block;
            pointer-events: none;
        }

        .no-cover {
            width: 150px;
            height: 210px;
            border-radius: 9px;
            background: #1e293b;
            border: 1px solid #334155;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 10px;
            color: #94a3b8;
            font-size: 13px;
        }

        .game-name {
            margin-top: 8px;
            font-size: 12px;
            line-height: 1.4;
            font-weight: bold;
            min-height: 34px;
            overflow-wrap: anywhere;
        }

        .game-sales {
            color: #94a3b8;
            font-size: 11px;
            margin-top: 3px;
        }

        .arrow {
            position: absolute;
            z-index: 3;
            top: 80px;
            width: 36px;
            height: 45px;
            border: none;
            border-radius: 7px;
            background: rgba(15, 23, 42, 0.9);
            color: white;
            font-size: 25px;
            cursor: pointer;
        }

        .arrow:hover {
            background: #6c4cff;
        }

        .arrow-left {
            left: 5px;
        }

        .arrow-right {
            right: 5px;
        }

        /* MODAL BACKGROUND */

        .modal-backdrop {
            display: none;
            position: fixed;
            inset: 0;
            z-index: 100;
            background: rgba(0, 0, 0, 0.78);
            align-items: center;
            justify-content: center;
            padding: 18px;
        }

        /* MODAL WINDOW */

        .modal {
            position: relative;
            width: 88%;
            max-width: 760px;
            max-height: 88%;
            overflow-y: auto;
            background: #151d2c;
            border: 1px solid #475569;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 15px 55px rgba(0,0,0,0.65);
            animation: modalAppear 0.22s ease;
        }

        @keyframes modalAppear {
            from {
                opacity: 0;
                transform: translateY(12px) scale(0.98);
            }
            to {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
        }

        .close-button {
            position: absolute;
            top: 13px;
            right: 16px;
            width: 34px;
            height: 34px;
            border: none;
            border-radius: 50%;
            background: #334155;
            color: white;
            font-size: 22px;
            cursor: pointer;
        }

        .close-button:hover {
            background: #ef4444;
        }

        /* GAME INFORMATION */

        .modal-header {
            display: flex;
            align-items: flex-start;
            gap: 23px;
            padding-right: 22px;
        }

        .modal-cover {
            flex: 0 0 175px;
            width: 175px;
            height: 245px;
            object-fit: cover;
            border-radius: 10px;
            background: #273449;
            border: 1px solid #475569;
        }

        .modal-cover-placeholder {
            flex: 0 0 175px;
            width: 175px;
            height: 245px;
            border-radius: 10px;
            background: #273449;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #94a3b8;
            text-align: center;
            padding: 12px;
        }

        .game-info {
            flex: 1;
            min-width: 0;
        }

        .game-title {
            color: #e2d9ff;
            font-size: 23px;
            line-height: 1.3;
            font-weight: bold;
            margin: 5px 0 12px;
            overflow-wrap: anywhere;
        }

        .rank-badge {
            display: inline-block;
            padding: 6px 10px;
            background: #312e81;
            color: #c4b5fd;
            border-radius: 6px;
            font-size: 11px;
            font-weight: bold;
            margin-bottom: 15px;
        }

        .info-line {
            color: #cbd5e1;
            font-size: 13px;
            line-height: 1.7;
            margin: 5px 0;
        }

        .info-line span {
            color: #94a3b8;
        }

        .sales-heading {
            margin: 23px 0 11px;
            color: #c4b5fd;
            font-size: 12px;
            font-weight: bold;
            letter-spacing: 1.2px;
        }

        .sales-grid {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 10px;
        }

        .sales-card {
            padding: 13px;
            background: #243147;
            border: 1px solid #334155;
            border-radius: 9px;
            min-width: 0;
        }

        .sales-label {
            color: #94a3b8;
            font-size: 11px;
            margin-bottom: 7px;
        }

        .sales-value {
            color: #f1f5f9;
            font-size: 16px;
            font-weight: bold;
            overflow-wrap: anywhere;
        }

        .global-sales {
            background: linear-gradient(135deg, #312e81, #4338ca);
            border-color: #6366f1;
        }

        .global-sales .sales-label {
            color: #c7d2fe;
        }

        .global-sales .sales-value {
            color: white;
            font-size: 19px;
        }

        @media (max-width: 550px) {
            .modal {
                width: 96%;
                padding: 18px;
            }

            .modal-header {
                flex-direction: column;
                gap: 14px;
            }

            .modal-cover,
            .modal-cover-placeholder {
                width: 125px;
                height: 175px;
                flex-basis: 175px;
            }

            .game-title {
                font-size: 19px;
            }

            .sales-grid {
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }
        }
    </style>
    </head>

    <body>

        <p class="hint">
            Geser ke kanan atau kiri. Klik cover untuk melihat detail game.
        </p>

        <div class="carousel-wrapper">

            <button class="arrow arrow-left"
                onclick="scrollCarousel(-1)">‹</button>

            <button class="arrow arrow-right"
                onclick="scrollCarousel(1)">›</button>

            <div class="carousel" id="carousel"></div>

        </div>

        <!-- MODAL -->

        <div class="modal-backdrop" id="modal-backdrop"
             onclick="closeOutside(event)">

            <div class="modal">

                <button class="close-button"
                    onclick="closeModal()">×</button>

                <div id="modal-content"></div>

            </div>
        </div>

        <script>
            const games = __GAME_DATA__;

            const carousel = document.getElementById("carousel");
            const backdrop = document.getElementById("modal-backdrop");
            const modalContent = document.getElementById("modal-content");

            function safeText(value) {
                const element = document.createElement("div");
                element.textContent = value ?? "-";
                return element.innerHTML;
            }

            function renderCards() {
                carousel.innerHTML = games.map((game, index) => {
                    const cover = game.cover
                        ? `<img class="cover"
                            src="${safeText(game.cover)}"
                            alt="${safeText(game.name)}"
                            loading="lazy">`
                        : `<div class="no-cover">🎮<br>${safeText(game.name)}</div>`;

                    return `
                        <div class="game-card"
                            onclick="showDetails(${index})">

                            ${cover}

                            <div class="game-name">
                                ${safeText(game.name)}
                            </div>

                            <div class="game-sales">
                                Global: ${safeText(game.global_sales)}
                            </div>

                        </div>
                    `;
                }).join("");
            }

            function scrollCarousel(direction) {
                carousel.scrollBy({
                    left: direction * 450,
                    behavior: "smooth"
                });
            }

            function showDetails(index) {
                const game = games[index];

                const cover = game.cover
                    ? `<img class="modal-cover"
                        src="${safeText(game.cover)}"
                        alt="${safeText(game.name)}">`
                    : `<div class="modal-cover-placeholder">
                        🎮<br>${safeText(game.name)}
                    </div>`;

                const sales = [
                    ["North America", game.na_sales],
                    ["Europe", game.eu_sales],
                    ["Japan", game.jp_sales],
                    ["Other Regions", game.other_sales],
                ];

                modalContent.innerHTML = `
                    <div class="modal-header">

                        ${cover}

                        <div class="game-info">

                            <div class="game-title">
                                ${safeText(game.name)}
                            </div>

                            <div class="rank-badge">
                                GLOBAL RANK #${safeText(game.rank)}
                            </div>

                            <div class="info-line">
                                <span>Platform:</span>
                                ${safeText(game.platform)}
                            </div>

                            <div class="info-line">
                                <span>Release Year:</span>
                                ${safeText(game.year)}
                            </div>

                            <div class="info-line">
                                <span>Genre:</span>
                                ${safeText(game.genre)}
                            </div>

                            <div class="info-line">
                                <span>Publisher:</span>
                                ${safeText(game.publisher)}
                            </div>

                        </div>
                    </div>

                    <div class="sales-heading">
                        REGIONAL SALES PERFORMANCE
                    </div>

                    <div class="sales-grid">

                        ${sales.map(([label, value]) => `
                            <div class="sales-card">
                                <div class="sales-label">
                                    ${safeText(label)}
                                </div>
                                <div class="sales-value">
                                    ${safeText(value)}
                                </div>
                            </div>
                        `).join("")}

                        <div class="sales-card global-sales">
                            <div class="sales-label">
                                GLOBAL SALES
                            </div>
                            <div class="sales-value">
                                ${safeText(game.global_sales)}
                            </div>
                        </div>

                    </div>
                `;

                backdrop.style.display = "flex";
            }

            function closeModal() {
                backdrop.style.display = "none";
            }

            function closeOutside(event) {
                if (event.target === backdrop) {
                    closeModal();
                }
            }

            document.addEventListener("keydown", function(event) {
                if (event.key === "Escape") {
                    closeModal();
                }
            });

            renderCards();
        </script>

    </body>
    </html>
    """

    html_code = html_code.replace("__GAME_DATA__", json_data)

    components.html(
        html_code,
        height=390,
        scrolling=False,
    )


def show_top_100_collection(df):
    st.subheader("🏆 Top 10 Best-Selling Games")
    st.caption(
        "Sepuluh game dengan Global Sales tertinggi. "
        "Klik cover untuk melihat informasi lengkap."
    )

    unique_games = _get_unique_games(df).head(10)

    if unique_games.empty:
        st.info("Tidak ada data game untuk ditampilkan.")
        return

    _render_carousel(unique_games)


def show_game_collection(df):
    show_page_header(
        "Game Collection",
        "Explore video games ranked by global sales.",
    )

    unique_games = _get_unique_games(df)

    st.subheader("🎮 Complete Game Collection")
    st.caption(f"Total game titles: {len(unique_games):,}")

    total_pages = (
        len(unique_games) + PAGE_SIZE - 1
    ) // PAGE_SIZE

    if total_pages == 0:
        st.info("Tidak ada data game.")
        return

    page = st.select_slider(
        "Pilih kelompok game",
        options=list(range(1, total_pages + 1)),
        format_func=lambda p: (
            f"Game {(p - 1) * PAGE_SIZE + 1}–"
            f"{min(p * PAGE_SIZE, len(unique_games))}"
        ),
        key="collection_page",
    )

    start = (page - 1) * PAGE_SIZE
    end = start + PAGE_SIZE

    _render_carousel(unique_games.iloc[start:end])
