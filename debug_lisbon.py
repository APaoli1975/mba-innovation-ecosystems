import src.data_fetchers as data_fetchers
import pandas as pd

def inspect_lisbon():
    print("Fetching raw GERD data for Lisbon (2019-2024)...")
    estat = data_fetchers.EurostatFetcher()
    
    # Lisbon NUTS2 is PT17
    # Fetch for Lisbon only around the years of interest
    df = estat.fetch_gerd(["Lisbon"], 2019, 2024)
    
    if df.empty:
        print("No data found for Lisbon.")
    else:
        print("Raw Data from Eurostat:")
        print(df.sort_values(by='year')[['geo', 'year', 'value']])

if __name__ == "__main__":
    inspect_lisbon()
