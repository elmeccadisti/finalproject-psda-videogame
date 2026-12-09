
import requests
import streamlit as st

from urllib.parse import quote
from concurrent.futures import ThreadPoolExecutor, as_completed


# =====================================
# CACHE CONFIGURATION
# =====================================
CACHE_TTL = 30 * 24 * 60 * 60
MAX_WORKERS = 6


# =====================================
# GET ONE GAME COVER
# =====================================
@st.cache_data(ttl=CACHE_TTL, show_spinner=False)
def get_game_cover(game_name):
    """
    Mengambil cover game dari SteamGridDB.
    Hasil pencarian disimpan dalam cache selama 30 hari.
    """

    if not game_name:
        return None

    try:
        api_key = st.secrets["STEAMGRIDDB_API_KEY"]
    except Exception:
        return None

    headers = {
        "Authorization": f"Bearer {api_key}"
    }

    try:
        # Cari game
        search_url = (
            "https://www.steamgriddb.com/api/v2/search/autocomplete/"
            + quote(str(game_name), safe="")
        )

        response = requests.get(
            search_url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        games = response.json().get("data", [])

        if not games:
            return None

        # Cocokkan nama game
        normalized_name = str(game_name).strip().casefold()

        matched_game = next(
            (
                game for game in games
                if str(game.get("name", "")).strip().casefold()
                == normalized_name
            ),
            games[0]
        )

        game_id = matched_game.get("id")

        if not game_id:
            return None

        # Ambil cover portrait
        cover_endpoint = (
            f"https://www.steamgriddb.com/api/v2/grids/game/{game_id}"
        )

        cover_response = requests.get(
            cover_endpoint,
            headers=headers,
            params={
                "dimensions": "600x900",
                "types": "static"
            },
            timeout=15
        )

        cover_response.raise_for_status()

        covers = cover_response.json().get("data", [])

        if not covers:
            return None

        return covers[0].get("url")

    except (
        requests.RequestException,
        ValueError,
        TypeError,
        KeyError
    ):
        return None


# =====================================
# GET MULTIPLE GAME COVERS
# =====================================
def get_game_covers(game_names):
    """
    Mengambil beberapa cover secara paralel.

    Cover yang sudah pernah diambil akan menggunakan
    cache get_game_cover(), sehingga tidak perlu
    mengulang permintaan API selama cache berlaku.
    """

    unique_names = list(dict.fromkeys(
        str(name).strip()
        for name in game_names
        if name and str(name).strip()
    ))

    cover_results = {}

    if not unique_names:
        return cover_results

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:

        futures = {
            executor.submit(get_game_cover, name): name
            for name in unique_names
        }

        for future in as_completed(futures):

            game_name = futures[future]

            try:
                cover_results[game_name] = future.result()

            except Exception:
                cover_results[game_name] = None

    return cover_results
