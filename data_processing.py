import pandas as pd
import os
import streamlit as st

@st.cache_data
def load_and_process_data(file_path='sales_data.csv'):
    """
    Loads data from CSV and performs basic data cleaning and processing.
    """
    if not os.path.exists(file_path):
        st.error(f"Dataset '{file_path}' not found! Please run generate_dataset.py first.")
        st.stop()
        
    # 1. Load dataset from CSV
    df = pd.read_csv(file_path)
    
    # 2. Handle missing values
    # Fill missing regions with 'Unknown'
    df['Region'] = df['Region'].fillna('Unknown')
    # Fill any other potential missing values with appropriate defaults
    df = df.dropna(subset=['Order ID', 'Order Date'])
    
    # 3. Remove duplicates
    df = df.drop_duplicates()
    
    # 4. Convert date column properly
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    
    # 5. Create new columns: Month, Year, MonthName
    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.month
    # Use strftime to get the abbreviated month name (Jan, Feb, etc.)
    df['MonthName'] = df['Order Date'].dt.strftime('%b')
    
    return df

def get_kpis(df):
    """Calculate key performance indicators."""
    total_sales = df['Sales'].sum()
    total_profit = df['Profit'].sum()
    total_orders = df['Order ID'].nunique()
    
    if total_orders > 0:
        avg_order_value = total_sales / total_orders
    else:
        avg_order_value = 0
        
    return total_sales, total_profit, total_orders, avg_order_value

def get_sales_trend(df):
    """Aggregate sales and profit over time (Monthly)."""
    # Group by month number to keep sorting correct, then map to name if needed
    trend_df = df.groupby(['Month', 'MonthName'])[['Sales', 'Profit']].sum().reset_index()
    trend_df = trend_df.sort_values('Month')
    return trend_df

def get_sales_by_category(df):
    """Aggregate sales by category."""
    cat_df = df.groupby('Category')['Sales'].sum().reset_index()
    cat_df = cat_df.sort_values('Sales', ascending=False)
    return cat_df

def get_sales_by_region(df):
    """Aggregate sales by region."""
    reg_df = df.groupby('Region')['Sales'].sum().reset_index()
    return reg_df

def get_profit_by_region(df):
    """Aggregate profit by region."""
    prof_df = df.groupby('Region')['Profit'].sum().reset_index()
    prof_df = prof_df.sort_values('Profit', ascending=True)
    return prof_df

def get_top_products(df, top_n=5):
    """Get the top products based on total sales."""
    prod_df = df.groupby('Product Name')[['Sales', 'Quantity', 'Profit']].sum().reset_index()
    prod_df = prod_df.sort_values('Sales', ascending=False).head(top_n)
    return prod_df
