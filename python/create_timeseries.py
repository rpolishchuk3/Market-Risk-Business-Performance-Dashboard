import pandas as pd
from pathlib import Path


def create_timeseries(
    input_path="data/raw/prices_raw.csv",
    output_path="data/processed/timeseries.csv"):

    df = pd.read_csv(input_path)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values(["asset", "date"]).reset_index(drop=True)

    df["daily_return"] = (
        df.groupby("asset")["adjusted_close_price"].pct_change())

    df["cumulative_return"] = (
        (1 + df["daily_return"]).groupby(df["asset"]).cumprod() - 1)

    df_out = df[
        [
            "date",
            "asset",
            "adjusted_close_price",
            "daily_return",
            "cumulative_return",
        ]
    ]

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df_out.to_csv(output_path, index=False)

    print("DONE. timeseries.csv created")


if __name__ == "__main__":
    create_timeseries()