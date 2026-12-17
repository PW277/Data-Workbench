from data_workbench.ingestion import load_csv


def test_load_csv():
    csv_sample = "tests/fixtures/sample.csv"
    df = load_csv(csv_sample)
    assert df.shape == (3, 3)
    assert list(df.columns) == ['customer_id', 'name', 'city']
    assert df.iloc[0, 1] == 'James'

