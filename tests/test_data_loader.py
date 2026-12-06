
import unittest
import pandas as pd
import tempfile
import os

from src.data_loader import load_data


class TestDataLoader(unittest.TestCase):

    def setUp(self):
        # Membuat dataset sementara untuk pengujian
        self.data = pd.DataFrame({
            "Rank": [1, 2, 3],
            "Name": ["Game A", "Game B", "Game C"],
            "Platform": ["Wii", "DS", "PC"],
            "Year": [2006, None, 2010],
            "Genre": ["Sports", "Action", "Adventure"],
            "Publisher": ["Nintendo", None, "Ubisoft"],
            "NA_Sales": [4.0, 3.0, 2.0],
            "EU_Sales": [2.0, 1.0, 1.0],
            "JP_Sales": [1.0, 0.5, 0.2],
            "Other_Sales": [0.5, 0.3, 0.1],
            "Global_Sales": [7.5, 4.8, 3.3]
        })

        self.temp_file = tempfile.NamedTemporaryFile(
            suffix=".csv", delete=False
        )

        self.temp_file.close()
        self.data.to_csv(self.temp_file.name, index=False)

    def tearDown(self):
        os.remove(self.temp_file.name)

    def test_load_data(self):
        df = load_data(self.temp_file.name)

        self.assertEqual(len(df), 3)
        self.assertEqual(len(df.columns), 11)

    def test_year_cleaning(self):
        df = load_data(self.temp_file.name)

        self.assertTrue(
            pd.api.types.is_integer_dtype(df["Year"].dtype)
        )

        self.assertTrue(df["Year"].isnull().sum() == 1)

    def test_publisher_cleaning(self):
        df = load_data(self.temp_file.name)

        self.assertEqual(
            df["Publisher"].isnull().sum(), 0
        )

        self.assertEqual(
            df.loc[1, "Publisher"], "Unknown"
        )

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            load_data("file_tidak_ada.csv")


if __name__ == "__main__":
    unittest.main()
