import streamlit as st
import pandas as pd
import plotly.express as px
from data_processing import (
    load_and_process_data, 
    get_kpis, 
    get_sales_trend, 
    get_sales_by_category, 
    get_sales_by_region, 
    get_profit_by_region, 
    get_top_products
)

# Page configuration for a professional look
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling and "card-based" feel
st.markdown("""
<style>
    .kpi-card {
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.05);
        text-align: center;
        border-left: 5px solid #4CAF50;
    }
    .kpi-card h3 {
        margin: 0;
        color: #6c757d;
        font-size: 1rem;
        font-weight: 600;
    }
    .kpi-card h2 {
        margin: 10px 0 0 0;
        color: #212529;
        font-size: 1.8rem;
    }
    .stPlotlyChart {
        border-radius: 10px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.05);
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------------------------
# Sidebar Navigation and Filters
# ----------------------------------------------------------------------
st.sidebar.title("📊 Navigation")
page = st.sidebar.radio("Go to:", ["Overview", "Sales Analysis", "Product Analysis", "Reports"])

st.sidebar.markdown("---")
st.sidebar.header("Filter Data")

# Load data
df = load_and_process_data('sales_data.csv')

# Get min and max dates for the date slider
min_date = df['Order Date'].min().date()
max_date = df['Order Date'].max().date()

# Date Range Filter
date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Region Filter
regions = ['All'] + list(df['Region'].unique())
selected_region = st.sidebar.selectbox("Select Region", regions)

# Filter the dataframe based on selections
filtered_df = df.copy()

if len(date_range) == 2:
    start_dt, end_dt = date_range
    filtered_df = filtered_df[(filtered_df['Order Date'].dt.date >= start_dt) & (filtered_df['Order Date'].dt.date <= end_dt)]

if selected_region != 'All':
    filtered_df = filtered_df[filtered_df['Region'] == selected_region]

# ----------------------------------------------------------------------
# Main Content Area
# ----------------------------------------------------------------------
st.title("📈 Sales Data Analysis and Dashboard")
st.markdown("Analyze sales data to gain insights into revenue trends, profit distribution, and performance metrics.")

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

# Helper function to format currency
def format_currency(val):
    return f"₹{val:,.2f}"

# ----------------------------------------------------------------------
# Page: Overview
# ----------------------------------------------------------------------
if page == "Overview":
    
    # KPI Cards Row
    total_sales, total_profit, total_orders, avg_order_value = get_kpis(filtered_df)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="kpi-card">
            <h3>Total Sales</h3>
            <h2>{format_currency(total_sales)}</h2>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown(f"""
        <div class="kpi-card" style="border-left-color: #2196F3;">
            <h3>Total Profit</h3>
            <h2>{format_currency(total_profit)}</h2>
        </div>
        """, unsafe_allow_html=True)
        
    with col3:
        st.markdown(f"""
        <div class="kpi-card" style="border-left-color: #FF9800;">
            <h3>Total Orders</h3>
            <h2>{total_orders:,}</h2>
        </div>
        """, unsafe_allow_html=True)
        
    with col4:
        st.markdown(f"""
        <div class="kpi-card" style="border-left-color: #9C27B0;">
            <h3>Average Order Value</h3>
            <h2>{format_currency(avg_order_value)}</h2>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Charts Row 1
    col_chart1, col_chart2 = st.columns(2)
    
    with col_chart1:
        st.subheader("Monthly Sales Trend")
        trend_df = get_sales_trend(filtered_df)
        fig_trend = px.line(
            trend_df, x='MonthName', y='Sales', 
            markers=True, 
            line_shape='spline',
            color_discrete_sequence=['#4CAF50']
        )
        fig_trend.update_layout(xaxis_title="Month", yaxis_title="Sales (₹)", plot_bgcolor="rgba(0,0,0,0)", margin=dict(l=20, r=20, t=30, b=20))
        fig_trend.update_xaxes(showgrid=False)
        fig_trend.update_yaxes(showgrid=True, gridcolor='lightgray')
        st.plotly_chart(fig_trend, use_container_width=True)
        
    with col_chart2:
        st.subheader("Sales by Category")
        cat_df = get_sales_by_category(filtered_df)
        fig_cat = px.bar(
            cat_df, x='Category', y='Sales',
            color='Sales',
            color_continuous_scale='Viridis'
        )
        fig_cat.update_layout(xaxis_title="Category", yaxis_title="Sales (₹)", plot_bgcolor="rgba(0,0,0,0)", margin=dict(l=20, r=20, t=30, b=20))
        fig_cat.update_xaxes(showgrid=False)
        st.plotly_chart(fig_cat, use_container_width=True)

    # Charts Row 2
    col_chart3, col_chart4 = st.columns(2)
    
    with col_chart3:
        st.subheader("Sales by Region")
        reg_df = get_sales_by_region(filtered_df)
        fig_pie = px.pie(
            reg_df, names='Region', values='Sales',
            hole=0.4,
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig_pie.update_layout(margin=dict(l=20, r=20, t=30, b=20))
        fig_pie.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig_pie, use_container_width=True)
        
    with col_chart4:
        st.subheader("Profit by Region")
        prof_df = get_profit_by_region(filtered_df)
        fig_hbar = px.bar(
            prof_df, y='Region', x='Profit', orientation='h',
            color='Profit', color_continuous_scale='Blues'
        )
        fig_hbar.update_layout(xaxis_title="Profit (₹)", yaxis_title="Region", plot_bgcolor="rgba(0,0,0,0)", margin=dict(l=20, r=20, t=30, b=20))
        fig_hbar.update_yaxes(showgrid=False)
        st.plotly_chart(fig_hbar, use_container_width=True)

    # Top Products Table
    st.markdown("---")
    st.subheader("Top 5 Products by Sales")
    top_products_df = get_top_products(filtered_df, top_n=5)
    
    # Styling the dataframe
    st.dataframe(
        top_products_df.style.format({
            "Sales": "₹{:,.2f}",
            "Profit": "₹{:,.2f}"
        }).background_gradient(subset=['Sales'], cmap='Greens'),
        use_container_width=True,
        hide_index=True
    )

# ----------------------------------------------------------------------
# Other Pages (Placeholders to demonstrate structure)
# ----------------------------------------------------------------------
elif page == "Sales Analysis":
    st.header("Sales Analysis")
    st.write("This section can contain deeper analysis, year-over-year comparisons, and sales forecasting.")
    # Show detailed sales table
    st.dataframe(filtered_df[['Order ID', 'Order Date', 'Category', 'Product Name', 'Sales']], use_container_width=True)
    
elif page == "Product Analysis":
    st.header("Product Analysis")
    st.write("This section focuses on individual product performance, inventory turnover, and profitability margins per product.")
    prod_summary = filtered_df.groupby('Product Name').agg({'Quantity': 'sum', 'Sales': 'sum', 'Profit': 'sum'}).reset_index()
    st.dataframe(prod_summary.sort_values('Sales', ascending=False), use_container_width=True)

elif page == "Reports":
    st.header("Reports")
    st.write("Export and download raw data or pre-generated PDF reports here.")
    st.download_button(
        label="Download Filtered Data as CSV",
        data=filtered_df.to_csv(index=False).encode('utf-8'),
        file_name='filtered_sales_data.csv',
        mime='text/csv',
    )
