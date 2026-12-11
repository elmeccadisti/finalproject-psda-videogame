import pandas as pd


def _normalize_text(value):
    """Normalisasi teks sebelum hashing agar konsisten (trim + casefold)."""
    if value is None or pd.isna(value):
        return None
    text = str(value).strip()
    if not text or text.casefold() == "all":
        return None
    return text.casefold()


def _normalize_year(value):
    """Konversi Year (int/float/str) ke int. Kembalikan None jika NaN/tidak valid."""
    if value is None or isinstance(value, bool) or pd.isna(value):
        return None
    if isinstance(value, str) and value.strip().casefold() in {"", "all", "na", "n/a"}:
        return None
    try:
        num = float(value)
    except (TypeError, ValueError):
        return None
    if not num.is_integer():
        return None
    return int(num)


def normalize_filter_values(selection, is_year=False):
    """
    Ubah input dropdown (None, 'All', nilai tunggal, atau list/set/tuple)
    menjadi tuple yang hashable.
    Contoh:
      - 'All' atau [] -> ()
      - 'Action'      -> ('action',)
      - [2006.0, 2009] -> (2006, 2009)
    """
    if selection is None:
        return ()

    # Bungkus nilai tunggal menjadi tuple sementara
    if isinstance(selection, (list, tuple, set)):
        items = selection
    else:
        items = (selection,)

    normalized = []
    seen = set()
    for item in items:
        val = _normalize_year(item) if is_year else _normalize_text(item)
        if val is not None and val not in seen:
            seen.add(val)
            normalized.append(val)

    return tuple(normalized)


def build_filter_hash_index(df: pd.DataFrame) -> dict:
    """
    Membangun hash index (dict -> set of row positions) untuk Genre, Platform, dan Year.
    Kompleksitas build: O(n), sekali jalan di awal.
    """
    genre_index = {}
    platform_index = {}
    year_index = {}

    genre_labels = {}
    platform_labels = {}

    n_rows = len(df)
    all_positions = set(range(n_rows))

    genres = df["Genre"].tolist() if "Genre" in df.columns else [None] * n_rows
    platforms = df["Platform"].tolist() if "Platform" in df.columns else [None] * n_rows
    years = df["Year"].tolist() if "Year" in df.columns else [None] * n_rows

    for pos in range(n_rows):
        # 1. Index Genre
        g_raw = genres[pos]
        g_key = _normalize_text(g_raw)
        if g_key is not None:
            genre_index.setdefault(g_key, set()).add(pos)
            genre_labels.setdefault(g_key, str(g_raw).strip())

        # 2. Index Platform
        p_raw = platforms[pos]
        p_key = _normalize_text(p_raw)
        if p_key is not None:
            platform_index.setdefault(p_key, set()).add(pos)
            platform_labels.setdefault(p_key, str(p_raw).strip())

        # 3. Index Year
        y_key = _normalize_year(years[pos])
        if y_key is not None:
            year_index.setdefault(y_key, set()).add(pos)

    return {
        "genre_index": genre_index,
        "platform_index": platform_index,
        "year_index": year_index,
        "all_positions": all_positions,
        "options": {
            "genres": sorted(genre_labels.values()),
            "platforms": sorted(platform_labels.values()),
            "years": sorted(year_index.keys(), reverse=True),
        },
    }


def filter_with_hash_index(
    df: pd.DataFrame,
    index: dict,
    genre=None,
    platform=None,
    year=None,
) -> pd.DataFrame:
    """
    Filter DataFrame menggunakan hash index (O(1) lookup + set union/intersection).
    Mendukung: kosong/'All', single-select, maupun multi-select.
    """
    if df.empty:
        return df.copy()

    g_keys = normalize_filter_values(genre, is_year=False)
    p_keys = normalize_filter_values(platform, is_year=False)
    y_keys = normalize_filter_values(year, is_year=True)

    candidate_sets = []

    if g_keys:
        g_matched = set()
        for k in g_keys:
            g_matched |= index["genre_index"].get(k, set())
        candidate_sets.append(g_matched)

    if p_keys:
        p_matched = set()
        for k in p_keys:
            p_matched |= index["platform_index"].get(k, set())
        candidate_sets.append(p_matched)

    if y_keys:
        y_matched = set()
        for k in y_keys:
            y_matched |= index["year_index"].get(k, set())
        candidate_sets.append(y_matched)

    if not candidate_sets:
        matched_positions = sorted(index["all_positions"])
    else:
        # Irisan mulai dari set terkecil agar paling cepat
        candidate_sets.sort(key=len)
        result_set = candidate_sets[0].copy()
        for s in candidate_sets[1:]:
            result_set &= s
        matched_positions = sorted(result_set)

    return df.iloc[matched_positions].reset_index(drop=True)
