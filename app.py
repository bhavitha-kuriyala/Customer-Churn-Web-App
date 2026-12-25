import streamlit as st
import pandas as pd
import sqlite3

st.title("📊 Customer Churn & Retention Web App")

# Connect to SQLite Database
conn = sqlite3.connect("churn_data.db")
df = pd.read_csv("https://githubusercontent.com")
df.to_sql("customers", conn, if_exists="replace", index=False)

# Interactive Frontend Filter
contract_type = st.selectbox("Select Contract Type:", df["Contract"].unique())
filtered_data = pd.read_sql_query(f"SELECT gender, tenure, MonthlyCharges, Churn FROM customers WHERE Contract='{contract_type}'", conn)

st.write(f"Showing {len(filtered_data)} customers for {contract_type} contract:")
st.dataframe(filtered_data.head(10))
st.bar_chart(filtered_data["Churn"].value_counts())
