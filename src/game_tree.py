"""
Tree untuk pencarian game yang mengerucut: Genre -> Platform -> Publisher.

Struktur:
    ROOT
    └── Genre            (level 1)
        └── Platform     (level 2)
            └── Publisher (level 3, daun: menyimpan posisi baris game)
"""
import pandas as pd

LEVELS = ("Genre", "Platform", "Publisher")


class TreeNode:
    def __init__(self, label):
        self.label = label
        self.children = {}   # label anak -> TreeNode
        self.rows = []       # posisi baris DataFrame (hanya terisi di daun)
        self.count = 0       # jumlah game di bawah node ini

    def get_or_add_child(self, label):
        if label not in self.children:
            self.children[label] = TreeNode(label)
        return self.children[label]


class GameTree:
    def __init__(self):
        self.root = TreeNode("ROOT")

    def insert(self, path, row):
        """Menyisipkan satu game mengikuti path (genre, platform, publisher)."""
        node = self.root
        node.count += 1

        for label in path:
            node = node.get_or_add_child(label)
            node.count += 1

        node.rows.append(row)

    def find(self, *path):
        """Menelusuri tree dari root. Mengembalikan None jika jalur tidak ada."""
        node = self.root

        for label in path:
            node = node.children.get(label)
            if node is None:
                return None

        return node

    def options(self, *path):
        """Daftar cabang (anak) dari sebuah node, diurutkan A-Z."""
        node = self.find(*path)
        return sorted(node.children) if node else []

    def collect_rows(self, *path):
        """DFS: mengumpulkan semua game di bawah node yang dipilih."""
        start = self.find(*path)
        if start is None:
            return []

        rows = []
        stack = [start]

        while stack:
            node = stack.pop()
            rows.extend(node.rows)
            stack.extend(node.children.values())

        return sorted(rows)


def build_game_tree(df: pd.DataFrame) -> GameTree:
    """Membangun tree dari dataset. Kompleksitas O(n)."""
    tree = GameTree()
    columns = [df[level].tolist() for level in LEVELS]

    for row, values in enumerate(zip(*columns)):
        path = tuple("Unknown" if pd.isna(v) else str(v) for v in values)
        tree.insert(path, row)

    return tree
