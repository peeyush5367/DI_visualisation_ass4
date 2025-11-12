# File: altair_student_histogram.py
import pandas as pd
import altair as alt

# Load dataset
data = pd.read_csv("ASSIGNMENT4/student_scores.csv")

# Create a dropdown to select subject
subject_dropdown = alt.binding_select(options=sorted(data["Subject"].unique()), name="Select Subject: ")
subject_select = alt.param(bind=subject_dropdown, value=data["Subject"].unique()[0])

# Create a slider to filter by marks range
marks_slider = alt.binding_range(min=0, max=100, step=5, name="Minimum Marks: ")
marks_select = alt.param(bind=marks_slider, value=0)

# Base chart
base = alt.Chart(data).transform_filter(
    (alt.datum.Subject == subject_select) & (alt.datum.Marks >= marks_select)
)

# Histogram of marks
hist = base.mark_bar(color="steelblue").encode(
    alt.X("Marks:Q", bin=alt.Bin(maxbins=20), title="Marks Range"),
    alt.Y("count()", title="Number of Students"),
    tooltip=["count()", "Marks"]
).properties(
    title="Interactive Marks Distribution by Subject",
    width=600,
    height=400
)

# Combine chart and interactive controls
final_chart = hist.add_params(subject_select, marks_select)

# Display
final_chart.show()
