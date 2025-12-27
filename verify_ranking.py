import src.data_fetchers as data_fetchers
import pandas as pd

def verify_pc_gdp():
    print("Fetching GERD (% GDP)...")
    estat = data_fetchers.EurostatFetcher()
    cities = ["Tallinn", "Barcelona", "Athens", "Lisbon"]
    
    # Range where data likely exists + projection
    df = estat.fetch_gerd(cities, 2018, 2024)
    
    if df.empty:
        print("ERROR: No data returned.")
        return

    # Check unit
    units = df['unit'].unique()
    print(f"Units found: {units}")
    if 'PC_GDP' not in units:
         print("FAIL: Expected PC_GDP unit.")
    
    # Check Values
    # We want to see if Tallinn (EE00) is reasonable (should be >1% usually)
    from src.data_fetchers import CITY_MAPPINGS
    code_to_name = {codes['nuts2']: name for name, codes in CITY_MAPPINGS.items()}
    df['city_name'] = df['geo'].map(code_to_name)
    df = df.dropna(subset=['city_name'])
    
    start_vals = df[df['year'] == 2020].sort_values(by='value', ascending=False)
    print("\nRanking in 2020 (Known Data):")
    print(start_vals[['city_name', 'value']])
    
    # Check if Tallinn is >= Lisbon
    # Likely EE00 (Total Estonia) is ~1.7% and PT17 (Lisbon) is ~1.5% or similar?
    # Let's see the output.

if __name__ == "__main__":
    verify_pc_gdp()
