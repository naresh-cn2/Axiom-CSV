import pandas as pd
import time
import resource

def run_pandas_baseline():
    print("🚀 Starting Pandas Baseline Scan...")
    start_time = time.perf_counter()
    
    # Load the massive CSV entirely into RAM (The "Object Tax")
    df = pd.read_csv("transactions_10M.csv")
    
    # Filter for SUCCESS and calculate the sum
    success_df = df[df['Status'] == 'SUCCESS']
    total_amount = success_df['Amount_USD'].sum()
    
    end_time = time.perf_counter()
    
    # Get max memory usage (ru_maxrss is in KB on Linux)
    memory_kb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    memory_mb = memory_kb / 1024.0
    
    print("-" * 40)
    print(f"💰 Total Success Amount: ${total_amount:,.2f}")
    print(f"⏱️ Time taken: {end_time - start_time:.2f} seconds")
    print(f"💾 Peak RAM usage: {memory_mb:.2f} MB")
    print("-" * 40)

if __name__ == "__main__":
    run_pandas_baseline()
