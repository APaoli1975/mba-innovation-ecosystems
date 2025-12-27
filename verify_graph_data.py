import src.data_fetchers as data_fetchers
import src.analysis as analysis
import pandas as pd

def verify_graph_data():
    cities = ["Tallinn", "Barcelona", "Athens", "Lisbon"]
    print("Fetching data for:", cities)
    
    # Simulate what app.py does
    data_bundle = data_fetchers.get_combined_metrics(cities, 2015, 2024)
    
    # 1. Check Radar Data
    print("\n--- Radar Chart Data Checks ---")
    radar_keys = ["rd_expenditure", "employment", "digital", "economic"]
    for key in radar_keys:
        df = data_bundle.get(key)
        if df is not None and not df.empty:
            print(f"[{key}] Data available. Rows: {len(df)}")
            print(df.groupby('geo')['value'].mean())
        else:
            print(f"[{key}] NO DATA")

    # 2. Check Time Series Data
    print("\n--- Time Series Data Checks ---")
    if 'rd_expenditure' in data_bundle:
        print("R&D Expenditure (Head):")
        print(data_bundle['rd_expenditure'].head())

    # 3. Check Normalization logic (Employment)
    if 'employment' in data_bundle and 'population' in data_bundle:
        print("\n--- Employment Normalization Check ---")
        df_emp = data_bundle['employment']
        df_pop = data_bundle['population']
        
        try:
            df_norm = analysis.normalize_per_capita(df_emp, df_pop)
            print("Normalized Employment (Head):")
            print(df_norm.head())
        except Exception as e:
            print(f"Normalization Error: {e}")

    # 4. Check Cordis Data
    print("\n--- Cordis Data Check ---")
    cordis = data_fetchers.CordisFetcher()
    grant_df = cordis.fetch_grants(cities)
    print(grant_df)

if __name__ == "__main__":
    verify_graph_data()
