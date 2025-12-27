import eurostat
import time

def benchmark():
    start = time.time()
    print("Fetching demo_r_pjanaggr3...")
    try:
        # Try fetching without filters first to see raw speed
        # This dataset is HUGE (~100MB+ sometimes), so downloading the whole DF is bad.
        # But the python-eurostat library often downloads the whole file unless filtered.
        # Let's see if we can filter by geo in the call?
        # get_data_df CACHES data? or downloads fresh?
        
        # We'll try to fetch just the structure or a small subset if possible
        # but the library is simple.
        
        df = eurostat.get_data_df("demo_r_pjanaggr3")
        print(f"Fetch complete. Rows: {len(df)}")
    except Exception as e:
        print(f"Error: {e}")
    
    end = time.time()
    print(f"Time taken: {end - start:.2f} seconds")

if __name__ == "__main__":
    benchmark()
