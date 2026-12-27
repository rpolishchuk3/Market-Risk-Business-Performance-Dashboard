import pandas as pd
import numpy as np
from pathlib import Path

TRADING_DAYS = 252


def create_asset_metrics(
    input_path="data/processed/timeseries.csv",
    output_path="data/processed/asset_metrics.csv"):
    df = pd.read_csv(input_path)

    metrics = (
        df.groupby("asset")["daily_return"].agg(
            annualized_return=lambda x: x.mean() * TRADING_DAYS,
            annualized_volatility=lambda x: x.std() * np.sqrt(TRADING_DAYS),
            var_95=lambda x: np.percentile(x.dropna(), 5),
        ).reset_index()
    )

    metrics["risk_adjusted_return"] = (
        metrics["annualized_return"] / metrics["annualized_volatility"])

    # Same limits as the Tableau dashboard: below 1.0 is poor, 1.0 to 1.5 is good, 1.5 and up is excellent
    metrics["risk_adjusted_tier"] = pd.cut(
        metrics["risk_adjusted_return"],
        bins=[-np.inf, 1.0, 1.5, np.inf],
        labels=["poor", "good", "excellent"],
        right=False) # a value exactly on a limit goes to the higher tier, like in Tableau

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    metrics.to_csv(output_path, index=False)

    print("DONE. asset_metrics.csv created")


if __name__ == "__main__":
    create_asset_metrics()
