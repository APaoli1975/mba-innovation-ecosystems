import src.data_fetchers as data_fetchers
import pandas as pd
import numpy as np

def check_gaps():
    estat = data_fetchers.EurostatFetcher()
    cities = ["Tallinn", "Barcelona", "Athens", "Lisbon"]
    start, end = 2010, 2024
    
    print(f"Fetching GERD for {start}-{end}...")
    df = estat.fetch_gerd(cities, start, end)
    
    if df.empty:
        print("No data returned.")
        return

    # Normalize city names from geo codes
    # We recall from app.py logic
    from src.data_fetchers import CITY_MAPPINGS
    code_to_name = {codes['nuts2']: name for name, codes in CITY_MAPPINGS.items()}
    # Add NUTS3 just in case
    for name, codes in CITY_MAPPINGS.items(): 
        code_to_name[codes['nuts3']] = name

    df['city_name'] = df['geo'].map(code_to_name)
    df = df.dropna(subset=['city_name'])

    all_years = set(range(start, end + 1))
    
    for city in cities:
        city_df = df[df['city_name'] == city]
        present_years = set(city_df['year'].unique())
        missing = sorted(list(all_years - present_years))
        print(f"\n{city}:")
        print(f"  Present: {sorted(list(present_years))}")
        print(f"  Missing: {missing}")

if __name__ == "__main__":
    check_gaps()
