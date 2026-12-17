import pandas as pd
from data_workbench.profiling import profile_dataset, profile_column


def test_profile_dataset():
    sample_dataset = {
        'name': ['James', 'Sarah', 'James', 'Michael'],
        'age': [30, 25, 30, None]
    }

    df = pd.DataFrame(sample_dataset)

    expected = {
        "row_count": 4,
        "column_count": 2,
        "missing_cells": 1,
        "duplicate_rows": 1
    }

    result = profile_dataset(df)

    assert result == expected


def test_profile_clean_dataset():
    sample_dataset = {
        'name': ['James', 'Sarah', 'Micheal'],
        'age': ['30', '25', '40']

    }

    df = pd.DataFrame(sample_dataset)

    expected = {
        "row_count": 3,
        "column_count": 2,
        "missing_cells": 0,
        "duplicate_rows": 0
    }

    result = profile_dataset(df)

    assert result == expected


def test_profile_empty_dataset():

    df = pd.DataFrame(columns=['name', 'age'])

    expected = {
        "row_count": 0,
        "column_count": 2,
        "missing_cells": 0,
        "duplicate_rows": 0
    }

    result = profile_dataset(df)

    assert result == expected

def test_profile_column():
    column = pd.Series([10, 20, 10, None], name="quantity")
    expected = {
        "column_name": "quantity",
        "data_type": "float64",
        "missing_count": 1,
        "distinct_count": 2
    }
    result = profile_column(column)
    assert result == expected