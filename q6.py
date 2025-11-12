import plotly.express as px
import pandas as pd
df = pd.read_csv("world_population.csv")
fig = px.scatter_geo(
df,
lat="Latitude",
lon="Longitude",
text="Country",
size="Population",
color="Country",
hover_name="Country",
hover_data=["Population"],
title="World Population Map"
)
fig.update_layout(geo=dict(showframe=False, showcoastlines=True))
fig.show()