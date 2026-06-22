import pandas as pd
import streamlit as st
import plotly.express as px

df = pd.read_csv("jobs.csv")

st.title("AI Job Market Analyzer")

st.subheader("Dataset")
st.dataframe(df)

skill_counts = df["skill"].value_counts()

fig = px.bar(
    x=skill_counts.index,
    y=skill_counts.values,
    labels={
        "x": "Skills",
        "y": "Demand"
    },
    title="Most In-Demand AI Skills"
)

st.plotly_chart(fig)

avg_salary = df["salary"].mean()

st.metric(
    label="Average Salary",
    value=f"Rs {avg_salary:,.0f}"
)