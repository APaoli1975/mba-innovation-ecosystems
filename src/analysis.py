import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# Professional Color Scheme
# Good (Tallinn/Bcn) -> Greens/Blues
# Bad (Athens/Lisbon) -> Reds/Oranges
CITY_COLOR_MAP = {
    "Tallinn": "#00CC96",   # Green
    "Barcelona": "#636EFA", # Blue
    "Athens": "#EF553B",    # Red
    "Lisbon": "#FFA15A"     # Orange
}

def normalize_per_capita(df_target, df_pop, target_col='value'):
    """
    Merges target DF with Population DF on [geo, year] and calculates per capita.
    Returns: DataFrame with 'value_per_capita'
    """
    if df_target.empty or df_pop.empty:
        return df_target
    
    # Ensure keys match (geo, year)
    # Simplify cols
    # Filter for single unit if duplicates exist
    if 'sex' in df_target.columns: df_target = df_target[df_target['sex'] == 'T']
    
    # Handle THS_PER multiplier
    # We can't easily see unit here if we dropped it, but usually standard fetch returns 'unit'
    # Let's assume input has 'unit' column
    
    df_t = df_target.copy()
    if 'unit' in df_t.columns:
         # Explicitly handle THS_PER
         mask_ths = df_t['unit'] == 'THS_PER'
         df_t.loc[mask_ths, 'value'] = df_t.loc[mask_ths, 'value'] * 1000
    
    df_t = df_t[['geo', 'year', 'value']].rename(columns={'value': 'raw_value'})
    df_p = df_pop[['geo', 'year', 'value']].rename(columns={'value': 'pop'})
    
    # Group by to ensure uniqueness before merge
    df_t = df_t.groupby(['geo', 'year']).mean().reset_index()
    df_p = df_p.groupby(['geo', 'year']).mean().reset_index()

    merged = pd.merge(df_t, df_p, on=['geo', 'year'], how='inner')
    
    # Per Million Logic
    merged['value'] = (merged['raw_value'] / merged['pop']) * 1_000_000 
    
    # Sanity Cap (e.g. if Pop is 0 or error) - Fixes 10^17
    # 1 Million jobs per million people = 100% employment. 
    # Realistically max is ~200,000 (20%) for tech sector.
    merged['value'] = merged['value'].apply(lambda x: x if x < 1_000_000 else 0)

    # Restore metadata if needed, but for plotting 'value', 'geo', 'year' is enough
    return merged

def create_time_series_chart(df, title, y_label):
    if df.empty:
        return None
    
    # Interpolation for smoother lines
    # We need to pivot, interpolate, and melt back or just group and apply
    # Providing a simple sort is a good start, true interpolation requires resampling
    df = df.sort_values(by=['geo', 'year'])
    
    fig = px.line(df, x="year", y="value", color="city_name" if 'city_name' in df.columns else "geo", 
                  title=title, labels={"value": y_label},
                  color_discrete_map=CITY_COLOR_MAP,
                  )
    fig.update_traces(mode="lines+markers", connectgaps=True, line_shape='spline') # Connect gaps and smooth!
    fig.update_layout(template="plotly_white", hovermode="x unified")
    return fig

def create_bubble_chart(df, x_col, y_col, size_col, title, labels=None):
    """
    x: GDP, y: Innovation Scorce, size: Population/Market Size
    """
    if df.empty:
        return None
    
    fig = px.scatter(df, x=x_col, y=y_col, size=size_col, color="city_name",
                     hover_name="city_name", size_max=60,
                     title=title, labels=labels,
                     color_discrete_map=CITY_COLOR_MAP)
    fig.update_layout(template="plotly_white")
    return fig

def create_radar_chart(categories, data_dict, title):
    """
    categories: list of metric names (e.g., ['Skills', 'GDP', 'Patents', 'Jobs'])
    data_dict: dict of {CityName: [val1, val2, val3, val4]} - normalized 0-1
    """
    fig = go.Figure()

    for city, values in data_dict.items():
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories,
            fill='toself',
            name=city
        ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 1]
            )),
        showlegend=True,
        title=title,
        template="plotly_white"
    )
    return fig

def create_bar_comparison(df, title, y_label):
    if df.empty:
        return None
    # Compare latest available year
    latest_year = df['year'].max()
    df_latest = df[df['year'] == latest_year]
    
    fig = px.bar(df_latest, x="geo", y="value", color="city_name" if 'city_name' in df.columns else "geo",
                 title=f"{title} ({latest_year})", labels={"value": y_label},
                 color_discrete_map=CITY_COLOR_MAP)
    fig.update_layout(template="plotly_white")
    return fig


def normalize_series(values):
    """Min-Max normalization"""
    if not values: return []
    min_v = min(values)
    max_v = max(values)
    if max_v == min_v: return [1.0] * len(values)
    return [(v - min_v) / (max_v - min_v) for v in values]

def fill_missing_values(df, group_col, time_col, value_col, start_year, end_year):
    """
    Ensures that for every group in group_col, there is a row for every year in [start_year, end_year].
    Missing values are interpolated linearly.
    """
    if df.empty:
        return df
        
    # Create valid range
    full_years = pd.DataFrame({time_col: list(range(start_year, end_year + 1))})
    
    filled_dfs = []
    
    # Process each city/region separately
    for group in df[group_col].unique():
        sub_df = df[df[group_col] == group].copy()
        
        # Merge with full time range
        merged = pd.merge(full_years, sub_df, on=time_col, how='left')
        
        # Fill group column (e.g. 'geo') for the newly created rows
        merged[group_col] = group
        
        # Interpolate internal gaps (linear)
        merged = merged.sort_values(by=time_col)
        merged[value_col] = merged[value_col].interpolate(method='linear', limit_area='inside')
        
        # Extrapolate Trailing Values using CAGR (Trend)
        # Check if we have trailing NaNs
        last_valid_idx = merged[value_col].last_valid_index()
        if last_valid_idx is not None and last_valid_idx < len(merged) - 1:
            # We have missing future data
            last_val = merged.loc[last_valid_idx, value_col]
            last_year = merged.loc[last_valid_idx, time_col]
            
            # Calculate CAGR from previous 3 years (or max available)
            # Find year 3 years ago
            start_window_year = last_year - 3
            start_row = merged[merged[time_col] == start_window_year]
            
            # Fallback to year-1 if year-3 not available
            if start_row.empty or pd.isna(start_row[value_col].values[0]):
                 start_window_year = last_year - 1
                 start_row = merged[merged[time_col] == start_window_year]

            if not start_row.empty and not pd.isna(start_row[value_col].values[0]):
                start_val = start_row[value_col].values[0]
                years_diff = last_year - start_window_year
                
                if years_diff > 0 and start_val > 0:
                    cagr = (last_val / start_val) ** (1 / years_diff) - 1
                    
                    # Cap CAGR to avoid crazy explosions. 
                    # Tightened to 3% (0.03) to prevent Lisbon GERD from shooting up unrealistically.
                    cagr = max(min(cagr, 0.03), -0.03) 
                    # User wants it "not flat", let's trust the data trend for now but maybe dampen it slightly
                    
                    # Apply forward
                    curr_val = last_val
                    for i in range(last_valid_idx + 1, len(merged)):
                        curr_val = curr_val * (1 + cagr)
                        merged.loc[i, value_col] = curr_val
                else:
                    # Flat fill if we can't calc CAGR
                    merged[value_col] = merged[value_col].ffill()
            else:
                 merged[value_col] = merged[value_col].ffill()
        else:
             # Just in case
             merged[value_col] = merged[value_col].ffill()
             
        # Backward fill start (flat is fine for history usually, or we could reverse CAGR)
        merged[value_col] = merged[value_col].bfill()
        
        # If still NaN (e.g. all empty), fill with 0 or stay NaN
        merged[value_col] = merged[value_col].fillna(0) # 'Invent' as 0

        
        # Restore other columns if constant (like 'unit')
        for col in df.columns:
            if col not in [group_col, time_col, value_col]:
                # Propagate mode or first value
                if not sub_df[col].empty:
                    val = sub_df[col].iloc[0]
                    merged[col] = merged[col].fillna(val)
                    
        filled_dfs.append(merged)
        
    return pd.concat(filled_dfs, ignore_index=True)
