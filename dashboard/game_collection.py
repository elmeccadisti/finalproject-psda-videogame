
import json

import streamlit as st
import streamlit.components.v1 as components

from src.sorting_sales import quick_sort_sales
from src.steamgriddb import get_game_covers
from dashboard.layout import show_page_header


PAGE_SIZE = 20


def _get_unique_games(df):
    """Mengambil game unik berdasarkan Global_Sales tertinggi."""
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
            padding: 8px 5px 16px;
            scroll-behavior: smooth;
            scroll-snap-type: x mandatory;
            scrollbar-width: thin;
            scrollbar-color: #64748b #1e293b;
            cursor: grab;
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

        /* DETAIL PANEL */

        .detail-panel {
            margin-top: 12px;
            padding: 17px;
            min-height: 205px;
            background: linear-gradient(145deg, #1e293b, #172338);
            border: 1px solid #475569;
            border-radius: 12px;
        }

        .detail-title {
            color: #c4b5fd;
            font-size: 19px;
            font-weight: bold;
            margin-bottom: 5px;
        }

        .detail-subtitle {
            color: #94a3b8;
            font-size: 11px;
            margin-bottom: 15px;
        }

        .detail-grid {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 9px;
        }

        .detail-item {
            padding: 10px;
            border-radius: 7px;
            background: #273449;
            min-width: 0;
        }

        .detail-label {
            color: #94a3b8;
            font-size: 10px;
            margin-bottom: 5px;
        }

        .detail-value {
            color: #f1f5f9;
            font-size: 12px;
            font-weight: bold;
            overflow-wrap: anywhere;
        }

        .sales-heading {
            color: #c4b5fd;
            font-size: 11px;
            font-weight: bold;
            letter-spacing: 1px;
            margin: 14px 0 8px;
        }

        @media (max-width: 550px) {
            .detail-grid {
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }
        }
    </style>
    </head>

    <body>

        <p class="hint">
            Geser cover ke kanan atau kiri. Klik salah satu game untuk melihat detail.
        </p>

        <div class="carousel-wrapper">

            <button class="arrow arrow-left"
                onclick="scrollCarousel(-1)">‹</button>

            <button class="arrow arrow-right"
                onclick="scrollCarousel(1)">›</button>

            <div class="carousel" id="carousel"></div>

        </div>

        <div class="detail-panel" id="detail-panel">
            <div class="detail-title">🎮 Game Details</div>
            <div class="detail-subtitle">
                Pilih salah satu cover game di atas untuk melihat informasi lengkapnya.
            </div>
        </div>

        <script>
            const games = __GAME_DATA__;

            const carousel = document.getElementById("carousel");
            const detailPanel = document.getElementById("detail-panel");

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
                    left: direction * 480,
                    behavior: "smooth"
                });
            }

            function showDetails(index) {
                const game = games[index];

                const information = [
                    ["Rank", game.rank],
                    ["Platform", game.platform],
                    ["Release Year", game.year],
                    ["Genre", game.genre],
                    ["Publisher", game.publisher],
                ];

                const sales = [
                    ["North America", game.na_sales],
                    ["Europe", game.eu_sales],
                    ["Japan", game.jp_sales],
                    ["Other Regions", game.other_sales],
                    ["Global Sales", game.global_sales],
                ];

                detailPanel.innerHTML = `
                    <div class="detail-title">
                        ${safeText(game.name)}
                    </div>

                    <div class="detail-subtitle">
                        GAME INFORMATION
                    </div>

                    <div class="detail-grid">
                        ${information.map(([label, value]) => `
                            <div class="detail-item">
                                <div class="detail-label">
                                    ${safeText(label)}
                                </div>
                                <div class="detail-value">
                                    ${safeText(value)}
                                </div>
                            </div>
                        `).join("")}
                    </div>

                    <div class="sales-heading">
                        SALES PERFORMANCE
                    </div>

                    <div class="detail-grid">
                        ${sales.map(([label, value]) => `
                            <div class="detail-item">
                                <div class="detail-label">
                                    ${safeText(label)}
                                </div>
                                <div class="detail-value">
                                    ${safeText(value)}
                                </div>
                            </div>
                        `).join("")}
                    </div>
                `;
            }

            // Mouse drag support
            let isDown = false;
            let startX = 0;
            let scrollLeft = 0;
            let moved = false;

            carousel.addEventListener("mousedown", (event) => {
                isDown = true;
                moved = false;
                startX = event.pageX;
                scrollLeft = carousel.scrollLeft;
                carousel.style.cursor = "grabbing";
            });

            window.addEventListener("mouseup", () => {
                isDown = false;
                carousel.style.cursor = "grab";
            });

            carousel.addEventListener("mousemove", (event) => {
                if (!isDown) return;

                const distance = event.pageX - startX;

                if (Math.abs(distance) > 5) {
                    moved = true;
                }

                if (moved) {
                    event.preventDefault();
                    carousel.scrollLeft = scrollLeft - distance;
                }
            });

            carousel.addEventListener("click", (event) => {
                if (moved) {
                    event.stopPropagation();
                    moved = false;
                }
            }, true);

            renderCards();
        </script>

    </body>
    </html>
    """

    html_code = html_code.replace("__GAME_DATA__", json_data)

    components.html(
        html_code,
        height=620,
        scrolling=False,
    )


def show_top_100_collection(df):
    """Menampilkan 10 game terlaris di halaman Overview."""
    st.subheader("🏆 Top 10 Best-Selling Games")
    st.caption(
        "Sepuluh game dengan Global Sales tertinggi. "
        "Klik cover untuk melihat informasi dan performa penjualannya."
    )

    unique_games = _get_unique_games(df).head(10)

    if unique_games.empty:
        st.info("Tidak ada data game untuk ditampilkan.")
        return

    _render_carousel(unique_games)


def show_game_collection(df):
    """Menampilkan koleksi game dengan pagination."""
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
