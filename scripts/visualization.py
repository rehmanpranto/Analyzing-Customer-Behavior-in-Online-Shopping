"""
Visualization Module
====================
Contains functions for creating visualizations using Matplotlib and Seaborn.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10


class VisualizationManager:
    """Class to manage all visualizations."""
    
    def __init__(self, df, save_dir='reports/'):
        """
        Initialize visualization manager.
        
        Args:
            df: DataFrame with shopping data
            save_dir: Directory to save visualizations
        """
        self.df = df
        self.save_dir = save_dir
        
    def save_plot(self, fig, filename):
        """
        Save a matplotlib figure.
        
        Args:
            fig: Matplotlib figure
            filename: Filename to save as
        """
        filepath = f"{self.save_dir}{filename}"
        fig.savefig(filepath, dpi=150, bbox_inches='tight')
        print(f"  ✓ Saved: {filepath}")
        plt.close(fig)
    
    def plot_missing_values(self, save=True):
        """
        Plot missing values analysis.
        
        Args:
            save: Whether to save the plot
        """
        print("\nCreating Missing Values Visualization...")
        
        missing_percent = (self.df.isnull().sum() / len(self.df) * 100).sort_values(ascending=False)
        missing_df = pd.DataFrame({'Column': missing_percent.index, 'Missing %': missing_percent.values})
        missing_df = missing_df[missing_df['Missing %'] > 0]
        
        if len(missing_df) == 0:
            print("  No missing values to visualize")
            return
        
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.barplot(data=missing_df, x='Missing %', y='Column', ax=ax, palette='viridis')
        ax.set_title('Missing Values Percentage by Column', fontsize=14, fontweight='bold')
        ax.set_xlabel('Percentage (%)')
        ax.set_ylabel('Columns')
        
        for i, v in enumerate(missing_df['Missing %'].values):
            ax.text(v + 0.5, i, f'{v:.2f}%', va='center')
        
        plt.tight_layout()
        
        if save:
            self.save_plot(fig, 'missing_values_analysis.png')
        else:
            plt.show()
    
    def plot_purchase_frequency(self, save=True):
        """
        Plot purchase frequency distribution.
        
        Args:
            save: Whether to save the plot
        """
        print("\nCreating Purchase Frequency Visualization...")
        
        purchase_freq = self.df.groupby('Customer ID')['Order ID'].count()
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 6))
        
        # Histogram
        sns.histplot(purchase_freq, bins=30, kde=True, ax=axes[0], color='steelblue')
        axes[0].axvline(purchase_freq.mean(), color='red', linestyle='--', 
                       label=f'Mean: {purchase_freq.mean():.2f}')
        axes[0].set_title('Customer Purchase Frequency Distribution', fontsize=12, fontweight='bold')
        axes[0].set_xlabel('Number of Orders')
        axes[0].set_ylabel('Number of Customers')
        axes[0].legend()
        
        # Box plot
        sns.boxplot(y=purchase_freq, ax=axes[1], color='skyblue')
        axes[1].set_title('Purchase Frequency Box Plot', fontsize=12, fontweight='bold')
        axes[1].set_ylabel('Number of Orders')
        
        plt.suptitle('Purchase Frequency Analysis', fontsize=14, fontweight='bold', y=1.02)
        plt.tight_layout()
        
        if save:
            self.save_plot(fig, 'purchase_frequency_analysis.png')
        else:
            plt.show()
    
    def plot_category_analysis(self, save=True):
        """
        Plot product category analysis.
        
        Args:
            save: Whether to save the plot
        """
        print("\nCreating Category Analysis Visualization...")
        
        category_metrics = self.df.groupby('Product Category').agg({
            'Order ID': 'count',
            'Total Amount': 'sum',
            'Quantity': 'sum'
        }).reset_index()
        category_metrics.columns = ['Product Category', 'Order Count', 'Total Revenue', 'Total Quantity']
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        
        # Order Count
        sns.barplot(
            data=category_metrics.sort_values('Order Count', ascending=False),
            x='Order Count', y='Product Category', ax=axes[0, 0], palette='Blues_d'
        )
        axes[0, 0].set_title('Orders by Product Category', fontsize=12, fontweight='bold')
        
        # Revenue
        sns.barplot(
            data=category_metrics.sort_values('Total Revenue', ascending=False),
            x='Total Revenue', y='Product Category', ax=axes[0, 1], palette='Greens_d'
        )
        axes[0, 1].set_title('Revenue by Product Category', fontsize=12, fontweight='bold')
        
        # Quantity
        sns.barplot(
            data=category_metrics.sort_values('Total Quantity', ascending=False),
            x='Total Quantity', y='Product Category', ax=axes[1, 0], palette='Oranges_d'
        )
        axes[1, 0].set_title('Quantity Sold by Product Category', fontsize=12, fontweight='bold')
        
        # AOV
        category_aov = self.df.groupby('Product Category')['Total Amount'].mean().reset_index()
        category_aov.columns = ['Product Category', 'Avg Order Value']
        sns.barplot(
            data=category_aov.sort_values('Avg Order Value', ascending=False),
            x='Avg Order Value', y='Product Category', ax=axes[1, 1], palette='Purples_d'
        )
        axes[1, 1].set_title('Average Order Value by Category', fontsize=12, fontweight='bold')
        
        plt.suptitle('Product Category Analysis', fontsize=16, fontweight='bold', y=1.02)
        plt.tight_layout()
        
        if save:
            self.save_plot(fig, 'category_analysis.png')
        else:
            plt.show()
    
    def plot_monthly_trends(self, save=True):
        """
        Plot monthly sales trends.
        
        Args:
            save: Whether to save the plot
        """
        print("\nCreating Monthly Trends Visualization...")
        
        monthly_sales = self.df.groupby(['Year', 'Month']).agg({
            'Total Amount': 'sum',
            'Order ID': 'count'
        }).reset_index()
        monthly_sales.columns = ['Year', 'Month', 'Revenue', 'Orders']
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        
        # Revenue trend by year
        for year in monthly_sales['Year'].unique():
            year_data = monthly_sales[monthly_sales['Year'] == year]
            axes[0, 0].plot(year_data['Month'], year_data['Revenue'], marker='o', 
                           linewidth=2, markersize=8, label=str(year))
        axes[0, 0].set_title('Monthly Revenue Trend by Year', fontsize=14, fontweight='bold')
        axes[0, 0].set_xlabel('Month')
        axes[0, 0].set_ylabel('Revenue ($)')
        axes[0, 0].legend(title='Year')
        axes[0, 0].grid(True, alpha=0.3)
        
        # Orders trend by year
        for year in monthly_sales['Year'].unique():
            year_data = monthly_sales[monthly_sales['Year'] == year]
            axes[0, 1].plot(year_data['Month'], year_data['Orders'], marker='s', 
                           linewidth=2, markersize=8, label=str(year))
        axes[0, 1].set_title('Monthly Order Count Trend by Year', fontsize=14, fontweight='bold')
        axes[0, 1].set_xlabel('Month')
        axes[0, 1].set_ylabel('Number of Orders')
        axes[0, 1].legend(title='Year')
        axes[0, 1].grid(True, alpha=0.3)
        
        # Combined view (latest year)
        latest_year = monthly_sales['Year'].max()
        latest_data = monthly_sales[monthly_sales['Year'] == latest_year]
        
        ax1 = axes[1, 0]
        ax2 = ax1.twinx()
        
        sns.barplot(data=latest_data, x='Month', y='Revenue', ax=ax1, alpha=0.7, color='steelblue')
        sns.lineplot(data=latest_data, x='Month', y='Orders', ax=ax2, color='darkred', 
                    linewidth=2, marker='o', markersize=8)
        
        ax1.set_title(f'Monthly Revenue & Orders ({latest_year})', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Month')
        ax1.set_ylabel('Revenue ($)', color='steelblue')
        ax2.set_ylabel('Number of Orders', color='darkred')
        
        # Growth rate
        monthly_sales['Revenue_Growth'] = monthly_sales.groupby('Year')['Revenue'].pct_change() * 100
        growth_data = monthly_sales.dropna(subset=['Revenue_Growth'])
        
        sns.barplot(data=growth_data, x='Month', y='Revenue_Growth', hue='Year', 
                   ax=axes[1, 1], palette='RdYlGn')
        axes[1, 1].axhline(0, color='black', linestyle='-', linewidth=0.8)
        axes[1, 1].set_title('Month-over-Month Revenue Growth (%)', fontsize=14, fontweight='bold')
        axes[1, 1].set_xlabel('Month')
        axes[1, 1].set_ylabel('Growth Rate (%)')
        axes[1, 1].legend(title='Year')
        
        plt.suptitle('Monthly Sales Trend Analysis', fontsize=16, fontweight='bold', y=1.02)
        plt.tight_layout()
        
        if save:
            self.save_plot(fig, 'monthly_trends_analysis.png')
        else:
            plt.show()
    
    def plot_seasonal_analysis(self, save=True):
        """
        Plot seasonal analysis.
        
        Args:
            save: Whether to save the plot
        """
        print("\nCreating Seasonal Analysis Visualization...")
        
        season_order = ['Winter', 'Spring', 'Summer', 'Fall']
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        
        # Revenue by season
        seasonal_revenue = self.df.groupby('Season')['Total Amount'].sum().reindex(season_order)
        colors = plt.cm.Blues(np.linspace(0.4, 0.9, len(season_order)))
        axes[0, 0].bar(seasonal_revenue.index, seasonal_revenue.values, color=colors)
        axes[0, 0].set_title('Total Revenue by Season', fontsize=14, fontweight='bold')
        axes[0, 0].set_xlabel('Season')
        axes[0, 0].set_ylabel('Revenue ($)')
        for i, v in enumerate(seasonal_revenue.values):
            axes[0, 0].text(i, v + 500, f'${v:,.0f}', ha='center', fontweight='bold')
        
        # Orders by season
        seasonal_orders = self.df.groupby('Season')['Order ID'].count().reindex(season_order)
        colors = plt.cm.Greens(np.linspace(0.4, 0.9, len(season_order)))
        axes[0, 1].bar(seasonal_orders.index, seasonal_orders.values, color=colors)
        axes[0, 1].set_title('Total Orders by Season', fontsize=14, fontweight='bold')
        axes[0, 1].set_xlabel('Season')
        axes[0, 1].set_ylabel('Number of Orders')
        for i, v in enumerate(seasonal_orders.values):
            axes[0, 1].text(i, v + 10, f'{v:,}', ha='center', fontweight='bold')
        
        # Category-wise seasonal heatmap
        seasonal_category = self.df.pivot_table(
            values='Total Amount', index='Season', columns='Product Category', aggfunc='sum'
        ).reindex(season_order)
        
        sns.heatmap(seasonal_category, annot=True, fmt='.0f', cmap='YlOrRd', ax=axes[1, 0],
                   cbar_kws={'label': 'Revenue ($)'})
        axes[1, 0].set_title('Seasonal Revenue by Product Category', fontsize=14, fontweight='bold')
        axes[1, 0].set_xlabel('Product Category')
        axes[1, 0].set_ylabel('Season')
        
        # AOV by season
        seasonal_aov = self.df.groupby('Season')['Total Amount'].mean().reindex(season_order)
        colors = plt.cm.Purples(np.linspace(0.4, 0.9, len(season_order)))
        axes[1, 1].bar(seasonal_aov.index, seasonal_aov.values, color=colors)
        axes[1, 1].set_title('Average Order Value by Season', fontsize=14, fontweight='bold')
        axes[1, 1].set_xlabel('Season')
        axes[1, 1].set_ylabel('AOV ($)')
        for i, v in enumerate(seasonal_aov.values):
            axes[1, 1].text(i, v + 2, f'${v:.2f}', ha='center', fontweight='bold')
        
        plt.suptitle('Seasonal Analysis', fontsize=16, fontweight='bold', y=1.02)
        plt.tight_layout()
        
        if save:
            self.save_plot(fig, 'seasonal_analysis.png')
        else:
            plt.show()
    
    def plot_day_of_week(self, save=True):
        """
        Plot day of week analysis.
        
        Args:
            save: Whether to save the plot
        """
        print("\nCreating Day of Week Visualization...")
        
        day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        
        dow_revenue = self.df.groupby('Day of Week')['Total Amount'].sum().reindex(day_order)
        dow_orders = self.df.groupby('Day of Week')['Order ID'].count().reindex(day_order)
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 6))
        
        sns.barplot(x=dow_revenue.index, y=dow_revenue.values, ax=axes[0], palette='Blues_d')
        axes[0].set_title('Revenue by Day of Week', fontsize=14, fontweight='bold')
        axes[0].set_xlabel('Day of Week')
        axes[0].set_ylabel('Revenue ($)')
        plt.setp(axes[0].xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        sns.barplot(x=dow_orders.index, y=dow_orders.values, ax=axes[1], palette='Greens_d')
        axes[1].set_title('Orders by Day of Week', fontsize=14, fontweight='bold')
        axes[1].set_xlabel('Day of Week')
        axes[1].set_ylabel('Number of Orders')
        plt.setp(axes[1].xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        plt.suptitle('Day of Week Analysis', fontsize=16, fontweight='bold', y=1.05)
        plt.tight_layout()
        
        if save:
            self.save_plot(fig, 'day_of_week_analysis.png')
        else:
            plt.show()
    
    def plot_rfm_analysis(self, rfm_df, save=True):
        """
        Plot RFM analysis visualizations.
        
        Args:
            rfm_df: DataFrame with RFM segments
            save: Whether to save the plot
        """
        print("\nCreating RFM Analysis Visualization...")
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        
        # Segment distribution (pie chart)
        segment_counts = rfm_df['Segment'].value_counts()
        colors = plt.cm.Set3(np.linspace(0, 1, len(segment_counts)))
        wedges, texts, autotexts = axes[0, 0].pie(
            segment_counts.values, labels=segment_counts.index,
            autopct='%1.1f%%', colors=colors, startangle=90
        )
        axes[0, 0].set_title('Customer Segment Distribution', fontsize=14, fontweight='bold')
        
        # Segment revenue
        segment_revenue = rfm_df.groupby('Segment')['Monetary'].sum().sort_values(ascending=False)
        colors = plt.cm.RdYlGn(np.linspace(0.2, 0.9, len(segment_revenue)))
        sns.barplot(x=segment_revenue.values, y=segment_revenue.index, ax=axes[0, 1], palette=colors)
        axes[0, 1].set_title('Total Revenue by Customer Segment', fontsize=14, fontweight='bold')
        axes[0, 1].set_xlabel('Revenue ($)')
        axes[0, 1].set_ylabel('')
        
        # RFM Scatter
        scatter = axes[1, 0].scatter(
            rfm_df['Recency'], rfm_df['Frequency'],
            c=rfm_df['Monetary'], cmap='YlOrRd', alpha=0.6, s=50
        )
        axes[1, 0].set_xlabel('Recency (Days since last purchase)')
        axes[1, 0].set_ylabel('Frequency (Number of orders)')
        axes[1, 0].set_title('Customer RFM Scatter Plot\n(Color = Monetary Value)', 
                            fontsize=14, fontweight='bold')
        axes[1, 0].invert_xaxis()
        axes[1, 0].grid(True, alpha=0.3)
        
        cbar = plt.colorbar(scatter, ax=axes[1, 0])
        cbar.set_label('Monetary Value ($)', rotation=270, labelpad=20)
        
        # Segment characteristics
        top_segments = rfm_df['Segment'].value_counts().head(5).index
        rfm_normalized = rfm_df[rfm_df['Segment'].isin(top_segments)].groupby('Segment').agg({
            'Recency': 'mean',
            'Frequency': 'mean',
            'Monetary': 'mean'
        })
        
        # Normalize for comparison
        rfm_normalized['Recency_norm'] = 1 - (rfm_normalized['Recency'] / rfm_normalized['Recency'].max())
        rfm_normalized['Frequency_norm'] = rfm_normalized['Frequency'] / rfm_normalized['Frequency'].max()
        rfm_normalized['Monetary_norm'] = rfm_normalized['Monetary'] / rfm_normalized['Monetary'].max()
        
        from math import pi
        categories = ['Recency', 'Frequency', 'Monetary']
        angles = [n / float(len(categories)) * 2 * pi for n in range(len(categories))]
        angles += angles[:1]
        
        ax = plt.subplot(2, 2, 4, polar=True)
        ax.set_theta_offset(pi / 2)
        ax.set_theta_direction(-1)
        ax.set_thetagrids(np.degrees(angles[:-1]), categories)
        
        for segment, row in rfm_normalized.iterrows():
            values = [row['Recency_norm'], row['Frequency_norm'], row['Monetary_norm']]
            values += values[:1]
            ax.plot(angles, values, linewidth=2, label=segment)
            ax.fill(angles, values, alpha=0.1)
        
        ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1))
        ax.set_title('Top Segments Comparison\n(Normalized)', fontsize=14, fontweight='bold')
        
        plt.suptitle('RFM Analysis Dashboard', fontsize=16, fontweight='bold', y=1.02)
        plt.tight_layout()
        
        if save:
            self.save_plot(fig, 'rfm_analysis.png')
        else:
            plt.show()
    
    def create_all_visualizations(self, rfm_df=None):
        """
        Create all visualizations.
        
        Args:
            rfm_df: Optional DataFrame with RFM segments
        """
        print("\n" + "=" * 60)
        print("CREATING ALL VISUALIZATIONS")
        print("=" * 60)
        
        self.plot_missing_values()
        self.plot_purchase_frequency()
        self.plot_category_analysis()
        self.plot_monthly_trends()
        self.plot_seasonal_analysis()
        self.plot_day_of_week()
        
        if rfm_df is not None:
            self.plot_rfm_analysis(rfm_df)
        
        print("\n✓ All visualizations created successfully!")


def main():
    """Main function to demonstrate visualizations."""
    # Load sample data
    df = pd.read_csv('data/processed/cleaned_data.csv')
    
    # Initialize visualization manager
    viz = VisualizationManager(df, save_dir='reports/')
    
    # Create all visualizations
    viz.create_all_visualizations()


if __name__ == "__main__":
    main()
