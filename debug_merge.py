import pandas as pd
import eurostat
from src.data_fetchers import EurostatFetcher, CITY_MAPPINGS

def debug_data():
    estat = EurostatFetcher()
    cities = ["Tallinn", "Barcelona"] # Test with just 2
    start, end = 2018, 2021
    
    print("Fetching Patents...")
    df_pat = estat.fetch_patents(cities, start, end)
    print("Patents Head:")
    print(df_pat.head())
    print(df_pat.columns)
    print("-" * 20)
    
    # RAW FETCH DEBUG
    datasets = ["pat_ep_ntec", "rd_e_gerdreg"]
    
    for code in datasets:
        try:
            print(f"Raw Fetch of {code} (first lines)...")
            raw = eurostat.get_data_df(code)
            print(f"Total Rows: {len(raw)}")
            print("Columns sample:", raw.columns.tolist()[-10:]) # last 10 cols to see years
            
            geo_col = next((c for c in raw.columns if 'geo' in c.lower()), None)
            if geo_col:
                mask = raw[geo_col].isin(["EE00", "ES51"])
                if mask.sum() > 0:
                    print(raw[mask].head(2))
            print("-" * 20)
                
        except Exception as e:
            print(f"Fetch Error {code}: {e}")

if __name__ == "__main__":
    debug_data()
