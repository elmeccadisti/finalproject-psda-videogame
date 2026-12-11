from collections import deque
import numpy as np
import pandas as pd

K = 8  

class GameGraph:
    def __init__(self):
        # nama game -> {nama tetangga: bobot}
        self.adj = {}

    def add_edge(self, a, b, weight):
        if a == b:
            return
        self.adj.setdefault(a, {})[b] = weight
        self.adj.setdefault(b, {})[a] = weight

    def recommend(self, name, limit=6):
        visited = {name}
        queue = deque([name])
        hasil = []

        while queue and len(hasil) < limit:
            current = queue.popleft()
            tetangga = sorted(
                self.adj.get(current, {}).items(),
                key=lambda item: -item[1],
            )

            for game, _ in tetangga:
                if game not in visited:
                    visited.add(game)
                    hasil.append(game)
                    queue.append(game)

        return hasil[:limit]


def build_game_graph(games: pd.DataFrame, k: int = K) -> GameGraph:
    graph = GameGraph()
    games = games.drop_duplicates(subset="Name")

    for _, grup in games.groupby("Genre"):
        names = grup["Name"].to_numpy()
        publisher = grup["Publisher"].to_numpy()
        platform = grup["Platform"].to_numpy()
        # tahun kosong -> 0, otomatis dianggap jauh dari semua game lain
        year = pd.to_numeric(grup["Year"], errors="coerce").fillna(0).to_numpy(dtype=float)

        for i in range(len(names)):
            skor = 2 * (platform == platform[i])

            if publisher[i] != "Unknown":
                skor = skor + 3 * (publisher == publisher[i])

            skor = skor + np.clip(1 - np.abs(year - year[i]) / 10, 0, 1)
            skor[i] = -1  # jangan pilih diri sendiri

            for j in np.argsort(-skor, kind="stable")[:k]:
                graph.add_edge(str(names[i]), str(names[j]), float(skor[j]))

    return graph
