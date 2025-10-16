import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="HR Dashboard", layout="wide")

st.title("💼 HR Analytics Dashboard")

st.write("இது ஒரு *HR Employee Data Dashboard* — Streamlit Cloud வழியாக இயங்குகிறது!")

# Sample data (உங்க dataset இருந்தா அதைக் upload பண்ணலாம்)
data = {
    "Department": ["HR", "Finance", "IT", "HR", "IT", "Finance", "HR"],
    "Gender": ["F", "M", "M", "F", "F", "M", "M"],
    "Salary": [45000, 60000, 75000, 50000, 72000, 58000, 49000],
    "Experience": [2, 5, 7, 3, 6, 4, 2]
}

df = pd.DataFrame(data)

# KPIs
avg_salary = int(df["Salary"].mean())
avg_exp = round(df["Experience"].mean(), 1)
total_employees = len(df)

st.metric("👩‍💼 Total Employees", total_employees)
st.metric("💰 Average Salary", f"₹{avg_salary}")
st.metric("🧠 Avg Experience", f"{avg_exp} years")

# Charts
col1, col2 = st.columns(2)

with col1:
    fig1 = px.bar(df, x="Department", y="Salary", color="Department", title="Department-wise Salary")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    fig2 = px.pie(df, names="Gender", title="Gender Distribution")
    st.plotly_chart(fig2, use_container_width=True)
