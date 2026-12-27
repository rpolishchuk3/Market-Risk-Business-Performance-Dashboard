import sys
from pathlib import Path

from python.create_raw_data import create_raw_data
from python.create_timeseries import create_timeseries
from python.create_asset_metrics import create_asset_metrics

RAW_DATA_PATH = "data/raw/prices_raw.csv"


def main():
    print("Running portfolio data pipeline...")

    # The saved prices are used by default so the results always match the README.
    # Run "python main.py --download" to get fresh prices from Stooq.
    if "--download" in sys.argv or not Path(RAW_DATA_PATH).exists():
        create_raw_data(RAW_DATA_PATH)
    else:
        print(f"Using saved prices from {RAW_DATA_PATH}")

    create_timeseries()
    create_asset_metrics()

    print("Pipeline completed successfully.")


if __name__ == "__main__":
    main()
