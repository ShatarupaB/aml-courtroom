import pandas as pd

df= pd.read_csv("data/SAML-D.csv")
df["timestamp"] = pd.to_datetime(df["Date"] + " " + df["Time"])
df = df.drop(columns=["Date", "Time"])

print(len(df), df["Is_laundering"].sum(), df.isna().sum().sum())
df.to_parquet("data/saml_d.parquet", index=False)