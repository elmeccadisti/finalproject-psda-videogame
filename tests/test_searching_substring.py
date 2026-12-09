import unittest
import pandas as pd
from src.searching_substring import linear_search_substring

class TestSearchingSubstring(unittest.TestCase):
    def setUp(self):
        self.df = pd.DataFrame({
            "Rank": [1, 2, 3, 4, 5],
            "Name": [
                "Super Mario Bros.",
                "New Super Mario Bros.",
                "Pokemon Red",
                "Wii Sports",
                "Super Mario Bros.",   # judul sama, platform lain
            ],
            "Platform": ["NES", "DS", "GB", "Wii", "GB"],
        })

    def test_found_middle_of_title(self):
        result = linear_search_substring(self.df, "mario")
        self.assertEqual(len(result), 3)

    def test_case_insensitive(self):
        a = linear_search_substring(self.df, "MARIO")
        b = linear_search_substring(self.df, "mArIo")
        self.assertEqual(len(a), 3)
        self.assertEqual(len(b), 3)

    def test_not_found(self):
        result = linear_search_substring(self.df, "zelda")
        self.assertEqual(len(result), 0)

    def test_duplicates_kept(self):
        result = linear_search_substring(self.df, "super mario bros.")
        self.assertEqual(len(result), 3)

    def test_empty_keyword(self):
        self.assertEqual(len(linear_search_substring(self.df, "")), 0)
        self.assertEqual(len(linear_search_substring(self.df, None)), 0)

    def test_empty_dataframe(self):
        empty = self.df.iloc[0:0]
        self.assertEqual(len(linear_search_substring(empty, "mario")), 0)

    def test_missing_name_is_skipped(self):
        df = self.df.copy()
        df.loc[0, "Name"] = None
        result = linear_search_substring(df, "mario")
        self.assertEqual(len(result), 2)

    def test_columns_preserved(self):
        result = linear_search_substring(self.df, "pokemon")
        self.assertEqual(list(result.columns), list(self.df.columns))


if __name__ == "__main__":
    unittest.main()
