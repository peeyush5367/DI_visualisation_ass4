# File: plotly_temperature_trend.py
import pandas as pd
import plotly.express as px

# Load dataset
data = pd.read_csv("ASSIGNMENT4/temperature.csv")

# Ensure Date column is in datetime format
data["Date"] = pd.to_datetime(data["Date"])

# Create interactive line chart
fig = px.line(
    data_frame=data,
    x="Date",
    y="Temperature",
    color="City",
    title="Temperature Trends Over Time for Multiple Cities",
    markers=True,  # adds dots to each data point
)

# Customize layout
fig.update_layout(
    xaxis_title="Date",
    yaxis_title="Temperature (°C)",
    legend_title="City",
    hovermode="x unified"
)

# Show plot
fig.show()
