import pandas as pd

df = pd.read_parquet("data/saml_d.parquet")
time= df["timestamp"]

parts= {
    "train" : df[time < "2023-05-01"],
    "tune" : df[(time >= "2023-05-01") & (time < "2023-07-01")],
    "test" : df[time>="2023-07-01"],
}

for name, part in parts.items():
    print(name, len(part),
part["Is_laundering"].sum())
    part.to_parquet(f"data/{name}.parquet", index=False)