from src.data_fetchers import get_combined_metrics, CordisFetcher

def test_pipeline():
    print("Testing pipeline...")
    cities = ["Tallinn", "Barcelona", "Athens", "Lisbon"]
    
    # 1. Test Eurostat
    print("Fetching Eurostat data...")
    try:
        data = get_combined_metrics(cities, 2018, 2022)
        for key, df in data.items():
            print(f"Data '{key}': {df.shape[0]} rows.")
            if not df.empty:
                print(df.head(2))
            else:
                print(f"WARNING: Data '{key}' is empty!")
    except Exception as e:
        print(f"Eurostat fetch failed: {e}")

    # 2. Test Cordis (Mock)
    print("\nFetching CORDIS data...")
    cf = CordisFetcher()
    grant_df = cf.fetch_grants(cities)
    print(f"Grants: {grant_df.shape[0]} rows.")
    print(grant_df)

if __name__ == "__main__":
    test_pipeline()
