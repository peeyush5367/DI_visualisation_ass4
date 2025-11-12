import plotly.express as px
import pandas as pd
df = pd.read_csv("ASSIGNMENT4/finance_data.csv")
corr = df.corr(numeric_only=True)
fig = px.imshow(corr, text_auto=True, color_continuous_scale='RdBu_r',
title="Correlation Heatmap (Finance Data)")
fig.show()