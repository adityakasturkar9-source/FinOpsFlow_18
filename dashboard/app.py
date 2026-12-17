import streamlit as st
import pandas as pd

# Dashboard title
st.title("FinOpsFlow")
st.subheader("Cloud Cost Intelligence Dashboard")

# Load cleaned dataset
df = pd.read_csv("Dataset/cleaned_cloud_costs.csv")

# Calculate KPIs
total_cost = df["cost_usd"].sum()
average_cost = df["cost_usd"].mean()
total_transactions = df["transactions"].sum()

# Display KPI cards
st.header("Cloud Cost Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Cloud Cost", f"${total_cost:,.2f}")

with col2:
    st.metric("Average Cloud Cost", f"${average_cost:,.2f}")

with col3:
    st.metric("Total Transactions", f"{total_transactions:,.0f}")

# Display dataset
st.header("Cloud Cost Data")
st.dataframe(df.head())

# Cloud Provider-wise Expenditure

st.header("Cloud Provider-wise Expenditure")

provider_cost = df.groupby("cloud_provider")["cost_usd"].sum()

st.bar_chart(provider_cost)


# Team-wise Cloud Expenditure

st.header("Team-wise Cloud Expenditure")

team_cost = df.groupby("team")["cost_usd"].sum()

st.bar_chart(team_cost)
# Service-wise Cloud Expenditure

st.header("Service-wise Cloud Expenditure")

service_cost = df.groupby("service")["cost_usd"].sum()

st.bar_chart(service_cost)