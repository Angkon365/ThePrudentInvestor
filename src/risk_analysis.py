import numpy as np 
import pandas as pd
def calculate_sortino(returns_series, rf_rate_daily):
    
    target_return = rf_rate_daily
    downside_returns = returns_series[returns_series < target_return]
    if len(downside_returns) == 0: 
        return 0.0
    
    downside_deviation = np.std(downside_returns - target_return)
    if downside_deviation == 0: 
        return 0.0
        
    mean_return = returns_series.mean()
    daily_sortino = (mean_return - rf_rate_daily) / downside_deviation
    
    return daily_sortino * np.sqrt(252) 
