"""
Analysis Module
===============
Contains functions for purchase behavior analysis, seasonal analysis,
and customer segmentation (RFM analysis).
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')


class PurchaseAnalyzer:
    """Class for purchase behavior analysis."""
    
    def __init__(self, df):
        """
        Initialize the analyzer.
        
        Args:
            df: Cleaned DataFrame with shopping data
        """
        self.df = df
        self.results = {}
    
    def purchase_frequency_analysis(self):
        """
        Analyze purchase frequency distribution.
        
        Returns:
            Series: Purchase frequency per customer
        """
        print("\n" + "=" * 60)
        print("PURCHASE FREQUENCY ANALYSIS")
        print("=" * 60)
        
        purchase_freq = self.df.groupby('Customer ID')['Order ID'].count()
        
        self.results['purchase_frequency'] = purchase_freq
        
        print(f"\nPurchase Frequency Statistics:")
        print(f"  - Mean: {purchase_freq.mean():.2f} orders")
        print(f"  - Median: {purchase_freq.median():.2f} orders")
        print(f"  - Max: {purchase_freq.max()} orders")
        print(f"  - Min: {purchase_freq.min()} orders")
        print(f"  - Std Dev: {purchase_freq.std():.2f}")
        
        return purchase_freq
    
    def category_analysis(self):
        """
        Analyze product category performance.
        
        Returns:
            DataFrame: Category-wise metrics
        """
        print("\n" + "=" * 60)
        print("CATEGORY ANALYSIS")
        print("=" * 60)
        
        category_metrics = self.df.groupby('Product Category').agg({
            'Order ID': 'count',
            'Total Amount': ['sum', 'mean'],
            'Quantity': 'sum',
            'Customer ID': 'nunique'
        }).reset_index()
        
        category_metrics.columns = [
            'Product Category', 'Order Count', 'Total Revenue',
            'Avg Order Value', 'Total Quantity', 'Unique Customers'
        ]
        
        category_metrics = category_metrics.sort_values('Total Revenue', ascending=False)
        
        self.results['category_metrics'] = category_metrics
        
        print("\nTop 5 Categories by Revenue:")
        print(category_metrics.head(5).to_string(index=False))
        
        return category_metrics
    
    def average_order_value_analysis(self):
        """
        Analyze average order value (AOV).
        
        Returns:
            dict: AOV metrics
        """
        print("\n" + "=" * 60)
        print("AVERAGE ORDER VALUE (AOV) ANALYSIS")
        print("=" * 60)
        
        overall_aov = self.df['Total Amount'].mean()
        median_order = self.df['Total Amount'].median()
        
        aov_by_category = self.df.groupby('Product Category')['Total Amount'].mean().sort_values(ascending=False)
        aov_by_payment = self.df.groupby('Payment Method')['Total Amount'].mean().sort_values(ascending=False)
        aov_by_city = self.df.groupby('City')['Total Amount'].mean().sort_values(ascending=False).head(10)
        
        aov_metrics = {
            'overall_aov': overall_aov,
            'median_order': median_order,
            'aov_by_category': aov_by_category,
            'aov_by_payment': aov_by_payment,
            'aov_by_city': aov_by_city
        }
        
        self.results['aov_metrics'] = aov_metrics
        
        print(f"\nOverall AOV: ${overall_aov:.2f}")
        print(f"Median Order Value: ${median_order:.2f}")
        print(f"\nAOV by Category (Top 5):")
        print(aov_by_category.head(5))
        print(f"\nAOV by Payment Method:")
        print(aov_by_payment)
        
        return aov_metrics
    
    def payment_method_analysis(self):
        """
        Analyze payment method distribution.
        
        Returns:
            DataFrame: Payment method metrics
        """
        print("\n" + "=" * 60)
        print("PAYMENT METHOD ANALYSIS")
        print("=" * 60)
        
        payment_metrics = self.df.groupby('Payment Method').agg({
            'Order ID': 'count',
            'Total Amount': 'sum',
            'Customer ID': 'nunique'
        }).reset_index()
        
        payment_metrics.columns = ['Payment Method', 'Transaction Count', 'Total Revenue', 'Unique Customers']
        payment_metrics['Percentage'] = (
            payment_metrics['Transaction Count'] / payment_metrics['Transaction Count'].sum() * 100
        ).round(2)
        payment_metrics = payment_metrics.sort_values('Transaction Count', ascending=False)
        
        self.results['payment_metrics'] = payment_metrics
        
        print("\nPayment Method Distribution:")
        print(payment_metrics.to_string(index=False))
        
        return payment_metrics
    
    def geographic_analysis(self, top_n=10):
        """
        Analyze geographic distribution of customers and orders.
        
        Args:
            top_n: Number of top cities to show
            
        Returns:
            DataFrame: City-wise metrics
        """
        print("\n" + "=" * 60)
        print("GEOGRAPHIC ANALYSIS")
        print("=" * 60)
        
        city_metrics = self.df.groupby('City').agg({
            'Customer ID': 'nunique',
            'Order ID': 'count',
            'Total Amount': 'sum'
        }).reset_index()
        
        city_metrics.columns = ['City', 'Total Customers', 'Total Orders', 'Total Revenue']
        city_metrics['Avg Order Value'] = (city_metrics['Total Revenue'] / city_metrics['Total Orders']).round(2)
        city_metrics = city_metrics.sort_values('Total Revenue', ascending=False).head(top_n)
        
        self.results['city_metrics'] = city_metrics
        
        print(f"\nTop {top_n} Cities by Revenue:")
        print(city_metrics.to_string(index=False))
        
        return city_metrics
    
    def top_products_analysis(self, top_n=10):
        """
        Analyze top-selling products.
        
        Args:
            top_n: Number of top products to show
            
        Returns:
            DataFrame: Top products metrics
        """
        print("\n" + "=" * 60)
        print("TOP PRODUCTS ANALYSIS")
        print("=" * 60)
        
        product_metrics = self.df.groupby(['Product Name', 'Product Category']).agg({
            'Quantity': 'sum',
            'Total Amount': 'sum',
            'Customer ID': 'nunique',
            'Order ID': 'count'
        }).reset_index()
        
        product_metrics.columns = ['Product Name', 'Product Category', 'Total Quantity', 
                                   'Total Revenue', 'Unique Customers', 'Order Count']
        product_metrics = product_metrics.sort_values('Total Quantity', ascending=False).head(top_n)
        
        self.results['top_products'] = product_metrics
        
        print(f"\nTop {top_n} Products by Quantity Sold:")
        print(product_metrics.to_string(index=False))
        
        return product_metrics
    
    def summary_statistics(self):
        """
        Generate summary statistics.
        
        Returns:
            dict: Summary statistics
        """
        summary = {
            'total_orders': self.df['Order ID'].nunique(),
            'total_customers': self.df['Customer ID'].nunique(),
            'total_revenue': self.df['Total Amount'].sum(),
            'total_products_sold': self.df['Quantity'].sum(),
            'avg_order_value': self.df['Total Amount'].mean(),
            'median_order_value': self.df['Total Amount'].median(),
            'date_range_start': self.df['Order Date'].min(),
            'date_range_end': self.df['Order Date'].max()
        }
        
        self.results['summary'] = summary
        
        print("\n" + "=" * 60)
        print("SUMMARY STATISTICS")
        print("=" * 60)
        print(f"\nTotal Orders: {summary['total_orders']:,}")
        print(f"Total Customers: {summary['total_customers']:,}")
        print(f"Total Revenue: ${summary['total_revenue']:,.2f}")
        print(f"Total Products Sold: {summary['total_products_sold']:,}")
        print(f"Average Order Value: ${summary['avg_order_value']:.2f}")
        print(f"Median Order Value: ${summary['median_order_value']:.2f}")
        print(f"Date Range: {summary['date_range_start']} to {summary['date_range_end']}")
        
        return summary


class SeasonalAnalyzer:
    """Class for seasonal and trend analysis."""
    
    def __init__(self, df):
        """
        Initialize the analyzer.
        
        Args:
            df: DataFrame with time features
        """
        self.df = df
        self.results = {}
    
    def monthly_trend_analysis(self):
        """
        Analyze monthly sales trends.
        
        Returns:
            DataFrame: Monthly sales metrics
        """
        print("\n" + "=" * 60)
        print("MONTHLY TREND ANALYSIS")
        print("=" * 60)
        
        monthly_sales = self.df.groupby(['Year', 'Month']).agg({
            'Total Amount': 'sum',
            'Order ID': 'count',
            'Customer ID': 'nunique'
        }).reset_index()
        
        monthly_sales.columns = ['Year', 'Month', 'Revenue', 'Orders', 'Customers']
        
        # Calculate month-over-month growth
        monthly_sales['Revenue_Growth'] = monthly_sales.groupby('Year')['Revenue'].pct_change() * 100
        
        self.results['monthly_sales'] = monthly_sales
        
        print("\nMonthly Sales Summary:")
        print(monthly_sales.to_string(index=False))
        
        return monthly_sales
    
    def seasonal_analysis(self):
        """
        Analyze seasonal patterns.
        
        Returns:
            dict: Seasonal metrics
        """
        print("\n" + "=" * 60)
        print("SEASONAL ANALYSIS")
        print("=" * 60)
        
        season_order = ['Winter', 'Spring', 'Summer', 'Fall']
        
        # Revenue by season
        seasonal_revenue = self.df.groupby('Season')['Total Amount'].sum().reindex(season_order)
        
        # Orders by season
        seasonal_orders = self.df.groupby('Season')['Order ID'].count().reindex(season_order)
        
        # AOV by season
        seasonal_aov = self.df.groupby('Season')['Total Amount'].mean().reindex(season_order)
        
        # Category-wise seasonal demand
        seasonal_category = self.df.pivot_table(
            values='Total Amount',
            index='Season',
            columns='Product Category',
            aggfunc='sum'
        ).reindex(season_order)
        
        seasonal_metrics = {
            'seasonal_revenue': seasonal_revenue,
            'seasonal_orders': seasonal_orders,
            'seasonal_aov': seasonal_aov,
            'seasonal_category': seasonal_category
        }
        
        self.results['seasonal_metrics'] = seasonal_metrics
        
        print("\nRevenue by Season:")
        print(seasonal_revenue)
        print(f"\nBest Season: {seasonal_revenue.idxmax()} (${seasonal_revenue.max():,.2f})")
        
        return seasonal_metrics
    
    def day_of_week_analysis(self):
        """
        Analyze day of week patterns.
        
        Returns:
            DataFrame: Day of week metrics
        """
        print("\n" + "=" * 60)
        print("DAY OF WEEK ANALYSIS")
        print("=" * 60)
        
        day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        
        dow_metrics = self.df.groupby('Day of Week').agg({
            'Total Amount': 'sum',
            'Order ID': 'count',
            'Customer ID': 'nunique'
        }).reset_index()
        
        dow_metrics.columns = ['Day of Week', 'Revenue', 'Orders', 'Customers']
        dow_metrics['Day of Week'] = pd.Categorical(dow_metrics['Day of Week'], categories=day_order, ordered=True)
        dow_metrics = dow_metrics.sort_values('Day of Week')
        
        self.results['dow_metrics'] = dow_metrics
        
        print("\nDay of Week Performance:")
        print(dow_metrics.to_string(index=False))
        print(f"\nBest Day by Revenue: {dow_metrics.loc[dow_metrics['Revenue'].idxmax(), 'Day of Week']}")
        print(f"Best Day by Orders: {dow_metrics.loc[dow_metrics['Orders'].idxmax(), 'Day of Week']}")
        
        return dow_metrics
    
    def quarterly_analysis(self):
        """
        Analyze quarterly performance.
        
        Returns:
            DataFrame: Quarterly metrics
        """
        print("\n" + "=" * 60)
        print("QUARTERLY ANALYSIS")
        print("=" * 60)
        
        quarterly = self.df.groupby(['Year', 'Quarter']).agg({
            'Total Amount': 'sum',
            'Order ID': 'count',
            'Customer ID': 'nunique'
        }).reset_index()
        
        quarterly.columns = ['Year', 'Quarter', 'Revenue', 'Orders', 'Customers']
        
        self.results['quarterly'] = quarterly
        
        print("\nQuarterly Performance:")
        print(quarterly.to_string(index=False))
        
        return quarterly


class RFMAnalyzer:
    """Class for RFM (Recency, Frequency, Monetary) customer segmentation."""
    
    def __init__(self, df, reference_date=None):
        """
        Initialize RFM analyzer.
        
        Args:
            df: DataFrame with customer order data
            reference_date: Date for recency calculation (default: max date + 1 day)
        """
        self.df = df
        self.reference_date = reference_date
        self.rfm = None
        self.results = {}
    
    def calculate_rfm_metrics(self):
        """
        Calculate RFM metrics for each customer.
        
        Returns:
            DataFrame: RFM metrics per customer
        """
        print("\n" + "=" * 60)
        print("CALCULATING RFM METRICS")
        print("=" * 60)
        
        # Set reference date if not provided
        if self.reference_date is None:
            self.reference_date = self.df['Order Date'].max() + timedelta(days=1)
        
        print(f"Reference Date: {self.reference_date}")
        
        # Calculate RFM
        self.rfm = self.df.groupby('Customer ID').agg({
            'Order Date': lambda x: (self.reference_date - x.max()).days,
            'Order ID': 'count',
            'Total Amount': 'sum'
        }).reset_index()
        
        self.rfm.columns = ['Customer ID', 'Recency', 'Frequency', 'Monetary']
        
        print(f"\nRFM Metrics Summary:")
        print(self.rfm.describe())
        
        return self.rfm
    
    def assign_rfm_scores(self):
        """
        Assign RFM scores (1-5) using quintiles.
        
        Returns:
            DataFrame: RFM with scores
        """
        print("\n" + "=" * 60)
        print("ASSIGNING RFM SCORES")
        print("=" * 60)
        
        if self.rfm is None:
            self.calculate_rfm_metrics()
        
        # R Score: Lower recency is better (5 = most recent)
        self.rfm['R_Score'] = pd.qcut(self.rfm['Recency'], 5, labels=[5, 4, 3, 2, 1]).astype(int)
        
        # F Score: Higher frequency is better
        self.rfm['F_Score'] = pd.qcut(self.rfm['Frequency'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5]).astype(int)
        
        # M Score: Higher monetary value is better
        self.rfm['M_Score'] = pd.qcut(self.rfm['Monetary'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5]).astype(int)
        
        # Combined RFM score
        self.rfm['RFM_Score'] = (
            self.rfm['R_Score'].astype(str) +
            self.rfm['F_Score'].astype(str) +
            self.rfm['M_Score'].astype(str)
        )
        
        self.rfm['RFM_Total'] = self.rfm['R_Score'] + self.rfm['F_Score'] + self.rfm['M_Score']
        
        print("\nRFM Score Distribution:")
        print(self.rfm['RFM_Total'].value_counts().sort_index())
        
        return self.rfm
    
    def segment_customers(self):
        """
        Segment customers based on RFM scores.
        
        Returns:
            DataFrame: RFM with segments
        """
        print("\n" + "=" * 60)
        print("SEGMENTING CUSTOMERS")
        print("=" * 60)
        
        if 'R_Score' not in self.rfm.columns:
            self.assign_rfm_scores()
        
        def segment_customer(row):
            score = row['RFM_Score']
            
            if score in ['555', '554', '545', '544', '553', '543']:
                return 'Champions'
            elif score in ['535', '534', '533', '525', '524', '435', '434', '425', '424']:
                return 'Loyal Customers'
            elif score in ['515', '514', '513', '415', '414', '413']:
                return 'Potential Loyalists'
            elif score in ['511', '512', '411', '412']:
                return 'New Customers'
            elif score in ['521', '522', '421', '422', '311', '312']:
                return 'Promising'
            elif score in ['335', '334', '333', '325', '324', '331', '332', '321', '322']:
                return 'Need Attention'
            elif score in ['235', '234', '233', '225', '224', '231', '232', '221', '222']:
                return 'About to Sleep'
            elif score in ['155', '154', '153', '145', '144', '152', '142', '151', '141']:
                return 'At Risk'
            elif score in ['135', '134', '133', '125', '124', '132', '123']:
                return "Can't Lose Them"
            elif score in ['121', '122', '111', '112', '113', '114', '115']:
                return 'Hibernating'
            else:
                return 'Lost'
        
        self.rfm['Segment'] = self.rfm.apply(segment_customer, axis=1)
        
        # Segment summary
        segment_summary = self.rfm.groupby('Segment').agg({
            'Customer ID': 'count',
            'Recency': 'mean',
            'Frequency': 'mean',
            'Monetary': 'mean'
        }).round(2)
        
        segment_summary.columns = ['Customer Count', 'Avg Recency', 'Avg Frequency', 'Avg Monetary']
        segment_summary['Percentage'] = (
            segment_summary['Customer Count'] / segment_summary['Customer Count'].sum() * 100
        ).round(2)
        segment_summary = segment_summary.sort_values('Customer Count', ascending=False)
        
        self.results['segment_summary'] = segment_summary
        
        print("\nCustomer Segment Summary:")
        print(segment_summary.to_string())
        
        return self.rfm, segment_summary
    
    def identify_high_value_customers(self):
        """
        Identify high-value customer segments.
        
        Returns:
            DataFrame: High-value customers
        """
        print("\n" + "=" * 60)
        print("HIGH-VALUE CUSTOMER IDENTIFICATION")
        print("=" * 60)
        
        high_value_segments = ['Champions', 'Loyal Customers', 'Potential Loyalists']
        high_value = self.rfm[self.rfm['Segment'].isin(high_value_segments)]
        
        total_customers = len(self.rfm)
        high_value_count = len(high_value)
        high_value_revenue = high_value['Monetary'].sum()
        total_revenue = self.rfm['Monetary'].sum()
        
        print(f"\nHigh-Value Customer Statistics:")
        print(f"  - Count: {high_value_count:,} ({high_value_count/total_customers*100:.2f}%)")
        print(f"  - Revenue: ${high_value_revenue:,.2f} ({high_value_revenue/total_revenue*100:.2f}%)")
        
        self.results['high_value_customers'] = high_value
        
        return high_value
    
    def get_rfm_results(self):
        """
        Get complete RFM analysis results.
        
        Returns:
            dict: All RFM results
        """
        self.results['rfm_data'] = self.rfm
        return self.results
