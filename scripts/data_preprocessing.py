"""
Data Preprocessing Module
=========================
Handles data loading, cleaning, and feature engineering for the
online shopping customer behavior analysis project.
"""

import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')


class DataPreprocessor:
    """Class to handle all data preprocessing operations."""
    
    def __init__(self, filepath=None):
        """
        Initialize the preprocessor.
        
        Args:
            filepath: Path to the raw CSV file
        """
        self.filepath = filepath
        self.df = None
        self.missing_report = None
        
    def load_data(self, filepath=None):
        """
        Load data from CSV file.
        
        Args:
            filepath: Path to CSV file (uses self.filepath if None)
            
        Returns:
            DataFrame: Loaded dataframe
        """
        if filepath:
            self.filepath = filepath
            
        print("=" * 60)
        print("LOADING DATA")
        print("=" * 60)
        
        self.df = pd.read_csv(self.filepath)
        
        print(f"\n✓ Data loaded successfully!")
        print(f"  - Shape: {self.df.shape[0]} rows × {self.df.shape[1]} columns")
        print(f"  - Columns: {self.df.columns.tolist()}")
        
        return self.df
    
    def explore_data(self):
        """
        Perform initial data exploration.
        
        Returns:
            dict: Exploration results
        """
        print("\n" + "=" * 60)
        print("INITIAL DATA EXPLORATION")
        print("=" * 60)
        
        exploration = {
            'shape': self.df.shape,
            'columns': self.df.columns.tolist(),
            'dtypes': self.df.dtypes.to_dict(),
            'head': self.df.head(),
            'describe': self.df.describe(),
            'null_counts': self.df.isnull().sum().to_dict()
        }
        
        print(f"\nDataset Shape: {self.df.shape[0]} rows × {self.df.shape[1]} columns")
        print(f"\nColumn Names:\n{self.df.columns.tolist()}")
        print(f"\nData Types:\n{self.df.dtypes}")
        print(f"\nFirst 5 Rows:\n{self.df.head()}")
        print(f"\nBasic Statistics:\n{self.df.describe()}")
        
        return exploration
    
    def analyze_missing_values(self, verbose=True):
        """
        Analyze missing values in the dataset.
        
        Args:
            verbose: If True, print detailed report
            
        Returns:
            DataFrame: Missing values summary
        """
        print("\n" + "=" * 60)
        print("MISSING VALUES ANALYSIS")
        print("=" * 60)
        
        missing_count = self.df.isnull().sum()
        missing_percent = (missing_count / len(self.df) * 100).round(2)
        
        self.missing_report = pd.DataFrame({
            'Missing Count': missing_count,
            'Missing %': missing_percent
        })
        self.missing_report = self.missing_report[self.missing_report['Missing Count'] > 0]
        self.missing_report = self.missing_report.sort_values('Missing Count', ascending=False)
        
        if verbose:
            print(self.missing_report.to_string())
            
            # Visualize if matplotlib is available
            try:
                import matplotlib.pyplot as plt
                import seaborn as sns
                
                plt.figure(figsize=(10, 6))
                sns.barplot(
                    x=self.missing_report['Missing %'].values,
                    y=self.missing_report.index,
                    palette='viridis'
                )
                plt.title('Missing Values Percentage by Column', fontsize=14, fontweight='bold')
                plt.xlabel('Percentage (%)')
                plt.ylabel('Columns')
                plt.tight_layout()
                plt.savefig('missing_values_analysis.png', dpi=150)
                print("\n✓ Missing values visualization saved to 'missing_values_analysis.png'")
                plt.close()
            except ImportError:
                pass
        
        return self.missing_report
    
    def handle_missing_values(self, strategy='auto'):
        """
        Handle missing values based on specified strategy.
        
        Args:
            strategy: 'auto' for automatic handling, or custom dict
            
        Returns:
            DataFrame: Cleaned dataframe
        """
        print("\n" + "=" * 60)
        print("HANDLING MISSING VALUES")
        print("=" * 60)
        
        if strategy == 'auto':
            # Drop rows with missing critical fields
            critical_fields = ['Customer ID', 'Order ID']
            for field in critical_fields:
                if field in self.df.columns:
                    before = len(self.df)
                    self.df = self.df.dropna(subset=[field])
                    dropped = before - len(self.df)
                    if dropped > 0:
                        print(f"  • Dropped {dropped} rows with missing '{field}'")
            
            # Fill categorical columns with 'Unknown'
            categorical_cols = ['Payment Method', 'City', 'Product Category', 'Product Name']
            for col in categorical_cols:
                if col in self.df.columns:
                    missing_before = self.df[col].isnull().sum()
                    self.df[col] = self.df[col].fillna('Unknown')
                    if missing_before > 0:
                        print(f"  • Filled {missing_before} missing values in '{col}' with 'Unknown'")
            
            # Fill numerical columns with median
            numerical_cols = ['Quantity', 'Price', 'Total Amount']
            for col in numerical_cols:
                if col in self.df.columns:
                    missing_before = self.df[col].isnull().sum()
                    if missing_before > 0:
                        median_val = self.df[col].median()
                        self.df[col] = self.df[col].fillna(median_val)
                        print(f"  • Filled {missing_before} missing values in '{col}' with median ({median_val:.2f})")
        else:
            # Custom strategy handling
            for col, fill_value in strategy.items():
                if col in self.df.columns:
                    self.df[col] = self.df[col].fillna(fill_value)
                    print(f"  • Filled '{col}' with specified value: {fill_value}")
        
        remaining_missing = self.df.isnull().sum().sum()
        print(f"\n✓ Missing values after cleaning: {remaining_missing}")
        
        return self.df
    
    def convert_dates(self, date_column='Order Date', date_format=None):
        """
        Convert date columns to datetime format.
        
        Args:
            date_column: Name of the date column
            date_format: Expected date format (None for auto-detection)
            
        Returns:
            DataFrame: DataFrame with converted dates
        """
        print("\n" + "=" * 60)
        print("CONVERTING DATE FORMATS")
        print("=" * 60)
        
        if date_column not in self.df.columns:
            print(f"  ⚠ Column '{date_column}' not found. Available columns: {self.df.columns.tolist()}")
            return self.df
        
        print(f"  • Converting '{date_column}' to datetime...")
        
        if date_format:
            self.df[date_column] = pd.to_datetime(self.df[date_column], format=date_format, errors='coerce')
        else:
            self.df[date_column] = pd.to_datetime(self.df[date_column], errors='coerce')
        
        # Handle invalid dates
        invalid_dates = self.df[date_column].isnull().sum()
        if invalid_dates > 0:
            print(f"  ⚠ Warning: {invalid_dates} invalid dates found")
        
        print(f"  ✓ Date conversion complete. Date range: {self.df[date_column].min()} to {self.df[date_column].max()}")
        
        return self.df
    
    def create_time_features(self, date_column='Order Date'):
        """
        Create time-based features from date column.
        
        Args:
            date_column: Name of the date column
            
        Returns:
            DataFrame: DataFrame with new time features
        """
        print("\n" + "=" * 60)
        print("CREATING TIME FEATURES")
        print("=" * 60)
        
        if date_column not in self.df.columns:
            print(f"  ⚠ Column '{date_column}' not found.")
            return self.df
        
        # Extract date components
        print("  • Extracting Year, Month, Day...")
        self.df['Year'] = self.df[date_column].dt.year
        self.df['Month'] = self.df[date_column].dt.month
        self.df['Day'] = self.df[date_column].dt.day
        
        print("  • Creating Day of Week...")
        self.df['Day of Week'] = self.df[date_column].dt.day_name()
        
        print("  • Creating Quarter...")
        self.df['Quarter'] = self.df[date_column].dt.quarter
        
        print("  • Creating Week Number...")
        self.df['Week Number'] = self.df[date_column].dt.isocalendar().week
        
        print("  • Creating Month Name...")
        self.df['Month Name'] = self.df[date_column].dt.month_name()
        
        print("  • Creating Season...")
        def get_season(month):
            if month in [12, 1, 2]:
                return 'Winter'
            elif month in [3, 4, 5]:
                return 'Spring'
            elif month in [6, 7, 8]:
                return 'Summer'
            else:
                return 'Fall'
        
        self.df['Season'] = self.df['Month'].apply(get_season)
        
        print(f"\n✓ Time features created:")
        print(f"  - Year, Month, Day, Quarter, Week Number")
        print(f"  - Day of Week, Month Name, Season")
        
        return self.df
    
    def calculate_clv(self):
        """
        Calculate Customer Lifetime Value (CLV).
        
        Returns:
            DataFrame: Customer metrics including CLV
        """
        print("\n" + "=" * 60)
        print("CALCULATING CUSTOMER LIFETIME VALUE (CLV)")
        print("=" * 60)
        
        # Aggregate by customer
        customer_metrics = self.df.groupby('Customer ID').agg({
            'Order ID': 'count',
            'Total Amount': ['sum', 'mean'],
            'Order Date': ['min', 'max']
        }).reset_index()
        
        # Flatten column names
        customer_metrics.columns = [
            'Customer ID', 'Order Count', 'Total Spend',
            'Avg Order Value', 'First Order', 'Last Order'
        ]
        
        # Calculate customer lifespan
        customer_metrics['Customer Lifespan (Days)'] = (
            customer_metrics['Last Order'] - customer_metrics['First Order']
        ).dt.days + 1
        
        # Calculate purchase frequency (orders per month)
        customer_metrics['Purchase Frequency'] = (
            customer_metrics['Order Count'] /
            (customer_metrics['Customer Lifespan (Days)'] / 30)
        ).round(2)
        
        # Calculate CLV
        customer_metrics['CLV'] = (
            customer_metrics['Avg Order Value'] *
            customer_metrics['Purchase Frequency'] *
            (customer_metrics['Customer Lifespan (Days)'] / 30)
        ).round(2)
        
        print("\n✓ Customer Lifetime Value calculated:")
        print(f"  - Total Customers: {customer_metrics.shape[0]:,}")
        print(f"  - Average CLV: ${customer_metrics['CLV'].mean():,.2f}")
        print(f"  - Max CLV: ${customer_metrics['CLV'].max():,.2f}")
        print(f"  - Min CLV: ${customer_metrics['CLV'].min():,.2f}")
        
        # Merge back to main dataframe
        self.df = self.df.merge(
            customer_metrics[['Customer ID', 'CLV']],
            on='Customer ID',
            how='left'
        )
        
        return customer_metrics
    
    def save_cleaned_data(self, output_path='data/processed/cleaned_data.csv'):
        """
        Save cleaned dataframe to CSV.
        
        Args:
            output_path: Path to save the cleaned data
        """
        print("\n" + "=" * 60)
        print("SAVING CLEANED DATA")
        print("=" * 60)
        
        self.df.to_csv(output_path, index=False)
        print(f"✓ Cleaned data saved to: {output_path}")
        print(f"  - Shape: {self.df.shape[0]} rows × {self.df.shape[1]} columns")
        
        return output_path
    
    def preprocess(self, save=True, output_path='data/processed/cleaned_data.csv'):
        """
        Run complete preprocessing pipeline.
        
        Args:
            save: Whether to save cleaned data
            output_path: Path to save cleaned data
            
        Returns:
            tuple: (cleaned DataFrame, customer metrics)
        """
        print("\n" + "=" * 70)
        print("COMPLETE DATA PREPROCESSING PIPELINE")
        print("=" * 70)
        
        # Load data
        self.load_data()
        
        # Explore data
        self.explore_data()
        
        # Analyze missing values
        self.analyze_missing_values()
        
        # Handle missing values
        self.handle_missing_values()
        
        # Convert dates
        self.convert_dates()
        
        # Create time features
        self.create_time_features()
        
        # Calculate CLV
        customer_metrics = self.calculate_clv()
        
        # Save cleaned data
        if save:
            self.save_cleaned_data(output_path)
        
        print("\n" + "=" * 70)
        print("PREPROCESSING COMPLETE!")
        print("=" * 70)
        
        return self.df, customer_metrics


def main():
    """Main function to run preprocessing."""
    # Initialize preprocessor
    preprocessor = DataPreprocessor(filepath='data/raw/online_shopping_data.csv')
    
    # Run complete pipeline
    df, customer_metrics = preprocessor.preprocess(
        save=True,
        output_path='data/processed/cleaned_data.csv'
    )
    
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print(f"\nFinal Dataset Shape: {df.shape[0]} rows × {df.shape[1]} columns")
    print(f"\nColumns: {df.columns.tolist()}")
    print(f"\nCustomer Metrics Shape: {customer_metrics.shape[0]} customers")
    
    return df, customer_metrics


if __name__ == "__main__":
    df, metrics = main()
