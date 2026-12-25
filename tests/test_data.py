import pandas as pd
import pytest

DATA_PATH = "data/SAML-D.csv"   #check again with parquet files to see if nothign is damaged

@pytest.fixture(scope="module")
def df():
    return pd.read_csv(DATA_PATH)       #change to read_parquet later

def test_row_count(df):
    assert len(df) == 9504852

def test_laundering_count(df):
    assert df["Is_laundering"].sum() == 9873

def test_nothing_missing(df):
    assert df.isna().sum().sum() == 0
