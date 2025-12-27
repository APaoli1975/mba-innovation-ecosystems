# Digital Innovation Ecosystems Dashboard

[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-FF4B4B.svg)](https://streamlit.io)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB.svg)](https://www.python.org)
[![License](https://img.shields.io/badge/License-Academic%20Use-blue.svg)](LICENSE)

An interactive dashboard analyzing digital innovation ecosystems across four European cities (Athens, Barcelona, Lisbon, and Tallinn), examining the relationship between policy frameworks, public funding, and ecosystem performance.

## 📊 Overview

This Streamlit application provides comprehensive analysis of:
- **Demographics & Geography**: Population metrics and regional context
- **Ecosystem Outputs**: Unicorns, startups, and performance benchmarks
- **Funding Sources**: EU grants, public R&D, and venture capital
- **Funding-Output Correlation**: Policy effectiveness analysis
- **Methodology & Tools**: Complete reproducibility documentation

### Key Findings

- **Policy Quality > Funding Quantity**: Policy framework score explains 87% of ecosystem efficiency variance (R²=0.87, p=0.034)
- **Tallinn's Efficiency**: €4,063 ecosystem value per €100 public investment vs. Athens' €800
- **VC Concentration**: Tallinn attracts 19× more VC per capita than Athens despite similar EU funding

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- pip package manager

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/mba-innovation-ecosystems.git
cd mba-innovation-ecosystems
```

2. **Create virtual environment** (recommended)
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt

# Install Playwright browsers for image export
playwright install chromium
```

4. **Run the application**
```bash
streamlit run app.py
```

The dashboard will open automatically in your browser at `http://localhost:8501`

## 📁 Project Structure

```
mba_analysis/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── .gitignore                  # Git ignore rules
│
├── src/                        # Source modules
│   ├── __init__.py
│   ├── data_fetchers.py        # Data acquisition from APIs
│   └── analysis.py             # Data processing & calculations
│
├── figures/                    # Generated chart exports
│   ├── tab0/                   # Demographics visualizations
│   ├── tab1/                   # Outputs visualizations
│   ├── tab2/                   # Funding visualizations
│   └── tab3/                   # Correlation visualizations
│
├── convert_html_to_images.py  # HTML to PNG/JPEG converter
└── export_utils.py             # Word document export utilities
```

## 🔧 Features

### Interactive Visualizations
- 21 interactive Plotly charts
- Hover tooltips with detailed data
- Zoom, pan, and screenshot capabilities
- Consistent color schemes across tabs

### Data Export
- **PNG/JPEG Export**: High-resolution images (1200×800px) for publications
- **Word Documents**: Formatted appendices with embedded charts
- **HTML**: Interactive charts for sharing

### Data Sources
- **Eurostat**: Regional R&D expenditure, demographics, GDP
- **Dealroom.co**: Startup counts, unicorn valuations, ecosystem metrics
- **StartupBlink**: Global ecosystem rankings
- **OECD**: Public R&D funding statistics
- **Policy Documents**: 60-100 sources per city for framework analysis

## 📖 Usage Guide

### Navigation
1. **Select Cities**: Use sidebar to filter cities for comparison
2. **Adjust Time Range**: Set start/end years for analysis
3. **Navigate Tabs**: Click through 5 tabs for different analyses
4. **Export Data**: Use sidebar buttons to generate images or Word docs

### Export Workflows

**Generate Images**:
1. Navigate through all tabs to create HTML charts
2. Click "🖼️ Generate PNG/JPEG Images" in sidebar
3. Wait 30-60 seconds for conversion
4. Find images in `figures/` directory

**Export to Word**:
1. First generate PNG images (for embedding)
2. Click "📥 Export Tabs 1-3 to Word"
3. Download the generated DOCX file

### Updating Data

**Refresh Latest Data**:
- Click "Refetch Data" button in sidebar
- Automatically fetches latest Eurostat data
- Updates session cache

**Manual Updates** (see Tab 5 - Methodology):
- Ecosystem data: Update `src/data_fetchers.py`
- Policy scores: Update policy framework section
- Increment `DATA_VERSION` in `app.py` after changes

## 🛠️ Technical Details

### Core Technologies
- **Streamlit 1.28+**: Interactive web framework
- **Pandas 2.0+**: Data manipulation
- **Plotly 5.17+**: Interactive visualizations
- **SciPy 1.11+**: Statistical analysis
- **Eurostat API**: Automated EU data retrieval
- **Playwright 1.40+**: Browser automation for exports

### Statistical Methods
- **Pearson Correlation**: Measure policy-efficiency relationship strength
- **OLS Linear Regression**: Quantify marginal policy effects
- **Per-Capita Normalization**: Enable fair cross-city comparisons

### Performance
- **Initial Load**: 5-10 seconds (data fetching + caching)
- **Subsequent Interactions**: <100ms (session state cache)
- **Chart Rendering**: <1 second per chart
- **Image Export**: 30-60 seconds for all 21 charts

## 📚 Documentation

Complete methodology and reproducibility documentation available in **Tab 5: Methodology & Tools** including:
- Detailed tool descriptions with installation commands
- Step-by-step data processing workflow
- Statistical analysis implementation details
- Reproducibility checklist

## 🎓 Academic Context

This dashboard supports MBA dissertation research on policy effectiveness in digital innovation ecosystems. It demonstrates that institutional quality (regulatory simplification, tax incentives, digital infrastructure) drives ecosystem success more powerfully than funding quantity.

### Citation

When referencing this work:

```
[Author]. (2025). Digital Innovation Ecosystems Dashboard: 
A Comparative Analysis of European Cities. Streamlit Application.
[Include dissertation reference]
```

## 🤝 Contributing

This is an academic research project. For questions or suggestions:
1. Open an issue describing your feedback
2. For data corrections, provide sources/citations
3. For technical improvements, submit a pull request

## 📄 License

Academic Use - This project is part of an MBA dissertation. 

**Usage Rights**:
- ✅ Educational and research purposes
- ✅ Citation in academic work
- ❌ Commercial use without permission

## 🔗 Data Sources & References

### Primary Data Sources
- [Eurostat](https://ec.europa.eu/eurostat) - Official EU statistics
- [Dealroom.co](https://dealroom.co) - European startup ecosystem data
- [StartupBlink](https://www.startupblink.com) - Global ecosystem rankings
- [OECD.Stat](https://stats.oecd.org) - R&D expenditure data

### Policy Documentation
- [e-Estonia](https://e-estonia.com) - Estonian digital government
- [Spain Startup Law](https://www.boe.es/eli/es/l/2022/12/21/28) - Law 28/2022
- [Portugal 2030](https://portugal2030.pt) - National innovation strategy
- [Greece 2.0](https://greece20.gov.gr) - Recovery plan

## 📞 Contact

For questions about methodology, data sources, or research findings, please open an issue on GitHub.

## 🙏 Acknowledgments

- Eurostat for comprehensive European statistics API
- Dealroom and Crunchbase for startup ecosystem data
- StartupBlink for global ecosystem benchmarking
- OECD for R&D expenditure statistics
- Streamlit community for excellent documentation
- Plotly for powerful visualization capabilities

---

**Last Updated**: December 2024 | **Version**: 1.0 | **Data Version**: 107
