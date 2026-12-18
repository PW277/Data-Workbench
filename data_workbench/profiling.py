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

def profile_column(column: pd.Series) -> dict[str, str | int | float]:
    missing_value_count = int(column.isnull().sum())
    distinct_value_count = int(column.nunique())
    value_count = len(column)
    non_missing_count = column.count()

    missing_percentage = (
        round(float((missing_value_count / value_count) * 100), 2)
        if value_count
        else 0.0
    )

    distinct_percentage = (
        round(float((distinct_value_count / non_missing_count) * 100), 2)
        if non_missing_count
        else 0.0
    )

    result = {
        'column_name': str(column.name),
        'data_type': str(column.dtype),
        'missing_count': missing_value_count,
        'distinct_count': distinct_value_count,
        'value_count': value_count,
        'missing_percentage': missing_percentage,
        'distinct_percentage': distinct_percentage
    }
    return result

def profile_all_columns(df: pd.DataFrame) -> list[dict[str, str | int | float]]:
    result_list = []
    for _, column in df.items():
        result_list.append(profile_column(column))
    return result_list



