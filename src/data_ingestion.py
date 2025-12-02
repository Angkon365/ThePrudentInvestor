import yfinance as yf
import pandas as pd
import datetime
import os

#  Defining Paths 
OUTPUT_DIR = 'output'
CACHE_FILE_PATH = os.path.join(OUTPUT_DIR, 'SPY_26yr_data.csv') 

def fetch_data(ticker, start_date, end_date):

    # Checking if Cache File Exists 
    if os.path.exists(CACHE_FILE_PATH):
        print(f"Cache hit! Loading data from {CACHE_FILE_PATH}")
        data = pd.read_csv(
            CACHE_FILE_PATH, 
            parse_dates=['date'] 
        )
        return data
    # If No Cache File (Cache Miss)
    else:
        print(f"Cache miss! Downloading {ticker} data from {start_date.date()} to {end_date.date()}...")
        
        data = yf.download(
            ticker,
            start=start_date,
            end=end_date,
            auto_adjust=True
        )
        
        # Checking for and Flattening the MultiIndex Columns
        if isinstance(data.columns, pd.MultiIndex):
            print("Detected MultiIndex columns, flattening...")
            new_cols = []
            for col in data.columns:
                new_cols.append(col[0]) # Get the first item of the tuple
            data.columns = new_cols
        
        # Moving 'Date' from the index to be a regular column
        data.reset_index(inplace=True)
        
        # Forcing all column names to lowercase
        data.columns = [str(col).lower() for col in data.columns]
        
        # Checking for required columns
        required_cols = ['date', 'open', 'high', 'low', 'close', 'volume']
        if not all(col in data.columns for col in data.columns):
            print(f"Error: Downloaded data is missing required columns. Found: {data.columns}")
            return None

        # Creating 'output' Directory 
        print(f"Checking for directory: {OUTPUT_DIR}")
        if not os.path.exists(OUTPUT_DIR):
            print(f"Creating directory: {OUTPUT_DIR}")
            os.makedirs(OUTPUT_DIR)
        
        # Saving the data to the cache 
        print(f"Saving new data to cache: {CACHE_FILE_PATH}")
        # Saving without the pandas index
        data.to_csv(CACHE_FILE_PATH, index=False)
        return data