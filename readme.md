# The Prudent Investor: A Data-Driven Algorithmic Trading Strategy

### *Quantifying Risk-Adjusted Returns for the Risk-Averse "Mom and Pop" Investor*

## Project Overview
This project frames and solves a behavioral finance problem: **How can we design an investment strategy that prevents risk-averse investors from panic-selling during market crashes?**

Using a 26-year event-driven backtest (1999-2025) on the S&P 500 (SPY), this analysis compares three distinct strategies to find the optimal balance between capital preservation and profitability. The solution was built using modular Python scripts for ETL and backtesting, with final results visualized in a Power BI executive dashboard.

## The Challenge
The "Mom and Pop" investor persona is defined by **loss aversion**. While a passive "Buy & Hold" strategy yields high nominal returns, it exposes investors to catastrophic drawdowns (>50% in 2000 and 2008), leading to emotional selling at the bottom.

**The Goal:** Maximize the **Sortino Ratio** (downside-risk-adjusted return) rather than raw profit, creating a strategy that is "psychologically sustainable."

## Methodology & Tech Stack
* **Python:** `pandas` for data manipulation, `yfinance` for data ingestion, and custom backtesting logic (Vectorized & Event-Driven).
* **Power BI:** Interactive dashboard for communicating trade-offs to non-technical stakeholders.
* **Statistical Analysis:** Calculation of Sharpe Ratio, Sortino Ratio, and Maximum Drawdown (MDD).

### Strategies Tested:
1.  **Benchmark:** Passive Buy & Hold (control group).
2.  **Candidate A (Active):** SMA Crossover (50-day / 200-day).
3.  **Candidate B (Hybrid):** Price vs. 200-day SMA (Hypothesis testing).

## Key Results
The analysis **falsified** the initial hypothesis that the Hybrid strategy would be optimal. Instead, the **SMA Crossover** emerged as the superior solution for this specific persona.

| Strategy | Total Return | Max Drawdown (Risk) | Sortino Ratio | Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Buy & Hold** | +637% | -53.2% | 0.58 | **Too Risky** (Panic-Inducing) |
| **Hybrid Rule** | +310% | -24.0% | 0.58 | **Too Sensitive** (Whipsaw losses) |
| **SMA Crossover** | **+510%** | **-32.3%** | **0.67** | **Optimal** (Best Risk-Adjusted Return) |

## How to Run the Code
1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YourUsername/ThePrudentInvestor.git](https://github.com/YourUsername/ThePrudentInvestor.git)
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the analysis:**
    ```bash
    python src/main.py
    ```
    *This will fetch fresh data from Yahoo Finance, run the backtest, and generate `dashboard_data.csv` in the output folder.*

## Project Structure
* `src/`: Modular Python scripts for data ingestion, strategy logic, and risk metrics.
* `dashboard/`: Power BI file (`.pbix`) visualizing the trade-offs.
* `docs/`: Full PDF Report and Presentation slides detailing the "Cruise Control" analogy used to pitch this to clients.
* `notebooks/`: Jupyter notebook used for initial EDA and hypothesis testing.

---
*Author: Angkon Biswas*
    