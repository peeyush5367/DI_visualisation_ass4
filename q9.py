import plotly.express as px
import pandas as pd
df = pd.read_csv("ASSIGNMENT4/covid_cases.csv")
fig = px.line(df, x="Date", y="Confirmed", color="Country",
hover_data=["Deaths", "Recovered"],
title="COVID-19 Confirmed Cases Over Time")
fig.show()