# Analyzing Customer Behavior in Online Shopping

## Project Overview
This project analyzes online shopping data to uncover patterns, customer preferences, and trends to support marketing and sales decisions.

## Project Structure
```
data analysis project/
├── data/
│   ├── raw/
│   │   └── online_shopping_data.csv    # Raw data file
│   └── processed/
│       └── cleaned_data.csv            # Cleaned data output
├── notebooks/
│   ├── 01_data_cleaning.ipynb          # Data cleaning & preparation
│   ├── 02_exploratory_analysis.ipynb   # Purchase behavior analysis
│   ├── 03_rfm_segmentation.ipynb       # Customer segmentation
│   └── 04_predictive_modeling.ipynb    # Sales forecasting
├── scripts/
│   ├── data_preprocessing.py           # Data cleaning module
│   ├── analysis.py                     # Analysis functions
│   └── visualization.py                # Visualization functions
├── sql/
│   └── queries.sql                     # SQL queries for analysis
├── reports/
│   └── final_report.pdf                # Final analysis report
├── dashboard/
│   └── excel_dashboard.xlsx            # Excel dashboard template
└── README.md                           # This file
```

## Installation

### Prerequisites
- Python 3.8+
- pip package manager

### Install Dependencies

**Option 1: Using Virtual Environment (Recommended)**
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

**Option 2: Direct Installation**
```bash
pip install -r requirements.txt
```

## Quick Start

### 1. Prepare Your Data
Place your CSV file in `data/raw/online_shopping_data.csv`

**Expected columns:**
- Customer ID
- Order ID
- Order Date
- Product Category
- Product Name
- Quantity
- Price
- Total Amount
- Payment Method
- City / Location

### 2. Run the Analysis

#### Option A: Run Jupyter Notebooks (Recommended for learning)
```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Open notebooks in order:
# 1. 01_data_cleaning.ipynb
# 2. 02_exploratory_analysis.ipynb
# 3. 03_rfm_segmentation.ipynb
# 4. 04_predictive_modeling.ipynb
```

#### Option B: Run Python Scripts
```bash
# Run complete analysis pipeline
python scripts/data_preprocessing.py
python scripts/analysis.py
python scripts/visualization.py
```

### 3. View Results
- **Visualizations:** Check `notebooks/` for interactive charts
- **SQL Queries:** See `sql/queries.sql` for database analysis
- **Excel Dashboard:** Open `dashboard/excel_dashboard.xlsx`

## Key Analyses

### 1. Data Cleaning & Preparation
- Handle missing values
- Convert date formats
- Create new features (Month, Year, Season, CLV)

### 2. Purchase Behavior Analysis
- Purchase frequency distribution
- Most popular product categories
- Average order value analysis

### 3. Seasonal & Trend Analysis
- Monthly sales trends
- Seasonal product demand
- Day of week patterns

### 4. Customer Segmentation (RFM)
- Recency, Frequency, Monetary analysis
- Customer segment identification
- High-value customer detection

### 5. Predictive Modeling
- Sales forecasting using Random Forest
- Feature importance analysis
- 30-day sales predictions

## Business Insights

### Marketing Strategies
1. **VIP Loyalty Program** for Champions segment
2. **Win-Back Campaign** for At-Risk customers
3. **New Customer Onboarding** program
4. **Upselling/Cross-selling** to Loyal customers
5. **Seasonal Campaign Optimization**

### Expected Impact
- Total Potential Revenue Increase: **25-35% annually**
- Customer Retention Improvement: **15-20%**
- Average Order Value Increase: **20-25%**

## Key Performance Indicators (KPIs)

| Category | KPI | Target |
|----------|-----|--------|
| Revenue | Total Revenue Growth | >15% YoY |
| Customer | Customer Lifetime Value | Increasing |
| Customer | Repeat Purchase Rate | >30% |
| Order | Average Order Value | Increasing |
| Retention | Churn Rate | <10% |

## Technologies Used
- **Python:** Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn
- **SQL:** Complex queries, aggregations, window functions
- **Excel:** Pivot Tables, Power Query, Dashboards
- **Jupyter:** Interactive data analysis

## Author
Created as a comprehensive data analytics portfolio project.

## License
This project is open source and available for educational purposes.

## Contact
For questions or feedback, please open an issue on GitHub.
