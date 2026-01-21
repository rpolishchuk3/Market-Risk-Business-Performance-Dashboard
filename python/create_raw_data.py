import pandas as pd
from pandas_datareader import data as pdr


symbols = { # stores indecies of stocks
    "SPY": "SPY.US",
    "AAPL": "AAPL.US",
    "NVDA": "NVDA.US",
    "MSFT": "MSFT.US"
}

dfs = []    # stores dataframes of each stock

for name, symbol in symbols.items():
    df = pdr.DataReader(symbol, "stooq") # call stooq to get data
    df = df.sort_index()                 # reverse stock date
    dfs.append(df["Close"].rename(name)) # appends "Close" type stock to the list

prices = pd.concat(dfs, axis=1)          # write columns in the order: Date, AAPL, NVDA, INTC
prices = prices.loc["2024-01-01":"2025-12-31"] # get from 1st January 2024 up to 31st December 2025

prices = prices.reset_index()

prices = prices.rename(columns={"Date": "date"})

prices_long = prices.melt(
    id_vars="date",
    var_name="asset",
    value_name="adjusted_close_price"
)

prices_long = prices_long.dropna()

prices_long.to_csv("data/raw/prices_raw.csv", index=False)
print(prices_long.head())
print(prices_long.columns)