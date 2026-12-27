import pandas as pd
from pathlib import Path


SYMBOLS = { # maps each asset name to its Stooq symbol
    "SPY": "SPY.US",
    "AAPL": "AAPL.US",
    "NVDA": "NVDA.US",
    "MSFT": "MSFT.US"
}

START_DATE = "2024-01-01"
END_DATE = "2025-12-31"


def create_raw_data(output_path="data/raw/prices_raw.csv"):
    # imported here so the rest of the pipeline works without pandas_datareader installed
    from pandas_datareader import data as pdr

    dfs = []    # stores the price series of each stock

    for name, symbol in SYMBOLS.items():
        df = pdr.DataReader(symbol, "stooq") # call stooq to get data
        df = df.sort_index()                 # stooq returns newest first, so sort from oldest to newest
        dfs.append(df["Close"].rename(name)) # keep only the "Close" column, named after the asset

    prices = pd.concat(dfs, axis=1)              # one column per asset: SPY, AAPL, NVDA, MSFT
    prices = prices.loc[START_DATE:END_DATE]     # keep only the analysis period

    prices = prices.reset_index()

    prices = prices.rename(columns={"Date": "date"})

    prices_long = prices.melt(
        id_vars="date",
        var_name="asset",
        value_name="adjusted_close_price"
    )

    prices_long = prices_long.dropna()

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    prices_long.to_csv(output_path, index=False)

    print("DONE. prices_raw.csv created")


if __name__ == "__main__":
    create_raw_data()
