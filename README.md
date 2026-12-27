# Market Risk & Business Performance Dashboard

## Project Overview
This project explores how **Python** and **Tableau** can be used together to analyze financial asset performance and market risk.

The main goals of this project were to:
- Practice working with time-series financial data
- Calculate basic risk and return metrics in Python (e.g. volatility and Value at Risk)
- Build an interactive Tableau dashboard to visualize results
- Understand how an analytics pipeline works, from raw data -> processed data -> visualization

---

## Data & Idea
The project uses historical stock price data for four assets:
- **SPY**
- **AAPL**
- **NVDA**
- **MSFT**

From this data, I:
- Calculated daily returns and cumulative returns
- Computed risk and performance metrics for each asset
- Visualized the results using Tableau

The data processing and risk metrics are done in **Python**. **Tableau** is used for visualization, and it also recalculates the risk-adjusted return and its rating for the KPI view.

---

## Tools & Skills Used
- Python (pandas, NumPy)
- Financial risk metrics (returns, volatility, VaR)
- Time-series analysis
- Tableau (interactive dashboards)

---

## Project Workflow

The project is executed through a single entry point (`main.py`), which orchestrates the following steps:

1. **Raw Data Collection**  
   `prices_raw.csv` is already saved in the repository, so this step is skipped by default. With `python main.py --download`, `create_raw_data.py` downloads historical stock price data from [Stooq](https://stooq.com) for selected assets (SPY, AAPL, NVDA, MSFT) using `pandas_datareader`.  
   The cleaned price data is saved as `prices_raw.csv`.

2. **Time-Series Processing**  
   `create_timeseries.py` processes the raw price data and computes time-series metrics, including:
   - Daily returns  
   - Cumulative returns  

   The resulting dataset is saved as `timeseries.csv` and is used for performance-over-time analysis.

3. **Risk & Performance Metrics**  
   `create_asset_metrics.py` aggregates the time-series data at the asset level and calculates:
   - Annualized return
   - Annualized volatility
   - Value at Risk (95%)
   - Risk-adjusted return and its tier (poor below 1.0, good from 1.0, excellent from 1.5)

   These metrics are saved as `asset_metrics.csv` and are used for risk comparison and KPI analysis.

4. **Pipeline Orchestration**  
   `main.py` runs the processing scripts in the correct order, so all processed CSV files stay consistent.

5. **Visualization**  
   The processed CSV files are connected to a Tableau dashboard (`Portfolio Risk & Performance Dashboard.twb`), which visualizes:
   - Asset performance over time  
   - Risk vs. return comparisons  
   - Executive-style KPI indicators  

   The dashboard updates when the data sources are refreshed.

   
---

## Data Processing (Python)

The data pipeline is divided into **three main steps**.

### 1. Raw Data Generation
- `create_raw_data.py` downloads historical price data for SPY, AAPL, NVDA, and MSFT from January 2, 2024 to December 31, 2025 using `pandas_datareader`
- The data is cleaned and saved as `prices_raw.csv`
- The file contains close prices adjusted for splits and dividends, by date and asset
- This step only runs with `python main.py --download`, or when `prices_raw.csv` is missing

---

### 2. Time Series Analysis
- `create_timeseries.py` reads the raw data and calculates:
  - **Daily Return**: percentage change from the previous trading day
  - **Cumulative Return**: total return over time
- The output is saved as `timeseries.csv`
- This file is used for **performance-over-time charts** in Tableau

---

### 3. Asset-Level Metrics
- `create_asset_metrics.py` aggregates the data by asset and calculates:
  - **Annualized Return** (mean daily return × 252)
  - **Annualized Volatility** (standard deviation × $\sqrt{252}$)
  - **Value at Risk (95%)** (5th percentile of daily returns)
  - **Risk-Adjusted Return** (return divided by volatility)
- The output is saved as `asset_metrics.csv`
- This file is used for **scatter plots and KPI indicators**

Running `main.py` recalculates the processed data from the saved prices.

---

## Tableau Dashboard

The Tableau dashboard provides a visual summary of the results from Python. It includes:

- **Performance Over Time**  
  Line chart showing cumulative returns for each asset

- **Risk vs Return**  
  Scatter plot comparing annualized volatility (risk) against annualized return

- **KPI Indicators**  
  High-level metrics such as best annualized return and average volatility

To update the dashboard, regenerate the CSV files and refresh the data sources in Tableau.

The image below shows how different stocks perform over time and how much risk is taken to achieve those returns. You can also visit [this public link](https://public.tableau.com/app/profile/robert.polishchuk/viz/PortfolioPerformanceRiskDashboard/PortfolioRiskPerformanceAnalysis) to see and explore the dashboard interactively.

![Portfolio Performance & Risk Dashboard](img/portfolio_risk_perfomance_analysis.png)

---

## Key Insights

- **NVDA delivered the highest performance but with elevated risk**  
  NVDA achieved the best annual return (≈81%) and the highest risk-adjusted return (≈1.59), significantly outperforming other assets. However, this came with the highest volatility, indicating greater downside risk alongside strong upside potential.

- **SPY offered the best balance between risk and return**  
  SPY showed moderate annual returns with relatively low volatility and a strong risk-adjusted return (≈1.26), making it the most stable and diversified option among the assets analyzed.

- **AAPL and MSFT underperformed on a risk-adjusted basis**  
  Despite positive returns, both AAPL (≈0.84) and MSFT (≈0.73) exhibited weaker risk-adjusted performance compared to NVDA and SPY, suggesting less efficient compensation for the level of risk taken.

- **NVDA also had the largest downside risk**  
  NVDA had the worst 95% Value at Risk (VaR), about **-4.69%**. This means its daily loss was larger than 4.69% on about 1 trading day in 20. VaR does not limit how bad those days can be: NVDA's worst day was about **-17%**.

- **NVDA had both the highest return and the highest volatility**  
  The other three assets do not follow a clear pattern: SPY had a higher return than MSFT with lower volatility. Four assets are too few to conclude how risk and return are related in general.

- **Time-series analysis reveals distinct growth patterns**  
  Cumulative return trends show NVDA’s strong long-term momentum, while SPY, AAPL, and MSFT followed more stable but slower growth trajectories.


---

## How to Run the Project

1. Clone the repository
2. Install required Python packages:
   ```bash
   pip install pandas numpy
   ```
3. Run the data pipeline:
   ```bash
   python main.py
   ```
4. (Optional) Download fresh prices from Stooq instead of using the saved file:
   ```bash
   pip install pandas_datareader
   python main.py --download
   ```
5. Open the Tableau file: `tableau/Portfolio Risk & Performance Dashboard.twb`

> **Note:** The workbook stores the file paths from my computer. If Tableau cannot find the data, select `asset_metrics.csv` and `timeseries.csv` in `data/processed/`. The [public dashboard](https://public.tableau.com/app/profile/robert.polishchuk/viz/PortfolioPerformanceRiskDashboard/PortfolioRiskPerformanceAnalysis) works without any setup.

---

## What I Learned
- Working with financial time-series data, including return calculations
- Understanding risk metrics, such as volatility and Value at Risk
- Structuring a project using modular Python scripts
- Separating computation and visualization using Python and Tableau
- Why clean, consistent data pipelines are important for dashboards

---

## Limitations

- **Limited Asset Coverage**  
  The analysis is based on a small set of assets (SPY, AAPL, NVDA, MSFT), which limits how representative the results are of the overall market.

- **Simple Risk Models**  
  Risk metrics such as Volatility and Value at Risk (VaR) are calculated using basic historical methods and do not account for extreme market events or changing market conditions.

- **No Transaction Costs or Taxes**  
  The prices are adjusted for dividends, but the analysis ignores transaction fees and taxes, which means the calculated returns may differ from real-world investment outcomes.

- **Static Parameters**  
  The project uses fixed assumptions (e.g., 252 trading days per year, 95% VaR) and does not explore how results change under different parameter choices.

- **No Risk-Free Rate**  
  The risk-adjusted return is return divided by volatility. It is similar to the Sharpe Ratio but does not subtract a risk-free rate.

---

## Possible Improvements

- **Expand Asset Universe**  
  Include more stocks, ETFs, or asset classes (e.g., bonds or crypto) to make the analysis more comprehensive.

- **More Advanced Risk Metrics**  
  Add metrics such as Sharpe Ratio, Maximum Drawdown, or Conditional Value at Risk (CVaR) to deepen the risk analysis.

- **Rolling and Time-Varying Analysis**  
  Implement rolling volatility and rolling VaR to better capture how risk changes over time.

- **Scenario & Stress Testing**  
  Simulate market shocks or stress scenarios to analyze asset behavior under extreme conditions.

- **Automation & Scheduling**  
  Automate data updates using scheduled scripts or workflows so the pipeline can run regularly without manual intervention.

- **Enhanced Tableau Interactivity**  
  Add parameters, filters, or tooltips in Tableau to allow users to explore assets and time periods dynamically.
