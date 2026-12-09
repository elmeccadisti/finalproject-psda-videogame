import unittest
import pandas as pd
from src.searching_rank import binary_search_rank, compare_rank_search

class TestSearchingRank(unittest.TestCase):
    def setUp(self):
        self.df = pd.DataFrame({
            "Rank": [1, 2, 3, 5, 8, 9, 10],     # ada celah (4, 6, 7)
            "Name": list("ABCDEFG"),
        })

    def test_rank_found_each_position(self):
        for rank, name in zip(self.df["Rank"], self.df["Name"]):
            result = binary_search_rank(self.df, rank)
            self.assertEqual(len(result), 1)
            self.assertEqual(result.loc[0, "Name"], name)

    def test_rank_not_found_in_gap(self):
        self.assertEqual(len(binary_search_rank(self.df, 4)), 0)

    def test_rank_out_of_range(self):
        self.assertEqual(len(binary_search_rank(self.df, 0)), 0)
        self.assertEqual(len(binary_search_rank(self.df, -5)), 0)
        self.assertEqual(len(binary_search_rank(self.df, 999)), 0)

    def test_non_numeric_input(self):
        for bad in ["abc", "", None, "12abc", 3.5, [1], True, float("nan")]:
            self.assertEqual(len(binary_search_rank(self.df, bad)), 0, msg=str(bad))

    def test_numeric_string_and_float_accepted(self):
        self.assertEqual(binary_search_rank(self.df, " 5 ").loc[0, "Name"], "D")
        self.assertEqual(binary_search_rank(self.df, 5.0).loc[0, "Name"], "D")

    def test_empty_dataset(self):
        self.assertEqual(len(binary_search_rank(self.df.iloc[0:0], 1)), 0)

    def test_single_row(self):
        one = self.df.iloc[[0]]
        self.assertEqual(len(binary_search_rank(one, 1)), 1)
        self.assertEqual(len(binary_search_rank(one, 2)), 0)

    def test_compare_binary_fewer_steps(self):
        big = pd.DataFrame({"Rank": list(range(1, 10001)), "Name": ["x"] * 10000})
        result = compare_rank_search(big, 9000, repeat=5)
        self.assertEqual(result["linear_steps"], 9000)
        self.assertLessEqual(result["binary_steps"], 14)
        self.assertLess(result["binary_steps"], result["linear_steps"])

    def test_compare_invalid_input(self):
        with self.assertRaises(ValueError):
            compare_rank_search(self.df, "abc")


if __name__ == "__main__":
    unittest.main()
