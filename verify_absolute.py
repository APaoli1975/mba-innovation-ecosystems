import src.data_fetchers as data_fetchers
import pandas as pd

def verify_benchmarks():
    print("Fetching Benchmarks...")
    estat = data_fetchers.EurostatFetcher()
    lit = data_fetchers.LiteratureFetcher()
    cities = ["Tallinn", "Barcelona", "Athens", "Lisbon"]
    
    df = lit.get_benchmarks(cities)
    print("\nBenchmark Columns:", df.columns)
    print("\nBenchmark Data:")
    print(df[['city', 'unicorns', 'startups', 'digital_rd']])
    
    # Check if absolute values match expectation
    tallinn_uni = df[df['city'] == 'Tallinn']['unicorns'].values[0]
    if tallinn_uni == 3:
        print("SUCCESS: Tallinn Unicorns = 3 (Absolute)")
    else:
        print(f"FAIL: Tallinn Unicorns = {tallinn_uni}")

if __name__ == "__main__":
    verify_benchmarks()
