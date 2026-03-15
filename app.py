import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="COVID-19 Dashboard", layout="wide")

data = pd.read_csv("data/countries-aggregated.csv")

st.title("COVID-19 Global Dashboard")

st.write("Explore COVID-19 trends by country.")

country = st.selectbox("Select Country", sorted(data["Country"].unique()))
metric = st.selectbox("Select Metric", ["Confirmed", "Deaths", "Recovered"])

country_data = data[data["Country"] == country]

fig = px.line(
    country_data,
    x="Date",
    y=metric,
    title=f"{metric} Cases in {country}"
)

st.plotly_chart(fig, use_container_width=True)