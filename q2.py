# File: bokeh_sales_bar_chart.py
import pandas as pd
from bokeh.io import curdoc
from bokeh.models import ColumnDataSource, HoverTool, Select
from bokeh.plotting import figure
from bokeh.layouts import column

# Load dataset
data = pd.read_csv("ASSIGNMENT4/sales_data.csv")

# Get unique products
products = sorted(data["Product"].unique())

# Initial product
initial_product = products[0]

# Filter data for initial product
filtered_data = data[data["Product"] == initial_product]

# Create ColumnDataSource
source = ColumnDataSource(data=dict(
    Month=filtered_data["Month"],
    Sales=filtered_data["Sales"]
))

# Create figure
p = figure(
    x_range=filtered_data["Month"],
    height=400,
    title=f"Monthly Sales for {initial_product}",
    toolbar_location=None,
    tools="",
)

# Add bar glyph
p.vbar(x='Month', top='Sales', width=0.6, source=source, color="skyblue")

# Add hover tool
hover = HoverTool(tooltips=[("Month", "@Month"), ("Sales", "@Sales")])
p.add_tools(hover)

# Axis labels
p.xaxis.axis_label = "Month"
p.yaxis.axis_label = "Sales"

# Dropdown menu
dropdown = Select(title="Select Product:", value=initial_product, options=products)

# Callback function to update chart
def update_plot(attr, old, new):
    product = dropdown.value
    new_data = data[data["Product"] == product]
    source.data = dict(Month=new_data["Month"], Sales=new_data["Sales"])
    p.x_range.factors = list(new_data["Month"])
    p.title.text = f"Monthly Sales for {product}"

# Attach callback
dropdown.on_change("value", update_plot)

# Layout
layout = column(dropdown, p)

# Add to document
curdoc().add_root(layout)
curdoc().title = "Interactive Sales Chart"
