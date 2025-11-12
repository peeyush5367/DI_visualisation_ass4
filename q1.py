# File: plotly_iris_scatter.py
import pandas as pd
import plotly.express as px

# Load dataset
data = pd.read_csv('ASSIGNMENT4/iris.csv')

# Create interactive scatter plot
fig = px.scatter(
    data_frame=data,
    x='sepal_length',
    y='petal_length',
    color='species',
    hover_data=['sepal_width', 'petal_width', 'species'],
    title='Interactive Scatter Plot: Sepal Length vs Petal Length (Iris Dataset)',
)

# Show plot
fig.show()
