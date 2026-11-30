
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="MP Grievance Intelligence AI",
    page_icon="🏛️",
    layout="wide"
)

st.title("🏛️ MP Grievance Intelligence AI")
st.subheader("AI-powered Grievance Analytics Dashboard")

data = pd.read_csv("data/sample_grievances.csv")

st.metric("Total Complaints", len(data))
st.metric("Departments", data["department"].nunique())
st.metric("Districts", data["district"].nunique())

st.header("Grievance Records")
st.dataframe(data, use_container_width=True)

st.header("Department-wise Complaints")
st.bar_chart(data["department"].value_counts())

st.header("District-wise Complaints")
st.bar_chart(data["district"].value_counts())

st.success("Grievance dashboard loaded successfully!")
