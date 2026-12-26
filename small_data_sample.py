import pandas as pd

df = pd.read_parquet("data/saml_d.parquet")
sample = df.groupby(df["timestamp"].dt.date).head(5)
sample.to_parquet("tests/sample_payments.parquet")