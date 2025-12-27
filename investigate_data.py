import src.data_fetchers as data_fetchers
import pandas as pd

def investigate():
    estat = data_fetchers.EurostatFetcher()
    print("Fetching GERD metadata/data sample...")
    
    # We want to check if NUTS3 is available in 'rd_e_gerdreg'
    # And if PPS_HAB is available.
    
    # Fetch a broad slice for Estonia (EE) and Portugal (PT)
    # We use the raw fetcher to see everything available
    try:
        import eurostat
        df = eurostat.get_data_df("rd_e_gerdreg")
        
        print(f"Total Rows in Dataset: {len(df)}")
        print("Columns:", df.columns)
        
        # Check Unit availability
        if 'unit' in df.columns:
            print("\nAvailable Units:")
            print(df['unit'].unique())
            
        # Check Geo granularity for Estonia
        # Look for EE001 (NUTS3) vs EE00 (NUTS2)
        if 'geo\\TIME_PERIOD' in df.columns:
            geo_col = 'geo\\TIME_PERIOD'
        else:
            # Sometimes it's just 'geo'
            geo_col = next((c for c in df.columns if 'geo' in c.lower()), None)
            
        if geo_col:
            ee_data = df[df[geo_col].str.startswith('EE')]
            print("\nEstonia Regions found:")
            print(ee_data[geo_col].unique())
            
            pt_data = df[df[geo_col].str.startswith('PT')]
            print("\nPortugal Regions found:")
            print(pt_data[geo_col].unique())
            
            # Check specific values for 2021 (or latest) for Comparison
            # Filter for Total Sector
            if 'sectperf' in df.columns:
                df = df[df['sectperf'] == 'TOTAL']
            
            print("\n--- Comparative Sample (2021) ---")
            # We want to compare EE00 vs PT17 using different units if available
            target_geos = ['EE00', 'PT17', 'EE001'] # NUTS2 vs Potential NUTS3
            sample = df[df[geo_col].isin(target_geos)]
            
            # Pivot to see units
            # We assume columns like '2021', '2020' etc.
            if '2021' in sample.columns:
                print(sample[[geo_col, 'unit', '2021']].dropna())
            elif '2020' in sample.columns:
                 print(sample[[geo_col, 'unit', '2020']].dropna())
                 
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    investigate()
