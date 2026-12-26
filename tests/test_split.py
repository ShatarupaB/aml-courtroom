import pandas as pd
import pytest
from src.split_data import split_by_time

@pytest.fixture(scope="module")
def payments():
    return pd.read_parquet("tests/sample_payments.parquet")

def test_sets_are_in_time_order(payments):
    train, tune, test = split_by_time(payments)
    assert train["timestamp"].max() < tune["timestamp"].min()
    assert tune["timestamp"].max() < test["timestamp"].min()

