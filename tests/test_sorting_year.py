# tests/test_sorting_year.py

import pandas as pd
from src.sorting_year import merge_sort_year, benchmark_merge_sort_year


def test_empty_data():
    data = pd.DataFrame(columns=["Name", "Year"])
    assert merge_sort_year(data).empty


def test_one_row():
    data = pd.DataFrame({"Name": ["A"], "Year": [2010]})
    result = merge_sort_year(data)
    assert result["Year"].tolist() == [2010]


def test_ascending_order():
    data = pd.DataFrame({
        "Name": ["A", "B", "C", "D"],
        "Year": [2010, 2005, 2015, 2008]
    })
    result = merge_sort_year(data)
    assert result["Year"].tolist() == [2005, 2008, 2010, 2015]


def test_equal_year_stability():
    data = pd.DataFrame({
        "Name": ["A", "B", "C", "D"],
        "Year": [2005, 2010, 2005, 2010]
    })
    result = merge_sort_year(data)
    assert result["Name"].tolist() == ["A", "C", "B", "D"]


def test_missing_year_at_end():
    data = pd.DataFrame({
        "Name": ["A", "B", "C", "D"],
        "Year": [2010, None, 2005, None]
    })
    result = merge_sort_year(data)
    assert result["Name"].tolist() == ["C", "A", "B", "D"]


def test_original_dataframe_not_changed():
    data = pd.DataFrame({"Name": ["A", "B"], "Year": [2010, 2005]})
    original = data.copy()
    merge_sort_year(data)
    pd.testing.assert_frame_equal(data, original)


def test_benchmark():
    data = pd.DataFrame({"Name": ["A", "B"], "Year": [2010, 2005]})
    result, elapsed = benchmark_merge_sort_year(data)
    assert result["Year"].tolist() == [2005, 2010]
    assert elapsed >= 0
