import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_sales_data(num_rows=1000, output_file='sales_data.csv'):
    """
    Generates a realistic sample dataset for a sales dashboard.
    """
    print(f"Generating {num_rows} rows of sales data...")
    
    # Constants for our realistic data
    regions = ['North', 'South', 'East', 'West']
    categories = ['Electronics', 'Furniture', 'Clothing', 'Accessories', 'Others']
    
    products = {
        'Electronics': ['Smartphone', 'Laptop', 'Tablet', 'Smartwatch', 'Headphones'],
        'Furniture': ['Office Chair', 'Desk', 'Sofa', 'Dining Table', 'Bookshelf'],
        'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Sweater', 'Sneakers'],
        'Accessories': ['Wallet', 'Belt', 'Sunglasses', 'Backpack', 'Watch'],
        'Others': ['Notebook', 'Pen Set', 'Water Bottle', 'Coffee Mug', 'Desk Lamp']
    }
    
    # Generate dates for the year 2024
    start_date = datetime(2024, 1, 1)
    end_date = datetime(2024, 12, 31)
    date_range = (end_date - start_date).days
    
    data = []
    
    for i in range(num_rows):
        # Generate random date in 2024
        random_days = random.randint(0, date_range)
        order_date = start_date + timedelta(days=random_days)
        
        # Select region and category
        region = random.choice(regions)
        category = random.choice(categories)
        product_name = random.choice(products[category])
        
        # Generate Sales and Quantity (realistic numbers)
        quantity = random.randint(1, 10)
        
        # Base prices depending on category
        if category == 'Electronics':
            base_price = random.uniform(2000, 50000)
        elif category == 'Furniture':
            base_price = random.uniform(1500, 25000)
        elif category == 'Clothing':
            base_price = random.uniform(300, 5000)
        elif category == 'Accessories':
            base_price = random.uniform(150, 3000)
        else:
            base_price = random.uniform(50, 1000)
            
        sales = round(base_price * quantity, 2)
        
        # Generate Profit (randomly between -5% to 35% of sales)
        profit_margin = random.uniform(-0.05, 0.35)
        profit = round(sales * profit_margin, 2)
        
        order_id = f"ORD-2024-{1000 + i}"
        
        data.append([order_id, order_date.strftime('%Y-%m-%d'), region, category, product_name, sales, quantity, profit])
        
    df = pd.DataFrame(data, columns=['Order ID', 'Order Date', 'Region', 'Category', 'Product Name', 'Sales', 'Quantity', 'Profit'])
    
    # Inject some intentional flaws for data processing demonstration
    # 1. Missing values
    num_missing = int(num_rows * 0.02) # 2% missing values in 'Region'
    missing_indices = random.sample(range(num_rows), num_missing)
    df.loc[missing_indices, 'Region'] = np.nan
    
    # 2. Duplicates
    num_duplicates = int(num_rows * 0.01) # 1% duplicates
    duplicates = df.sample(n=num_duplicates)
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # Save to CSV
    df.to_csv(output_file, index=False)
    print(f"Data generation complete! Saved to {output_file}")
    print(f"Total rows (including duplicates): {len(df)}")

if __name__ == "__main__":
    generate_sales_data(2000)
