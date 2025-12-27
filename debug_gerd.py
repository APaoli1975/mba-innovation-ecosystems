import src.data_fetchers as data_fetchers
import src.analysis as analysis
import pandas as pd

def inspect_gerd():
    print("Fetching GERD (PC_GDP)...")
    estat = data_fetchers.EurostatFetcher()
    cities = ["Lisbon", "Athens", "Tallinn"]
    
    # Fetch
    df = estat.fetch_gerd(cities, 2015, 2024)
    
    # Map & Fill
    from src.data_fetchers import CITY_MAPPINGS
    code_to_name = {codes['nuts2']: name for name, codes in CITY_MAPPINGS.items()}
    df['city_name'] = df['geo'].map(code_to_name)
    df = df.dropna(subset=['city_name'])
    
    print("\n--- Raw Data (Last 5 Years) ---")
    print(df.sort_values(by=['city_name', 'year']).groupby('city_name').tail(5))
    
    print("\n--- Applying Gap Filling (Extrapolation) ---")
    filled = analysis.fill_missing_values(df, 'city_name', 'year', 'value', 2015, 2024)
    
    print("\n--- Filled Data (2020-2024) ---")
    print(filled[filled['year'] >= 2020].sort_values(by=['city_name', 'year']))

    # Check CAGR specific logic implication
    # If Lisbon ends in 2020, how does it look 2024?

if __name__ == "__main__":
    inspect_gerd()
