from python.create_timeseries import create_timeseries
from python.create_asset_metrics import create_asset_metrics


def main():
    print("Running portfolio data pipeline...")

    create_timeseries()
    create_asset_metrics()

    print("Pipeline completed successfully.")


if __name__ == "__main__":
    main()
