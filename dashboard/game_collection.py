
import html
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
        return f"{float(value):,.2f} juta"
    except (TypeError, ValueError):
        return "-"


def _prepare_games(games, cover_map):
    """Menyiapkan data game untuk ditampilkan di carousel."""
    result = []

    for _, game in games.iterrows():
        name = str(game.get("Name", "Unknown"))
        cover = cover_map.get(name)

        result.append({
            "name": name,
            "cover": cover or "",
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

    return result


def _render_carousel(games):
    """Menampilkan carousel horizontal dengan modal detail."""
    names = games["Name"].astype(str).tolist()

    with st.spinner("Menyiapkan cover game..."):
        cover_map = get_game_covers(names)

    game_data = _prepare_games(games, cover_map)

    # Mengamankan data JSON sebelum dimasukkan ke HTML.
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
            padding: 8px 2px 16px;
            background: transparent;
            color: #f4f4f4;
            font-family: Arial, sans-serif;
        }

        .carousel-wrapper {
            position: relative;
            width: 100%;
        }

        .carousel {
            display: flex;
            gap: 18px;
            overflow-x: auto;
            overflow-y: hidden;
            scroll-behavior: smooth;
            padding: 8px 4px 18px;
            scrollbar-width: thin;
            scrollbar-color: #777 #252525;
            cursor: grab;
        }

        .carousel:active {
            cursor: grabbing;
        }

        .carousel::-webkit-scrollbar {
            height: 8px;
        }

        .carousel::-webkit-scrollbar-track {
            background: #252525;
            border-radius: 10px;
        }

        .carousel::-webkit-scrollbar-thumb {
            background: #777;
            border-radius: 10px;
        }

        .game-card {
            flex: 0 0 170px;
            width: 170px;
            cursor: pointer;
            transition: transform 0.2s ease;
        }

        .game-card:hover {
            transform: translateY(-7px) scale(1.025);
        }

        .cover {
            width: 170px;
            height: 245px;
            object-fit: cover;
            border-radius: 9px;
            background: #292929;
            border: 1px solid #444;
            display: block;
        }

        .no-cover {
            width: 170px;
            height: 245px;
            border-radius: 9px;
            background: linear-gradient(145deg, #252547, #15151f);
            border: 1px solid #444;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 12px;
            color: #aaa;
            font-size: 13px;
        }

        .game-name {
            margin-top: 9px;
            font-size: 13px;
            line-height: 1.4;
            font-weight: bold;
            color: #f4f4f4;
            min-height: 36px;
            overflow-wrap: anywhere;
        }

        .game-sales {
            color: #aaa;
            font-size: 11px;
            margin-top: 4px;
        }

        .arrow {
            position: absolute;
            z-index: 5;
            top: 105px;
            width: 38px;
            height: 48px;
            border: none;
            border-radius: 7px;
            background: rgba(20, 20, 20, 0.88);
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

        .hint {
            color: #999;
            font-size: 11px;
            margin: 0 4px 5px;
        }

        .modal-backdrop {
            display: none;
            position: fixed;
            z-index: 20;
            inset: 0;
            background: rgba(0, 0, 0, 0.82);
            align-items: center;
            justify-content: center;
            padding: 12px;
        }

        .modal {
            position: relative;
            width: min(600px, 100%);
            max-height: 90vh;
            overflow-y: auto;
            background: #191923;
            border: 1px solid #51447e;
            border-radius: 14px;
            padding: 22px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.5);
        }

        .modal-close {
            position: absolute;
            top: 10px;
            right: 14px;
            border: none;
            background: transparent;
            color: white;
            font-size: 27px;
            cursor: pointer;
        }

        .modal h2 {
            margin: 0 35px 18px 0;
            color: #c7b8ff;
            font-size: 21px;
        }

        .detail-grid {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 10px;
        }

        .detail-item {
            padding: 11px;
            background: #252532;
            border-radius: 8px;
            min-width: 0;
        }

        .detail-label {
            color: #aaa;
            font-size: 11px;
            margin-bottom: 5px;
        }

        .detail-value {
            color: #fff;
            font-size: 13px;
            font-weight: bold;
            overflow-wrap: anywhere;
        }

        .sales-title {
            color: #c7b8ff;
            margin: 20px 0 10px;
            font-size: 14px;
        }

        @media (max-width: 500px) {
            .game-card, .cover, .no-cover {
                width: 145px;
            }

            .game-card {
                flex-basis: 145px;
            }

            .cover, .no-cover {
                height: 210px;
            }

            .detail-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
    </head>
    <body>
        <div class="carousel-wrapper">
            <p class="hint">Geser ke kanan atau kiri untuk melihat game lainnya · Klik cover untuk detail</p>
            <button class="arrow arrow-left" onclick="scrollCarousel(-1)">‹</button>
            <button class="arrow arrow-right" onclick="scrollCarousel(1)">›</button>
            <div class="carousel" id="carousel"></div>
        </div>

        <div class="modal-backdrop" id="backdrop" onclick="closeOutside(event)">
            <div class="modal">
                <button class="modal-close" onclick="closeModal()">×</button>
                <div id="modal-content"></div>
            </div>
        </div>

        <script>
            const games = __GAME_DATA__;

            const carousel = document.getElementById("carousel");
            const backdrop = document.getElementById("backdrop");
            const modalContent = document.getElementById("modal-content");

            function safeText(value) {
                const element = document.createElement("div");
                element.textContent = value ?? "-";
                return element.innerHTML;
            }

            function renderCards() {
                carousel.innerHTML = games.map((game, index) => {
                    const cover = game.cover
                        ? `<img class="cover" src="${safeText(game.cover)}" alt="${safeText(game.name)}" loading="lazy">`
                        : `<div class="no-cover">🎮<br>${safeText(game.name)}</div>`;

                    return `
                        <div class="game-card" onclick="showDetails(${index})">
                            ${cover}
                            <div class="game-name">${safeText(game.name)}</div>
                            <div class="game-sales">Global: ${safeText(game.global_sales)}</div>
                        </div>
                    `;
                }).join("");
            }

            function scrollCarousel(direction) {
                carousel.scrollBy({
                    left: direction * 650,
                    behavior: "smooth"
                });
            }

            function showDetails(index) {
                const game = games[index];

                const fields = [
                    ["Rank", game.rank],
                    ["Platform", game.platform],
                    ["Year", game.year],
                    ["Genre", game.genre],
                    ["Publisher", game.publisher]
                ];

                const sales = [
                    ["North America", game.na_sales],
                    ["Europe", game.eu_sales],
                    ["Japan", game.jp_sales],
                    ["Other Regions", game.other_sales],
                    ["Global Sales", game.global_sales]
                ];

                modalContent.innerHTML = `
                    <h2>${safeText(game.name)}</h2>
                    <div class="detail-grid">
                        ${fields.map(([label, value]) => `
                            <div class="detail-item">
                                <div class="detail-label">${safeText(label)}</div>
                                <div class="detail-value">${safeText(value)}</div>
                            </div>
                        `).join("")}
                    </div>
                    <div class="sales-title">SALES PERFORMANCE</div>
                    <div class="detail-grid">
                        ${sales.map(([label, value]) => `
                            <div class="detail-item">
                                <div class="detail-label">${safeText(label)}</div>
                                <div class="detail-value">${safeText(value)}</div>
                            </div>
                        `).join("")}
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
                if (event.key === "Escape") closeModal();
            });

            // Mendukung drag dengan mouse.
            let isDown = false;
            let startX;
            let scrollLeft;

            carousel.addEventListener("mousedown", (event) => {
                isDown = true;
                startX = event.pageX - carousel.offsetLeft;
                scrollLeft = carousel.scrollLeft;
            });

            carousel.addEventListener("mouseleave", () => {
                isDown = false;
            });

            carousel.addEventListener("mouseup", () => {
                isDown = false;
            });

            carousel.addEventListener("mousemove", (event) => {
                if (!isDown) return;
                event.preventDefault();
                const x = event.pageX - carousel.offsetLeft;
                carousel.scrollLeft = scrollLeft - (x - startX);
            });

            renderCards();
        </script>
    </body>
    </html>
    """

    html_code = html_code.replace("__GAME_DATA__", json_data)

    components.html(
        html_code,
        height=365,
        scrolling=False,
    )


def show_top_100_collection(df):
    st.subheader("🏆 Top 100 Best-Selling Games")
    st.caption(
        "100 game dengan penjualan global tertinggi. "
        "Pilih cover untuk melihat informasi detail."
    )

    unique_games = _get_unique_games(df).head(100)

    if unique_games.empty:
        st.info("Tidak ada data game untuk ditampilkan.")
        return

    total_pages = (len(unique_games) + PAGE_SIZE - 1) // PAGE_SIZE

    if "top100_page" not in st.session_state:
        st.session_state.top100_page = 1

    if st.session_state.top100_page > total_pages:
        st.session_state.top100_page = 1

    selected_page = st.select_slider(
        "Pilih kelompok game",
        options=list(range(1, total_pages + 1)),
        value=st.session_state.top100_page,
        format_func=lambda page: (
            f"Game {(page - 1) * PAGE_SIZE + 1}–"
            f"{min(page * PAGE_SIZE, len(unique_games))}"
        ),
        key="top100_page_selector",
    )

    st.session_state.top100_page = selected_page

    start = (selected_page - 1) * PAGE_SIZE
    end = start + PAGE_SIZE

    _render_carousel(unique_games.iloc[start:end])


def show_game_collection(df):
    show_page_header(
        "Game Collection",
        "Explore video games ranked by global sales.",
    )

    unique_games = _get_unique_games(df)

    st.subheader("🎮 Complete Game Collection")
    st.caption(f"Total game titles: {len(unique_games):,}")

    _render_carousel(unique_games.head(100))
