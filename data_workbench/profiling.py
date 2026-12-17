import pandas as pd


def get_row_count(df: pd.DataFrame) -> int:
    return df.shape[0]


def get_column_count(df: pd.DataFrame) -> int:
    return df.shape[1]


def get_total_missing_cells(df: pd.DataFrame) -> int:
    missing_mask = df.isnull()
    missing_per_column = missing_mask.sum()
    total_missing_cells = missing_per_column.sum()
    return int(total_missing_cells)


def get_duplicate_count(df: pd.DataFrame) -> int:
    return int(df.duplicated().sum())


def profile_dataset(df: pd.DataFrame) -> dict[str, int]:
    result = {
        'row_count': get_row_count(df),
        'column_count': get_column_count(df),
        'missing_cells': get_total_missing_cells(df),
        'duplicate_rows': get_duplicate_count(df)}

    return result