
import requests
import streamlit as st
from urllib.parse import quote


@st.cache_data(ttl=86400, show_spinner=False)
def get_game_cover(game_name):
    """
    Mengambil cover game dari SteamGridDB API.
    Cache berlaku selama 24 jam.
    """

    # Ambil API key
    try:
        api_key = st.secrets["STEAMGRIDDB_API_KEY"]
    except Exception:
        return None

    headers = {
        "Authorization": f"Bearer {api_key}"
    }

    try:
        # =========================
        # SEARCH GAME
        # =========================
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

        # Prioritaskan judul yang sama persis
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

        # =========================
        # GET GAME COVER
        # =========================
        cover_url = (
            f"https://www.steamgriddb.com/api/v2/grids/game/{game_id}"
        )

        cover_response = requests.get(
            cover_url,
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
