import unittest
import pandas as pd

from src.hashing_filter import (
    build_filter_hash_index,
    filter_with_hash_index,
    normalize_filter_values,
)


class TestHashingFilter(unittest.TestCase):
    def setUp(self):
        self.df = pd.DataFrame({
            "Rank": [1, 2, 3, 4, 5],
            "Name": [
                "Wii Sports",
                "Super Mario Bros.",
                "Mario Kart Wii",
                "Grand Theft Auto V",
                "Mystery Game",
            ],
            "Platform": ["Wii", "NES", "Wii", "PS3", "DS"],
            "Year": [2006.0, 1985, 2008, 2013, pd.NA],  # campur float, int, pd.NA
            "Genre": ["Sports", "Platform", "Racing", "Action", "Action"],
        })
        self.index = build_filter_hash_index(self.df)

    def test_single_filter_with_float_year(self):
        res = filter_with_hash_index(
            self.df, self.index, genre="Sports", platform="Wii", year=2006.0
        )
        self.assertEqual(len(res), 1)
        self.assertEqual(res.iloc[0]["Name"], "Wii Sports")

    def test_case_insensitive_and_whitespace(self):
        res = filter_with_hash_index(
            self.df, self.index, genre="  sPoRtS ", platform=" wii "
        )
        self.assertEqual(len(res), 1)
        self.assertEqual(res.iloc[0]["Name"], "Wii Sports")

    def test_all_and_empty_filters_return_all_rows(self):
        res_all = filter_with_hash_index(
            self.df, self.index, genre="All", platform=None, year=[]
        )
        self.assertEqual(len(res_all), len(self.df))

    def test_multiselect_union_and_intersection(self):
        res = filter_with_hash_index(
            self.df,
            self.index,
            genre=["Sports", "Racing"],
            platform="Wii",
        )
        self.assertEqual(len(res), 2)
        self.assertEqual(res["Name"].tolist(), ["Wii Sports", "Mario Kart Wii"])

    def test_nan_year_excluded_when_year_filtered_but_included_when_all(self):
        res_action_all = filter_with_hash_index(
            self.df, self.index, genre="Action", year="All"
        )
        self.assertEqual(len(res_action_all), 2)

        res_action_2013 = filter_with_hash_index(
            self.df, self.index, genre="Action", year=2013
        )
        self.assertEqual(len(res_action_2013), 1)
        self.assertEqual(res_action_2013.iloc[0]["Name"], "Grand Theft Auto V")

    def test_not_found_returns_empty_dataframe(self):
        res = filter_with_hash_index(self.df, self.index, genre="Puzzle", year=2020)
        self.assertTrue(res.empty)
        self.assertEqual(list(res.columns), list(self.df.columns))

    def test_tuple_key_is_hashable_unlike_list(self):
        key = normalize_filter_values(["Action", "Sports"])
        self.assertIsInstance(key, tuple)
        cache = {key: True}
        self.assertTrue(cache[key])
        with self.assertRaises(TypeError):
            hash(["Action", "Sports"])

    def test_empty_dataframe(self):
        empty_df = self.df.iloc[0:0]
        empty_idx = build_filter_hash_index(empty_df)
        res = filter_with_hash_index(empty_df, empty_idx, genre="Sports")
        self.assertTrue(res.empty)


if __name__ == "__main__":
    unittest.main()
