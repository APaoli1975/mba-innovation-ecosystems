import src.data_fetchers as data_fetchers
import src.analysis as analysis
import pandas as pd
import numpy as np

def debug_10e17():
    print("Fetching Employment & Population...")
    estat = data_fetchers.EurostatFetcher()
    cities = ["Tallinn"] # Focus on the problem city
    
    # 1. Fetch Raw Data
    df_emp = estat.fetch_ict_employment(cities, 2010, 2024)
    df_pop = estat.fetch_population(cities, 2010, 2024)
    
    print("\nRaw Employment (Tail):")
    print(df_emp.sort_values(by='year').tail())
    
    print("\nRaw Population (Tail):")
    print(df_pop.sort_values(by='year').tail())
    
    # 2. Normalize
    print("\nNormalizing...")
    df_norm = analysis.normalize_per_capita(df_emp, df_pop)
    print("\nNormalized Data (Tail):")
    print(df_norm.sort_values(by='year').tail())
    
    # Check for explosion
    max_val = df_norm['value'].max()
    print(f"\nMax Value: {max_val}")
    
    if max_val > 1e6:
        print("BUG REPRODUCED: Value > 1 Million (likely 10^17)")
        
        # 3. Trace Gap Filling
        print("\nTracing Gap Filling around explosion...")
        code_to_name = {codes['nuts2']: name for name, codes in data_fetchers.CITY_MAPPINGS.items()}
        if 'geo' in df_norm.columns:
            df_norm['city_name'] = df_norm['geo'].map(code_to_name)
        
        filled = analysis.fill_missing_values(df_norm, 'city_name', 'year', 'value', 2010, 2024)
        print(filled.sort_values(by='year').tail(10))

if __name__ == "__main__":
    debug_10e17()
