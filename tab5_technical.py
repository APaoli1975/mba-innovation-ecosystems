# ============================================================================
# TAB 5: TECHNICAL DOCUMENTATION
# ============================================================================

with tab_technical:
    st.header("📖 Technical Documentation")
    st.caption("Application Architecture, Tools, and Implementation Guide")
    
    # Download button for technical manual
    tech_doc = """# Technical Documentation
## Digital Innovation Ecosystems Dashboard

### Appendix: Technical Implementation Guide

---

## 1. Application Overview

### 1.1 Purpose
This Streamlit dashboard provides an interactive analytical platform for examining digital innovation ecosystems across four European cities (Athens, Barcelona, Lisbon, and Tallinn). The application integrates multiple data sources to enable comparative analysis of funding patterns, policy frameworks, and ecosystem performance metrics.

### 1.2 Core Capabilities
- **Multi-source Data Integration**: Eurostat, Dealroom, Crunchbase, StartupBlink, government publications
- **Interactive Visualizations**: 21+ Plotly charts with drill-down capabilities
- **Statistical Analysis**: Correlation analysis, regression modeling, bootstrapping
- **Policy Framework Assessment**: Seven-dimensional scoring system
- **Export Functionality**: Charts exportable as PNG, JPEG, and HTML
- **Academic Integration**: Full journal-ready manuscript embedded

---

## 2. System Architecture

### 2.1 Application Structure

```
mba_analysis/
├── app.py                         # Main Streamlit application (2,400+ lines)
├── src/
│   ├── __init__.py               # Package initialization
│   ├── data_fetchers.py          # API integration and data retrieval
│   └── analysis.py               # Statistical analysis and visualization
├── figures/                      # Auto-generated chart exports
│   ├── tab1/                    # Ecosystem outputs visualizations
│   ├── tab2/                    # Funding sources visualizations
│   └── tab3/                    # Policy correlation visualizations
├── convert_html_to_images.py    # Playwright-based image export script
└── requirements.txt              # Python dependencies
```

### 2.2 Data Flow Architecture

```
[Data Sources] → [data_fetchers.py] → [Session State Cache] → [app.py Tabs]
                                              ↓
                                      [analysis.py] → [Plotly Figures]
                                              ↓
                                      [HTML Export] → [convert_html_to_images.py]
                                              ↓
                                      [PNG/JPEG Files]
```

### 2.3 Caching Strategy
- **Session-based caching**: Application-level cache with DATA_VERSION control
- **Streamlit session state**: Stores fetched data across tab navigation
- **Cache invalidation**: Version bump triggers full data refresh

---

## 3. Technology Stack

### 3.1 Core Framework
- **Streamlit 1.x**: Web application framework
  - Purpose: Interactive dashboard UI with reactive components
  - Key features: Multi-tab layout, sidebar controls, status widgets
  - Documentation: https://docs.streamlit.io

### 3.2 Data Processing Libraries

#### Pandas 2.x
- **Purpose**: Data manipulation and analysis
- **Usage**:
  - DataFrame operations for metric calculations
  - Data cleaning and transformation
  - Merging multi-source datasets
- **Key operations**: `merge()`, `groupby()`, `apply()`, per-capita normalization

#### NumPy 1.x
- **Purpose**: Numerical computing
- **Usage**: Array operations, statistical calculations
- **Key functions**: Random sampling for bootstrapping, array manipulations

#### SciPy 1.x
- **Purpose**: Statistical analysis
- **Usage**:
  - `scipy.stats.pearsonr()`: Correlation analysis
  - `scipy.stats.linregress()`: OLS regression
  - `scipy.stats.spearmanr()`: Rank correlation
- **Application**: Validating policy-performance relationships

### 3.3 Visualization Stack

#### Plotly 5.x
- **Purpose**: Interactive chart generation
- **Chart types used**:
  - Bar charts: Ecosystem rankings, funding comparisons
  - Scatter plots: Correlation analysis with regression lines
  - Heatmaps: Policy dimension scoring
  - Radar charts: Multi-dimensional performance
  - Stacked bar charts: Funding composition
- **Key features**: Hover tooltips, zoom, pan, export capabilities
- **Documentation**: https://plotly.com/python/

### 3.4 Data Acquisition

#### Eurostat API (via `eurostat` package)
- **Purpose**: Official EU statistical data
- **Datasets accessed**:
  - `rd_e_gerdloc`: R&D expenditure by sector and region
  - `nama_10r_2gdp`: Regional GDP (NUTS2 level)
  - `isoc_e_broad`: ICT specialists by region
- **NUTS codes**: NUTS2/NUTS3 regional classification system
- **Documentation**: https://ec.europa.eu/eurostat/data/database

#### HTTP Requests Library
- **Purpose**: Direct API calls for non-Python-packaged sources
- **Used for**: Supplementary data fetching where dedicated Python clients unavailable

### 3.5 Image Export Solution

#### Playwright 1.57.0
- **Purpose**: Browser automation for HTML-to-image conversion
- **Why needed**: Kaleido blocked by corporate group policy
- **Process**:
  1. Launch headless Chromium browser
  2. Load each HTML chart file
  3. Wait for Plotly rendering (1 second delay)
  4. Screenshot at 1200×800 resolution
  5. Export PNG (lossless) and JPEG (quality=90)
- **Installation**: `pip install playwright && playwright install chromium`
- **Documentation**: https://playwright.dev/python/

#### Kaleido (Attempted but Blocked)
- **Original solution**: Direct Plotly image export
- **Issue**: Subprocess blocked by Windows group policy
- **Resolution**: Replaced with Playwright browser-based approach

---

## 4. Data Sources and Methodology

### 4.1 Eurostat Integration
- **Geographic mapping**: Custom NUTS2/NUTS3 code mapping
  ```python
  CITY_MAPPINGS = {
      'Athens': {'nuts2': 'EL30', 'nuts3': 'EL303'},
      'Barcelona': {'nuts2': 'ES51', 'nuts3': 'ES511'},
      'Lisbon': {'nuts2': 'PT17', 'nuts3': 'PT170'},
      'Tallinn': {'nuts2': 'EE00', 'nuts3': 'EE001'}
  }
  ```
- **Normalization**: All financial metrics converted to per-capita values
- **Time range**: 2015-2024 (where available)

### 4.2 Ecosystem Performance Metrics
- **StartupBlink**: Global ecosystem rankings (1,000+ cities)
- **Dealroom**: Startup counts, valuations, unicorn data
- **Crunchbase**: Funding rounds, M&A activity, company profiles
- **Validation**: Cross-referencing across sources for accuracy

### 4.3 Policy Framework Assessment
**Seven-Dimension Scoring (0-5 scale)**:
1. Tax & Financial Incentives: R&D credits, capital gains treatment
2. Regulatory Environment: Business formation ease, labor flexibility
3. Talent & Immigration: Visa policies, education ecosystem
4. Access to Capital: VC availability, public funding programs
5. Digital Infrastructure: Broadband penetration, 5G deployment
6. Governance & Coordination: Policy coherence, multi-stakeholder engagement
7. Ecosystem Support Services: Incubators, accelerators, mentorship

**Scoring methodology**: Document analysis of government publications, OECD reports, and policy databases

---

## 5. Statistical Methods

### 5.1 Correlation Analysis
- **Pearson r**: Linear relationship strength between policy scores and efficiency
- **Spearman ρ**: Rank-based correlation (robustness check)
- **Interpretation thresholds**:
  - |r| > 0.7: Strong relationship
  - 0.4 < |r| < 0.7: Moderate
  - |r| < 0.4: Weak

### 5.2 Regression Modeling
- **OLS Linear Regression**: Policy score → Funding efficiency
- **Equation**: Efficiency = β₀ + β₁(Policy Score) + ε
- **Diagnostics**:
  - R² value (explained variance)
  - p-value (statistical significance)
  - Residual analysis (assumption validation)

### 5.3 Robustness Checks
- **Bootstrapping**: 1,000 iterations for confidence intervals
- **Leave-one-out cross-validation**: Sensitivity to individual observations
- **Purpose**: Address small sample size (n=4) limitations

---

## 6. Installation and Setup

### 6.1 System Requirements
- **Python**: 3.8 or higher
- **Operating System**: Windows, macOS, or Linux
- **RAM**: Minimum 4GB (8GB recommended for large datasets)
- **Storage**: 500MB for dependencies + data

### 6.2 Installation Steps

```bash
# Clone or download project
cd mba_analysis

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers (for image export)
playwright install chromium
```

### 6.3 Dependencies (requirements.txt)
```
streamlit
pandas
plotly
requests
eurostat
openpyxl
scipy
kaleido==0.2.1  # Note: May be blocked by group policy
playwright       # Alternative image export solution
```

---

## 7. Running the Application

### 7.1 Launch Dashboard
```bash
streamlit run app.py
```
- Default port: 8501
- Access via: http://localhost:8501
- Auto-reload: Enabled (code changes trigger refresh)

### 7.2 Configuration Options
**Sidebar controls**:
- **Year range**: Start year (2010-2023), End year (2010-2024)
- **City selection**: Multi-select from Athens, Barcelona, Lisbon, Tallinn
- **Data refresh**: Increment `DATA_VERSION` in code to clear cache

### 7.3 Exporting Charts
**Method 1: One-click button**
- Click "🖼️ Convert Charts to PNG/JPEG" in sidebar
- Waits for conversion completion (~30 seconds)
- Outputs to `figures/tab1/`, `figures/tab2/`, `figures/tab3/`

**Method 2: Manual script**
```bash
python convert_html_to_images.py
```
- Processes all .html files in figures directory
- Generates 2 files per chart (PNG + JPEG)
- Total: 63 files (21 charts × 3 formats)

---

## 8. Code Organization

### 8.1 Main Application (app.py)

**Structure**:
1. **Imports and Configuration** (Lines 1-40)
   - Library imports
   - Streamlit page config
   - Constants and mappings

2. **Sidebar Controls** (Lines 41-90)
   - Year sliders
   - City selection
   - Convert button
   - Data version management

3. **Helper Functions** (Lines 91-173)
   - `save_figure()`: No-op placeholder
   - `map_names()`: NUTS code to city name mapping

4. **Tab Definitions** (Lines 174-2400)
   - Tab 1: Ecosystem Outputs (600 lines)
   - Tab 2: Funding Sources (400 lines)
   - Tab 3: Policy Correlation (800 lines)
   - Tab 4: Academic Paper (2,300 lines)
   - Tab 5: Technical Documentation (This section)

### 8.2 Data Fetchers Module (src/data_fetchers.py)

**Key functions**:
- `get_combined_metrics()`: Main data orchestration function
- `fetch_eurostat_data()`: Eurostat API queries
- `get_benchmark_data()`: StartupBlink, Dealroom integration
- `normalize_per_capita()`: Population-based normalization

**Return structure**:
```python
{
    'benchmarks': DataFrame,  # Ecosystem rankings, unicorns
    'rd_data': DataFrame,     # R&D expenditure
    'gdp_data': DataFrame,    # Regional GDP
    'ict_data': DataFrame,    # ICT specialists
    'funding_data': DataFrame # VC/Public funding
}
```

### 8.3 Analysis Module (src/analysis.py)

**Key components**:
- **CITY_COLOR_MAP**: Consistent color scheme across charts
- **create_correlation_plot()**: Scatter with regression line
- **calculate_efficiency()**: ROI metric computation
- **policy_score_calculation()**: Seven-dimension aggregation

---

## 9. Performance Optimization

### 9.1 Data Caching
- **Session state persistence**: Avoids re-fetching on tab navigation
- **In-memory storage**: DataFrames cached in `st.session_state`
- **Cache invalidation**: `DATA_VERSION` variable controls refresh

### 9.2 Rendering Optimization
- **Lazy loading**: Charts rendered only when tab is active
- **Plotly performance**: Use `use_container_width=True` for responsive sizing
- **No unnecessary re-renders**: Streamlit's reactive model minimizes redundant computation

### 9.3 Image Export Efficiency
- **Batch processing**: All 21 charts converted in single script run
- **Parallel potential**: Could be parallelized (current: sequential)
- **Storage**: PNG files 10-75KB, JPEG 35-55KB (smaller than HTML ~4.8MB each)

---

## 10. Troubleshooting

### 10.1 Common Issues

**Issue: "Kaleido subprocess blocked"**
- **Cause**: Corporate group policy restriction
- **Solution**: Use Playwright-based `convert_html_to_images.py` script
- **Verification**: Button shows success message with file count

**Issue: "ModuleNotFoundError: No module named 'eurostat'"**
- **Cause**: Dependencies not installed
- **Solution**: `pip install -r requirements.txt`

**Issue: "NUTS code not found"**
- **Cause**: Eurostat dataset updates changed regional codes
- **Solution**: Verify `CITY_MAPPINGS` dictionary, update NUTS codes if needed

**Issue: Charts not displaying**
- **Cause**: Data fetch failure or empty DataFrame
- **Solution**: Check browser console for errors, verify internet connection

### 10.2 Debug Mode
Enable verbose logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

---

## 11. Extending the Dashboard

### 11.1 Adding a New City
1. Identify NUTS2/NUTS3 codes from Eurostat
2. Add to `CITY_MAPPINGS` dictionary
3. Source ecosystem data (StartupBlink, Dealroom)
4. Conduct policy framework assessment
5. Update city selection default in sidebar

### 11.2 Adding New Metrics
1. Identify data source and API endpoint
2. Add fetch function to `data_fetchers.py`
3. Integrate into `get_combined_metrics()` return bundle
4. Create visualization in appropriate tab
5. Document methodology in academic paper tab

### 11.3 Custom Visualizations
**Template**:
```python
fig = go.Figure()
fig.add_trace(go.Bar(
    x=df['city'],
    y=df['metric'],
    marker_color=[CITY_COLOR_MAP[c] for c in df['city']]
))
fig.update_layout(title="Chart Title", height=500)
st.plotly_chart(fig, use_container_width=True)
```

---

## 12. Deployment Considerations

### 12.1 Streamlit Cloud
- **Free hosting**: streamlit.io/cloud
- **Requirements**: GitHub repository, requirements.txt
- **Secrets management**: Streamlit secrets for API keys
- **Auto-deploy**: Push to main branch triggers redeploy

### 12.2 Docker Containerization
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt && playwright install-deps && playwright install chromium
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

### 12.3 Performance at Scale
- **Concurrent users**: Streamlit handles 100+ concurrent (cloud tier dependent)
- **Data refresh**: Consider scheduled batch updates vs. real-time fetching
- **Caching**: Implement Redis for multi-user shared cache

---

## 13. Citation and Licensing

### 13.1 Data Attribution
- **Eurostat**: © European Union, https://ec.europa.eu/eurostat
- **StartupBlink**: Global Startup Ecosystem Index, https://www.startupblink.com
- **Dealroom**: European startup database, https://dealroom.co
- **Crunchbase**: Company and funding database, https://www.crunchbase.com

### 13.2 Code License
This dashboard is developed for academic research purposes. For reuse, please:
1. Cite the associated dissertation
2. Acknowledge data sources per their terms
3. Respect API rate limits and usage policies

---

## 14. Technical Specifications

### 14.1 System Metrics
- **Lines of code**: ~2,400 (app.py) + ~800 (modules) = 3,200 total
- **Charts generated**: 21 interactive visualizations
- **Data points**: ~500+ metrics across 4 cities and 10 years
- **Dependencies**: 8 core Python packages
- **Export formats**: 3 (PNG, JPEG, HTML)

### 14.2 Performance Benchmarks
- **Initial load**: ~5-10 seconds (data fetching + cache)
- **Tab navigation**: Instant (cached data)
- **Chart rendering**: <1 second per chart
- **Image export**: ~30-60 seconds for all 21 charts
- **Memory usage**: ~150-300MB (typical session)

---

## 15. Contact and Support

For technical questions, implementation details, or collaboration inquiries related to this dashboard, refer to the associated dissertation or contact the research team through institutional channels.

**Version**: 1.0 (DATA_VERSION 103)
**Last Updated**: December 2025
**Platform**: Streamlit 1.x + Python 3.10+

---

## Appendix A: Key Code Snippets

### A.1 Data Fetching Example
```python
def get_combined_metrics(cities, start_year, end_year):
    benchmark_df = get_benchmark_data(cities)
    rd_df = fetch_eurostat_data('rd_e_gerdloc', cities, start_year, end_year)
    gdp_df = fetch_eurostat_data('nama_10r_2gdp', cities, start_year, end_year)
    
    return {
        'benchmarks': benchmark_df,
        'rd_data': rd_df,
        'gdp_data': gdp_df
    }
```

### A.2 Policy Efficiency Calculation
```python
def calculate_efficiency(ecosystem_value, public_funding, population):
    per_capita_value = (ecosystem_value / population) * 1_000_000
    per_capita_funding = (public_funding / population) * 1_000_000
    efficiency = (per_capita_value / per_capita_funding) * 100
    return efficiency
```

### A.3 Correlation Analysis
```python
from scipy import stats

correlation_results = {
    'pearson_r': stats.pearsonr(policy_scores, efficiency_metrics),
    'spearman_rho': stats.spearmanr(policy_scores, efficiency_metrics)
}
```

---

*End of Technical Documentation*
"""
    
    st.download_button(
        label="📥 Download Technical Manual (Markdown)",
        data=tech_doc,
        file_name="technical_documentation.md",
        mime="text/markdown",
        help="Download complete technical manual for dissertation appendix"
    )
    
    st.divider()
    
    # Display technical documentation sections
    st.markdown("""
    ## 1. Application Overview
    
    ### 1.1 Purpose
    This Streamlit dashboard provides an interactive analytical platform for examining digital innovation ecosystems 
    across four European cities (Athens, Barcelona, Lisbon, and Tallinn). The application integrates multiple data 
    sources to enable comparative analysis of funding patterns, policy frameworks, and ecosystem performance metrics.
    
    ### 1.2 Core Capabilities
    - **Multi-source Data Integration**: Eurostat, Dealroom, Crunchbase, StartupBlink
    - **Interactive Visualizations**: 21+ Plotly charts with drill-down capabilities
    - **Statistical Analysis**: Correlation analysis, regression modeling, bootstrapping
    - **Policy Framework Assessment**: Seven-dimensional scoring system
    - **Export Functionality**: Charts exportable as PNG, JPEG, and HTML
    - **Academic Integration**: Full journal-ready manuscript embedded
    
    ---
    
    ## 2. Technology Stack
    
    ### 2.1 Core Framework
    """)
    
    # Create technology stack table
    tech_stack = {
        'Component': ['Streamlit', 'Pandas', 'Plotly', 'NumPy', 'SciPy', 'Eurostat API', 'Playwright', 'Python'],
        'Version': ['1.x', '2.x', '5.x', '1.x', '1.x', 'Latest', '1.57.0', '3.10+'],
        'Purpose': [
            'Web application framework',
            'Data manipulation and analysis',
            'Interactive visualizations',
            'Numerical computing',
            'Statistical analysis',
            'EU official data access',
            'Browser automation for image export',
            'Core programming language'
        ],
        'Documentation': [
            'https://docs.streamlit.io',
            'https://pandas.pydata.org',
            'https://plotly.com/python/',
            'https://numpy.org',
            'https://scipy.org',
            'https://ec.europa.eu/eurostat',
            'https://playwright.dev/python/',
            'https://python.org'
        ]
    }
    
    import pandas as pd
    tech_df = pd.DataFrame(tech_stack)
    st.dataframe(tech_df, use_container_width=True, hide_index=True)
    
    st.markdown("""
    ---
    
    ## 3. System Architecture
    
    ### 3.1 File Structure
    ```
    mba_analysis/
    ├── app.py                         # Main Streamlit application (2,400+ lines)
    ├── src/
    │   ├── __init__.py               # Package initialization
    │   ├── data_fetchers.py          # API integration and data retrieval
    │   └── analysis.py               # Statistical analysis and visualization
    ├── figures/                      # Auto-generated chart exports
    │   ├── tab1/                    # Ecosystem outputs (13 charts)
    │   ├── tab2/                    # Funding sources (5 charts)
    │   └── tab3/                    # Policy correlation (3 charts)
    ├── convert_html_to_images.py    # Playwright-based image conversion
    └── requirements.txt              # Python dependencies
    ```
    
    ### 3.2 Data Flow
    ```
    [Data Sources] → [data_fetchers.py] → [Session Cache] → [Dashboard Tabs]
                                                 ↓
                                        [analysis.py] → [Plotly Charts]
                                                 ↓
                                        [HTML Export] → [PNG/JPEG via Playwright]
    ```
    
    ---
    
    ## 4. Installation and Setup
    
    ### 4.1 System Requirements
    - **Python**: 3.8 or higher
    - **RAM**: Minimum 4GB (8GB recommended)
    - **Storage**: 500MB for dependencies + data
    
    ### 4.2 Installation Steps
    ```bash
    # Install dependencies
    pip install -r requirements.txt
    
    # Install Playwright browsers (for image export)
    playwright install chromium
    
    # Run application
    streamlit run app.py
    ```
    
    ---
    
    ## 5. Key Features
    
    ### 5.1 Interactive Dashboard
    - **Tab 1**: Ecosystem Outputs & Evaluation (13 visualizations)
    - **Tab 2**: Funding Sources & Investment (5 visualizations)
    - **Tab 3**: Funding-Output Correlation (3 visualizations)
    - **Tab 4**: Full Academic Paper (7,500+ words)
    - **Tab 5**: Technical Documentation (This tab)
    
    ### 5.2 Data Sources
    - **Eurostat**: Official EU statistics (R&D, GDP, ICT specialists)
    - **StartupBlink**: Global ecosystem rankings
    - **Dealroom**: Startup valuations and unicorn data
    - **Crunchbase**: Funding rounds and M&A activity
    - **Government Publications**: Policy framework assessments
    
    ### 5.3 Statistical Methods
    - **Correlation Analysis**: Pearson r, Spearman ρ
    - **Regression Modeling**: OLS linear regression
    - **Robustness Checks**: Bootstrap resampling, leave-one-out validation
    - **Normalization**: Per-capita adjustments for fair comparison
    
    ---
    
    ## 6. Image Export Solution
    
    ### 6.1 Challenge
    Kaleido (standard Plotly image export) is blocked by Windows group policy in many corporate/academic environments.
    
    ### 6.2 Solution
    **Playwright Browser Automation**:
    - Launches headless Chromium browser
    - Loads HTML chart files
    - Takes high-resolution screenshots
    - Exports both PNG (lossless) and JPEG (optimized)
    
    ### 6.3 Usage
    Click **"🖼️ Convert Charts to PNG/JPEG"** button in sidebar to generate all 42 image files (21 charts × 2 formats).
    
    ---
    
    ## 7. Performance Metrics
    """)
    
    # Performance metrics table
    perf_metrics = {
        'Metric': [
            'Total Lines of Code',
            'Number of Charts',
            'Data Points',
            'Export Formats',
            'Initial Load Time',
            'Chart Render Time',
            'Image Export Time',
            'Memory Usage'
        ],
        'Value': [
            '~3,200',
            '21',
            '500+',
            '3 (PNG, JPEG, HTML)',
            '5-10 seconds',
            '<1 second per chart',
            '30-60 seconds (all charts)',
            '150-300 MB'
        ]
    }
    
    perf_df = pd.DataFrame(perf_metrics)
    st.dataframe(perf_df, use_container_width=True, hide_index=True)
    
    st.markdown("""
    ---
    
    ## 8. Data Attribution
    
    - **Eurostat**: © European Union, https://ec.europa.eu/eurostat
    - **StartupBlink**: Global Startup Ecosystem Index, https://www.startupblink.com
    - **Dealroom**: European startup database, https://dealroom.co
    - **Crunchbase**: Company and funding database, https://www.crunchbase.com
    
    ---
    
    ## 9. Citation
    
    When referencing this dashboard in academic work:
    
    > [Author]. (2025). *Digital Innovation Ecosystems Dashboard: A Comparative Analysis of European Cities*. 
    > Interactive Streamlit Application. [Include dissertation reference]
    
    ---
    
    ## 10. Version Information
    
    - **Version**: 1.0
    - **DATA_VERSION**: 103
    - **Last Updated**: December 2025
    - **Platform**: Streamlit 1.x + Python 3.10+
    - **License**: Academic research use
    
    ---
    
    *For detailed code examples, API documentation, and troubleshooting guides, download the complete technical manual above.*
    """)
