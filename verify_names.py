import src.data_fetchers as data_fetchers
import pandas as pd

def verify_names():
    print("Fetching Benchmarks with Names...")
    estat = data_fetchers.EurostatFetcher()
    lit = data_fetchers.LiteratureFetcher()
    cities = ["Tallinn", "Barcelona", "Athens", "Lisbon"]
    
    df = lit.get_benchmarks(cities)
    for index, row in df.iterrows():
        print(f"\nCity: {row['city']}")
        print(f"Count: {row['unicorns']}")
        print(f"Names (Short): {row['unicorn_names']}")
        print(f"Names (Full): {row['unicorn_full_list']}")

if __name__ == "__main__":
    verify_names()
