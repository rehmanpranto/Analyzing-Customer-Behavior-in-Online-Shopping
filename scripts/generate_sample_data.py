"""
Sample Data Generator
=====================
Generates realistic sample data for the online shopping analysis project.
Run this if you don't have actual data to test the analysis pipeline.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_sample_data(n_orders=10000, seed=42):
    """
    Generate realistic sample online shopping data.
    
    Args:
        n_orders: Number of orders to generate
        seed: Random seed for reproducibility
        
    Returns:
        DataFrame: Generated sample data
    """
    np.random.seed(seed)
    random.seed(seed)
    
    print("=" * 60)
    print("GENERATING SAMPLE DATA")
    print("=" * 60)
    
    # Define data categories
    product_categories = {
        'Electronics': ['Smartphone', 'Laptop', 'Tablet', 'Headphones', 'Smart Watch', 'Camera', 'Speaker', 'Charger'],
        'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Dress', 'Sweater', 'Shorts', 'Skirt', 'Coat'],
        'Home & Garden': ['Lamp', 'Rug', 'Curtains', 'Plant Pot', 'Wall Art', 'Cushion', 'Vase', 'Clock'],
        'Beauty': ['Skincare Set', 'Perfume', 'Makeup Kit', 'Hair Dryer', 'Nail Polish', 'Lipstick', 'Face Cream', 'Shampoo'],
        'Sports': ['Yoga Mat', 'Dumbbells', 'Running Shoes', 'Basketball', 'Tennis Racket', 'Swimming Goggles', 'Fitness Tracker', 'Jump Rope'],
        'Books': ['Fiction Novel', 'Cookbook', 'Self-Help Book', 'Biography', 'Science Book', 'History Book', 'Art Book', 'Travel Guide']
    }
    
    payment_methods = ['Credit Card', 'Debit Card', 'PayPal', 'Apple Pay', 'Google Pay', 'Bank Transfer']
    
    cities = [
        'New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix',
        'Philadelphia', 'San Antonio', 'San Diego', 'Dallas', 'San Jose',
        'Austin', 'Jacksonville', 'Fort Worth', 'Columbus', 'Seattle',
        'Denver', 'Boston', 'Portland', 'Miami', 'Atlanta'
    ]
    
    # Generate Customer IDs (fewer customers than orders for repeat purchases)
    n_customers = int(n_orders * 0.3)  # 30% unique customers
    customer_ids = [f"CUST{str(i).zfill(5)}" for i in range(1, n_customers + 1)]
    
    # Generate order data
    orders = []
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2025, 12, 31)
    date_range = (end_date - start_date).days
    
    for i in range(n_orders):
        order_id = f"ORD{str(i + 1).zfill(6)}"
        customer_id = random.choice(customer_ids)
        order_date = start_date + timedelta(days=random.randint(0, date_range))
        
        # Add seasonality bias (more orders in Nov-Dec)
        month = order_date.month
        if month in [11, 12]:
            if random.random() < 0.3:  # 30% more likely to order in Nov-Dec
                order_date = start_date + timedelta(days=random.randint(300, 365))
        
        category = random.choice(list(product_categories.keys()))
        product_name = random.choice(product_categories[category])
        
        # Price based on category
        base_prices = {
            'Electronics': (50, 1500),
            'Clothing': (20, 200),
            'Home & Garden': (15, 300),
            'Beauty': (10, 150),
            'Sports': (15, 500),
            'Books': (10, 80)
        }
        
        min_price, max_price = base_prices[category]
        price = round(random.uniform(min_price, max_price), 2)
        quantity = random.choices([1, 2, 3, 4, 5], weights=[60, 25, 10, 3, 2])[0]
        total_amount = round(price * quantity, 2)
        
        # Add discount for higher quantities
        if quantity >= 3:
            total_amount = round(total_amount * random.uniform(0.85, 0.95), 2)
        
        payment_method = random.choices(
            payment_methods, 
            weights=[35, 25, 20, 10, 5, 5]
        )[0]
        
        city = random.choice(cities)
        
        orders.append({
            'Customer ID': customer_id,
            'Order ID': order_id,
            'Order Date': order_date.strftime('%Y-%m-%d'),
            'Product Category': category,
            'Product Name': product_name,
            'Quantity': quantity,
            'Price': price,
            'Total Amount': total_amount,
            'Payment Method': payment_method,
            'City': city
        })
    
    df = pd.DataFrame(orders)
    
    # Add some missing values (realistic scenario)
    missing_indices = random.sample(range(len(df)), int(len(df) * 0.02))
    df.loc[missing_indices[:len(missing_indices)//2], 'Payment Method'] = np.nan
    df.loc[missing_indices[len(missing_indices)//2:], 'City'] = np.nan
    
    print(f"\n✓ Generated {len(df):,} orders")
    print(f"  - Unique Customers: {df['Customer ID'].nunique():,}")
    print(f"  - Date Range: {df['Order Date'].min()} to {df['Order Date'].max()}")
    print(f"  - Product Categories: {df['Product Category'].nunique()}")
    print(f"  - Cities: {df['City'].nunique()}")
    print(f"  - Missing Values: {df.isnull().sum().sum()}")
    
    return df


def main():
    """Generate sample data and save to file."""
    # Generate data
    df = generate_sample_data(n_orders=10000, seed=42)
    
    # Save to raw data folder
    output_path = 'data/raw/online_shopping_data.csv'
    df.to_csv(output_path, index=False)
    print(f"\n✓ Sample data saved to: {output_path}")
    
    # Display sample
    print("\n" + "=" * 60)
    print("SAMPLE DATA PREVIEW")
    print("=" * 60)
    print(df.head(10))
    
    return df


if __name__ == "__main__":
    df = main()
