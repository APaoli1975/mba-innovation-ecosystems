import pandas as pd
import src.analysis as analysis
import numpy as np

def test_interpolation():
    print("Testing Interpolation Logic...")
    
    # Create valid dummy data with a gap
    # Year 2017 is missing for City A
    data = {
        'year': [2015, 2016, 2018, 2019],
        'geo': ['CityA', 'CityA', 'CityA', 'CityA'],
        'value': [100.0, 110.0, 130.0, 140.0],
        'unit': ['EUR', 'EUR', 'EUR', 'EUR']
    }
    df = pd.DataFrame(data)
    
    print("Original Data (Missing 2017):")
    print(df)
    
    filled = analysis.fill_missing_values(df, 'geo', 'year', 'value', 2015, 2019)
    
    print("\nFilled Data:")
    print(filled.sort_values('year'))
    
    # Check 2017
    row_2017 = filled[filled['year'] == 2017]
    if row_2017.empty:
        print("FAIL: 2017 still missing.")
    else:
        val = row_2017['value'].values[0]
        expected = 120.0 # Linear between 110 and 130
        if abs(val - expected) < 0.01:
            print(f"PASS: 2017 value interpolated correctly ({val}).")
        else:
            print(f"FAIL: 2017 value incorrect. Got {val}, expected {expected}.")

if __name__ == "__main__":
    test_interpolation()
