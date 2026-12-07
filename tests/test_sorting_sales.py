# tests/test_sorting_sales.py

import pandas as pd
from src.sorting_sales import quick_sort_sales, benchmark_quick_sort_sales


def test_empty_data():
    data = pd.DataFrame(columns=["Name", "Global_Sales"])
    assert quick_sort_sales(data).empty


def test_one_row():
    data = pd.DataFrame({"Name": ["A"], "Global_Sales": [4.0]})
    result = quick_sort_sales(data)
    assert result["Global_Sales"].tolist() == [4.0]


def test_descending_order():
    data = pd.DataFrame({
        "Name": ["A", "B", "C", "D"],
        "Global_Sales": [2.5, 8.1, 1.2, 5.0]
    })
    result = quick_sort_sales(data)
    assert result["Global_Sales"].tolist() == [8.1, 5.0, 2.5, 1.2]


def test_equal_sales_keep_original_order():
    data = pd.DataFrame({
        "Name": ["A", "B", "C", "D"],
        "Global_Sales": [5.0, 5.0, 3.0, 5.0]
    })
    result = quick_sort_sales(data)
    assert result["Name"].tolist() == ["A", "B", "D", "C"]


def test_missing_sales_at_end():
    data = pd.DataFrame({
        "Name": ["A", "B", "C"],
        "Global_Sales": [2.0, None, 5.0]
    })
    result = quick_sort_sales(data)
    assert result["Name"].tolist() == ["C", "A", "B"]


def test_original_dataframe_not_changed():
    data = pd.DataFrame({"Name": ["A", "B"], "Global_Sales": [1.0, 5.0]})
    original = data.copy()
    quick_sort_sales(data)
    pd.testing.assert_frame_equal(data, original)


def test_benchmark():
    data = pd.DataFrame({"Name": ["A", "B"], "Global_Sales": [1.0, 3.0]})
    result, elapsed = benchmark_quick_sort_sales(data)
    assert result["Global_Sales"].tolist() == [3.0, 1.0]
    assert elapsed >= 0
