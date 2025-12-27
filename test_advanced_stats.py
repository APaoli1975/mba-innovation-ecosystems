import eurostat
import pandas as pd

def check_dataset(code, nuts_codes):
    print(f"Checking {code}...")
    try:
        df = eurostat.get_data_df(code)
        if df is None:
            print(f" -> RECEIVED NONE for {code} (Dataset might not exist or connection failed)")
            return
            
        if df.empty:
            print(f" -> EMPTY DataFrame for {code}")
            return
            
        print(f" -> Fetched {len(df)} rows. Columns: {list(df.columns[:5])}...")
        
        # Check for geo column
        geo_col = next((c for c in df.columns if 'geo' in c.lower()), None)
        if not geo_col:
            print(" -> NO GEO COLUMN FOUND")
            return

        # Check overlap
        available_nuts = df[geo_col].unique()
        matches = [n for n in nuts_codes if n in available_nuts]
        print(f" -> Found NUTS matches: {matches}")
        
    except Exception as e:
        print(f" -> ERROR: {e}")

if __name__ == "__main__":
    # Tallinn: EE00
    # Barcelona: ES51
    # Athens: EL30
    # Lisbon: PT17
    target_nuts2 = ["EE00", "ES51", "EL30", "PT17"]
    
    # 1. Patents (NUTS3 usually, but let's check NUTS2 aggregation or if dataset covers it)
    # pat_ep_rtot: Patent applications to the EPO by priority year by NUTS 3 regions
    # We might need NUTS3 codes for this if it doesn't aggregate to NUTS2 in the same dataset
    target_nuts3 = ["EE001", "ES511", "EL303", "PT170"]
    
    check_dataset("pat_ep_rtot", target_nuts3)
    
    # 2. ICT Employment (NUTS2)
    # htec_emp_reg2
    check_dataset("htec_emp_reg2", target_nuts2)
    
    # 3. GVA (NUTS2) - Sector J
    # nama_10r_2gva
    check_dataset("nama_10r_2gva", target_nuts2)
