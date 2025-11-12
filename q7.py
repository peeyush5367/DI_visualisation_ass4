import plotly.express as px
import pandas as pd
df = pd.read_csv("ASSIGNMENT4/app_usage.csv")
fig = px.pie(
df,
names="Application",
values="Usage_Hours",
title="Application Usage Time",
hover_data=["Usage_Hours"]
)
fig.update_traces(textposition="inside", pull=[0.05]*len(df))
fig.show()