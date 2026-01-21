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

All data processing and calculations are done in **Python**, while **Tableau** is used only for visualization.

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
   `create_raw_data.py` downloads historical stock price data from [Stooq](https://stooq.com) for selected assets (SPY, AAPL, NVDA, MSFT) using `pandas_datareader`.  
   The cleaned price data is saved as `prices_raw.csv`.
   
3. **Time-Series Processing**
   `create_timeseries.py` processes the raw price data and computes time-series metrics, including:
   - Daily returns  
   - Cumulative returns  

   The resulting dataset is saved as `timeseries.csv` and is used for performance-over-time analysis.

4. **Risk & Performance Metrics**
   `create_asset_metrics.py` aggregates the time-series data at the asset level and calculates:
   - Annualized return
   - Annualized volatility
   - Value at Risk (95%)
   - Risk-adjusted return

   These metrics are saved as `asset_metrics.csv` and are used for risk comparison and KPI analysis.

5. **Pipeline Orchestration**
   `main.py` runs all data processing scripts in the correct order, ensuring that all processed CSV files are refreshed consistently.

6. **Visualization**
   The processed CSV files are connected to a Tableau dashboard (`Portfolio Performance & Risk Dashboard.twbx`), which visualizes:
   - Asset performance over time  
   - Risk vs. return comparisons  
   - Executive-style KPI indicators  

   The dashboard updates when the data sources are refreshed.

   
---

## Data Processing (Python)

The data pipeline is divided into **three main steps**.

### 1. Raw Data Generation
- `create_raw_data.py` downloads historical price data for SPY, AAPL, NVDA, and MSFT using `pandas_datareader`
- The data is cleaned and saved as `prices_raw.csv`
- The file contains adjusted close prices by date and asset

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

Running `main.py` executes all steps in sequence and refreshes the processed data.

---

## Tableau Dashboard

The Tableau dashboard provides a visual summary of the results from Python. It includes:

- **Performance Over Time**  
  Line chart showing cumulative returns for each asset

- **Risk vs Return**  
  Scatter plot comparing annualized volatility (risk) against annualized return

- **KPI Indicators**  
  High-level metrics such as best annualized return and average volatility

The dashboard updates automatically when the CSV files are regenerated and refreshed.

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

- **Portfolio downside risk remained contained**  
  The worst 95% Value at Risk (VaR) of approximately **-4.69%** indicates that extreme losses were limited, even during periods of heightened market volatility.

- **Higher returns were strongly correlated with higher volatility**  
  The risk-return scatter plot highlights a clear positive relationship between volatility and returns, reinforcing the trade-off between risk and reward in equity portfolios.

- **Time-series analysis reveals distinct growth patterns**  
  Cumulative return trends show NVDA’s strong long-term momentum, while SPY, AAPL, and MSFT followed more stable but slower growth trajectories.


---

## How to Run the Project

1. Clone the repository
2. Install required Python packages:
   ```bash
   pip install pandas numpy pandas_datareader
3. Run the data pipeline:
   ```bash
    python main.py
4. Open the Tableau file:
    `tableau/Portfolio Risk & Performance Dashboard.twbx`

> **Note:** Refresh the data sources in Tableau if needed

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

- **No Transaction Costs or Dividends**  
  The analysis ignores transaction fees, taxes, and dividend payments, which means the calculated returns may differ from real-world investment outcomes.

- **Static Parameters**  
  The project uses fixed assumptions (e.g., 252 trading days per year, 95% VaR) and does not explore how results change under different parameter choices.

- **Visualization-Only Dashboard**  
  Tableau is used only for visualization; no calculations or transformations are performed inside Tableau itself.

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








