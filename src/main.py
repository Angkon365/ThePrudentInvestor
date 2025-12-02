import backtrader as bt
import data_ingestion
import strategy_definitions
import risk_analysis 
import pandas as pd
import numpy as np
import datetime
import os

# Setting up

TICKER = 'SPY'
START_DATE = datetime.datetime(1999, 11, 8) 
END_DATE = datetime.datetime(2025, 11, 8)   
INITIAL_CAPITAL = 10000.00
COMMISSION_RATE = 0.001
RISK_FREE_RATE_ANNUAL = 0.01 
RISK_FREE_RATE_DAILY = (1 + RISK_FREE_RATE_ANNUAL)**(1/252) - 1

# Ensuring output directory exists
output_dir = 'output'
os.makedirs(output_dir, exist_ok=True) 

# Importing data from Data Ingestion.py
print(f"Fetching data for {TICKER}...")
data_df = data_ingestion.fetch_data(ticker=TICKER, start_date=START_DATE, end_date=END_DATE)

# Importing data from Strategy Definitions.py
strategies_to_run = [
    (strategy_definitions.BnHStrategy, 'Benchmark (B&H)'),
    (strategy_definitions.SmaCrossStrategy, 'SMA Crossover (50/200)'),
    (strategy_definitions.HybridStrategy, 'Falsified (Price/200)')
]

results_list = []
raw_results_list = []

for strategy_class, strategy_name in strategies_to_run:
    
    cerebro = bt.Cerebro()
    cerebro.addstrategy(strategy_class)
    
    feed = bt.feeds.PandasData(
        dataname=data_df.copy(), 
        datetime='date', open='open', high='high', 
        low='low', close='close', volume='volume'   
    )
    cerebro.adddata(feed)    

    cerebro.broker.set_cash(INITIAL_CAPITAL)
    cerebro.broker.setcommission(commission=COMMISSION_RATE)

    # Adding Analyzers
    cerebro.addanalyzer(bt.analyzers.SharpeRatio, _name='sharpe', riskfreerate=RISK_FREE_RATE_ANNUAL, timeframe=bt.TimeFrame.Days, compression=252)
    cerebro.addanalyzer(bt.analyzers.DrawDown, _name='drawdown')
    cerebro.addanalyzer(bt.analyzers.Returns, _name='returns', timeframe=bt.TimeFrame.Days, compression=252)
    cerebro.addanalyzer(bt.analyzers.TradeAnalyzer, _name='trades')
    cerebro.addanalyzer(bt.analyzers.TimeReturn, _name='timereturn') 
    
    # Running the backtest
    res = cerebro.run()[0]
    
    # Processing Results 
    final_value = res.broker.getvalue()
    returns = res.analyzers.returns.get_analysis()
    drawdown = res.analyzers.drawdown.get_analysis()
    sharpe = res.analyzers.sharpe.get_analysis()
    trades = res.analyzers.trades.get_analysis()
    
    # Manual Sortino Calculation
    timereturns_dict = res.analyzers.timereturn.get_analysis()
    returns_series = pd.Series(timereturns_dict.values())
    sortino_ratio = risk_analysis.calculate_sortino(returns_series, RISK_FREE_RATE_DAILY)
    annualized_return = returns.get('rnorm100', 0)

    results_list.append({
        'Strategy': strategy_name,
        'Final Value': f"${final_value:,.2f}",
        'Annualized Return': f"{annualized_return:.2f}%",
        'Max Drawdown (MDD)': f"{drawdown.get('max', {}).get('drawdown', 0):.2f}%",
        'Sharpe Ratio': f"{sharpe.get('sharperatio', 0):.2f}",
        'Sortino Ratio': f"{sortino_ratio:.2f}", 
        'Total Trades': trades.get('total', {}).get('total', 0)
    })
    
    raw_results_list.append({
        'Strategy': strategy_name,
        'Final_Value_USD': final_value,
        'Annualized_Return_Pct': annualized_return,
        'Max_Drawdown_Pct': drawdown.get('max', {}).get('drawdown', 0),
        'Sortino_Ratio': sortino_ratio, 
        'Sharpe_Ratio': sharpe.get('sharperatio', 0),
        'Total_Trades': trades.get('total', {}).get('total', 0)
    })

# Generating the Final Tables
results_df = pd.DataFrame(results_list).set_index('Strategy')
print(results_df.to_markdown(numalign="left", stralign="left"))

# Exporting csv file for Dashboard 
dashboard_file = os.path.join(output_dir, 'dashboard_data.csv')
raw_df = pd.DataFrame(raw_results_list)
raw_df.to_csv(dashboard_file, index=False)
print(f"\nExported data to {dashboard_file}.")
