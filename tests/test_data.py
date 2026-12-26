import pandas as pd
import pytest
from pathlib import Path

DATA_PATH = "data/saml_d.parquet"  

pytestmark = pytest.mark.skipif(
    not Path(DATA_PATH).exists(),
    reason="The full SAML-D file is not on this machine",
)

@pytest.fixture(scope="module")
def df():
    return pd.read_parquet(DATA_PATH)       

def test_row_count(df):
    assert len(df) == 9504852

def test_laundering_count(df):
    assert df["Is_laundering"].sum() == 9873

def test_nothing_missing(df):
    assert df.isna().sum().sum() == 0
