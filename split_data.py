import pandas as pd

def split_by_time(df):
    time = df["timestamp"]

    train = df[time < "2023-05-01"]
    tune = df[(time >= "2023-05-01") & (time < "2023-07-01")]
    test = df[time>="2023-07-01"]

    return train, tune, test
    
if __name__ == "__main__":
    df = pd.read_parquet("data/saml_d.parquet")
    train, tune, test = split_by_time(df)

    parts = {"train": train, "tune": tune, "test": test}
    for name, part in parts.items():
        print(name, len(part), part["Is_laundering"].sum())
        part.to_parquet(f"data/{name}.parquet", index=False)
