import src.data_fetchers as data_fetchers
import pandas as pd

def verify_gerd():
    print("Fetching GERD Data for [Tallinn, Barcelona, Athens, Lisbon]...")
    estat = data_fetchers.EurostatFetcher()
    cities = ["Tallinn", "Barcelona", "Athens", "Lisbon"]
    
    # Using fetch_gerd
    df = estat.fetch_gerd(cities, 2015, 2024)
    
    if df.empty:
        print("ERROR: No GERD data returned")
        return

    print(f"Success. Rows: {len(df)}")
    print(df.head())
    
    print("\nCheck Sector Performance (Should be TOTAL):")
    if 'sectperf' in df.columns:
        print(df['sectperf'].unique())
    else:
        print("Column 'sectperf' not found.")

if __name__ == "__main__":
    verify_gerd()
