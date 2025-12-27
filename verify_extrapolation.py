import pandas as pd
import src.analysis as analysis
import numpy as np

def test_extrapolation():
    print("Testing Extrapolation (CAGR) Logic...")
    
    # Dummy data: Growing trend 2018-2020, Missing 2021-2023
    data = {
        'year': [2018, 2019, 2020],
        'geo': ['CityTrend', 'CityTrend', 'CityTrend'],
        'value': [100.0, 110.0, 121.0], # 10% growth
        'unit': ['EUR', 'EUR', 'EUR']
    }
    df = pd.DataFrame(data)
    
    print("Original Data (Ends 2020):")
    print(df)
    
    # Fill up to 2023
    filled = analysis.fill_missing_values(df, 'geo', 'year', 'value', 2018, 2023)
    
    print("\nFilled Data (2021-2023 invented):")
    print(filled[['year', 'value']])
    
    # Check 2021
    val_2021 = filled[filled['year'] == 2021]['value'].values[0]
    # Expected: 121 * 1.1 = 133.1
    print(f"2021 Value: {val_2021:.2f}")
    
    if val_2021 > 121.0:
        print("PASS: Trend is growing")
    else:
        print("FAIL: Trend is flat or declining")

if __name__ == "__main__":
    test_extrapolation()
