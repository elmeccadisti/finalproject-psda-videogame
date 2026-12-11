import unittest
import pandas as pd

from src.game_tree import build_game_tree


class TestGameTree(unittest.TestCase):
    def setUp(self):
        self.df = pd.DataFrame(
            [
                ("Wii Sports", "Sports", "Wii", "Nintendo"),
                ("Wii Fit", "Sports", "Wii", "Nintendo"),
                ("FIFA", "Sports", "Wii", "EA"),
                ("Madden", "Sports", "PS2", "EA"),
                ("Mario Kart", "Racing", "Wii", "Nintendo"),
            ],
            columns=["Name", "Genre", "Platform", "Publisher"],
        )
        self.tree = build_game_tree(self.df)

    def _names(self, *path):
        return self.df.iloc[self.tree.collect_rows(*path)]["Name"].tolist()

    def test_options_follow_parent(self):
        self.assertEqual(self.tree.options(), ["Racing", "Sports"])
        self.assertEqual(self.tree.options("Sports"), ["PS2", "Wii"])
        self.assertEqual(self.tree.options("Racing"), ["Wii"])
        self.assertEqual(self.tree.options("Sports", "Wii"), ["EA", "Nintendo"])

    def test_results_narrow_at_each_level(self):
        self.assertEqual(len(self._names("Sports")), 4)
        self.assertEqual(self._names("Sports", "Wii"), ["Wii Sports", "Wii Fit", "FIFA"])
        self.assertEqual(
            self._names("Sports", "Wii", "Nintendo"), ["Wii Sports", "Wii Fit"]
        )

    def test_counts(self):
        self.assertEqual(self.tree.root.count, 5)
        self.assertEqual(self.tree.find("Sports").count, 4)
        self.assertEqual(self.tree.find("Sports", "Wii").count, 3)

    def test_unknown_path(self):
        self.assertIsNone(self.tree.find("Puzzle"))
        self.assertEqual(self.tree.options("Puzzle"), [])
        self.assertEqual(self.tree.collect_rows("Sports", "NES"), [])

    def test_empty_dataframe(self):
        tree = build_game_tree(self.df.iloc[0:0])
        self.assertEqual(tree.options(), [])
        self.assertEqual(tree.collect_rows(), [])


if __name__ == "__main__":
    unittest.main()
