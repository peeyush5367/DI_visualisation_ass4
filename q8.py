import streamlit as st
import pandas as pd
import plotly.express as px

# Load dataset
df = pd.read_csv("ASSIGNMENT4/ecommerce_sales.csv")

# App title
st.title("E-commerce Sales Dashboard")

# Dropdown to select category
category = st.selectbox(
    "Select Product Category:",
    ["All"] + df['ProductCategory'].unique().tolist()
)

# Filter data if category is not "All"
if category != "All":
    df = df[df['ProductCategory'] == category]

# Create two columns
col1, col2 = st.columns(2)

# Bar chart — Sales by Category
with col1:
    fig1 = px.bar(
        df,
        x="ProductCategory",
        y="Sales",
        color="ProductCategory",
        title="Sales by Category"
    )
    st.plotly_chart(fig1, use_container_width=True)

# Pie chart — Profit by Region
with col2:
    fig2 = px.pie(
        df,
        names="Region",
        values="Profit",
        title="Profit by Region"
    )
    st.plotly_chart(fig2, use_container_width=True)
