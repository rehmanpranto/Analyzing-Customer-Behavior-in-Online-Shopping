# Quick Start Guide
## Analyzing Customer Behavior in Online Shopping

---

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies

```bash
cd "data analysis project"
pip install -r requirements.txt
```

### Step 2: Generate Sample Data (Optional)

If you don't have data, generate sample data:

```bash
python scripts/generate_sample_data.py
```

This creates a realistic dataset with 10,000 orders in `data/raw/online_shopping_data.csv`.

### Step 3: Run the Analysis

**Option A: Jupyter Notebook (Recommended for Learning)**

```bash
jupyter notebook notebooks/01_complete_analysis.ipynb
```

Then run all cells sequentially.

**Option B: Python Scripts**

```bash
# Step 1: Clean and prepare data
python scripts/data_preprocessing.py

# Step 2: Run analysis
python scripts/analysis.py

# Step 3: Create visualizations
python scripts/visualization.py
```

### Step 4: View Results

- **Visualizations:** Check the `reports/` folder for charts
- **Business Report:** Open `reports/BUSINESS_INSIGHTS_REPORT.md`
- **SQL Queries:** Review `sql/queries.sql`

---

## 📁 Project Structure

```
data analysis project/
├── data/
│   ├── raw/                      # Put your CSV file here
│   │   └── online_shopping_data.csv
│   └── processed/                # Cleaned data output
│       └── cleaned_data.csv
├── notebooks/
│   └── 01_complete_analysis.ipynb    # Main analysis notebook
├── scripts/
│   ├── data_preprocessing.py         # Data cleaning
│   ├── analysis.py                   # Analysis functions
│   ├── visualization.py              # Charts & graphs
│   └── generate_sample_data.py       # Sample data generator
├── sql/
│   └── queries.sql                   # SQL queries
├── reports/
│   ├── BUSINESS_INSIGHTS_REPORT.md   # Business insights
│   └── *.png                         # Generated charts
├── requirements.txt                  # Python dependencies
└── README.md                         # Full documentation
```

---

## 📊 Expected Data Format

Your CSV file should have these columns:

| Column | Example | Required |
|--------|---------|----------|
| Customer ID | CUST00001 | Yes |
| Order ID | ORD000001 | Yes |
| Order Date | 2024-03-15 | Yes |
| Product Category | Electronics | Yes |
| Product Name | Smartphone | Yes |
| Quantity | 2 | Yes |
| Price | 599.99 | Yes |
| Total Amount | 1199.98 | Yes |
| Payment Method | Credit Card | No |
| City | New York | No |

---

## 🎯 What You'll Get

### Analysis Outputs

1. **Data Cleaning Report**
   - Missing values handled
   - Date formats standardized
   - New features created

2. **Purchase Behavior Insights**
   - Purchase frequency distribution
   - Category performance
   - Payment method analysis

3. **Seasonal Trends**
   - Monthly sales patterns
   - Seasonal demand analysis
   - Day of week insights

4. **Customer Segmentation**
   - RFM scores for each customer
   - 10 customer segments identified
   - High-value customer list

5. **Business Recommendations**
   - 7 marketing strategies
   - Revenue impact projections
   - Implementation roadmap

### Visualizations

- Missing values analysis
- Purchase frequency distribution
- Category performance charts
- Monthly trend analysis
- Seasonal analysis heatmaps
- Day of week patterns
- RFM segmentation dashboard

---

## 🔧 Customization

### Change Sample Data Parameters

```python
# In scripts/generate_sample_data.py
df = generate_sample_data(
    n_orders=10000,  # Change number of orders
    seed=42          # Change for different random data
)
```

### Adjust RFM Segments

```python
# In scripts/analysis.py or notebook
# Modify the segment_customer function to customize segments
```

### Add More Visualizations

```python
# In scripts/visualization.py
# Add new plotting methods following existing patterns
```

---

## 📈 Key Metrics Explained

### Customer Lifetime Value (CLV)
```
CLV = Average Order Value × Purchase Frequency × Customer Lifespan
```

### RFM Scores
- **Recency (R):** Days since last purchase (lower is better)
- **Frequency (F):** Number of orders (higher is better)
- **Monetary (M):** Total spend (higher is better)

### Customer Segments
- **Champions:** Best customers (high R, F, M)
- **Loyal Customers:** Frequent buyers
- **At Risk:** Previously valuable, now inactive
- **New Customers:** Recent first-time buyers

---

## 🐛 Troubleshooting

### Error: "File not found"
**Solution:** Make sure your CSV is in `data/raw/online_shopping_data.csv`

### Error: "Module not found"
**Solution:** Run `pip install -r requirements.txt`

### Error: "Date parsing failed"
**Solution:** Ensure dates are in YYYY-MM-DD format or adjust the format in code

### Notebook won't display charts
**Solution:** Add `%matplotlib inline` at the top of the notebook

---

## 📚 Next Steps

1. **Review the Business Report**
   - Read `reports/BUSINESS_INSIGHTS_REPORT.md`

2. **Explore SQL Queries**
   - Open `sql/queries.sql` for database analysis

3. **Customize for Your Data**
   - Adapt code to your specific business context

4. **Build a Dashboard**
   - Use the cleaned data in Tableau, Power BI, or Excel

5. **Implement Strategies**
   - Start with quick-win marketing campaigns

---

## 💡 Tips for Best Results

1. **Use at least 6 months of data** for meaningful seasonal analysis
2. **Ensure data quality** - clean data = accurate insights
3. **Update analysis regularly** - monthly or quarterly
4. **A/B test recommendations** before full rollout
5. **Track KPIs** to measure strategy effectiveness

---

## 📞 Need Help?

- Check `README.md` for detailed documentation
- Review individual script docstrings
- Examine notebook comments for explanations

---

**Happy Analyzing! 📊**
