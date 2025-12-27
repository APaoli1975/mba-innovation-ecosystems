import eurostat
import pandas as pd

def check_gva():
    print("Checking nama_10r_3gva (NUTS 3)...")
    try:
        # NUTS 3 GVA
        df = eurostat.get_data_df("nama_10r_3gva")
        if df.empty:
            print(" -> EMPTY")
        else:
            print(f" -> Success! {len(df)} rows.")
            print(df.head(2))
    except Exception as e:
        print(f" -> ERROR: {e}")

if __name__ == "__main__":
    check_gva()
