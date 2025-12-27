import src.data_fetchers as data_fetchers
import pandas as pd

def check_berd_vs_gerd():
    print("Fetching R&D Data...")
    estat = data_fetchers.EurostatFetcher()
    cities = ["Lisbon", "Athens", "Tallinn", "Barcelona"]
    nuts2_codes = [data_fetchers.CITY_MAPPINGS[c]['nuts2'] for c in cities]
    
    # Fetch raw R&D dataframe
    # rd_e_gerdreg contains breakdown by sector
    df = estat.get_data("rd_e_gerdreg", nuts2_codes, 2018, 2022)
    
    if df.empty:
        print("No data found.")
        return

    # Filter for PC_GDP
    if 'unit' in df.columns:
        df = df[df['unit'] == 'PC_GDP']

    # 1. Total (GERD)
    print("\n--- GERD (Total) 2020 ---")
    gerd = df[df['sectperf'] == 'TOTAL']
    print(gerd[gerd['year'] == 2020][['geo', 'value']])

    # 2. Business Enterprise Sector (BERD)
    print("\n--- BERD (Business) 2020 ---")
    berd = df[df['sectperf'] == 'BES']
    print(berd[berd['year'] == 2020][['geo', 'value']])
    
    # 3. Higher Education (HES) - Just to see if Lisbon is bloated here
    print("\n--- HES (Universities) 2020 ---")
    hes = df[df['sectperf'] == 'HES']
    print(hes[hes['year'] == 2020][['geo', 'value']])

if __name__ == "__main__":
    check_berd_vs_gerd()
