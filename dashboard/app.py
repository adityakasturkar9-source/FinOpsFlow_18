import streamlit as st
import pandas as pd

# Dashboard title
st.title("FinOpsFlow")
st.subheader("Cloud Cost Intelligence Dashboard")

# Load cleaned dataset
df = pd.read_csv("Dataset/cleaned_cloud_costs.csv")
# Interactive Filters
st.header("Filter Cloud Cost Data")

# Provider filter
providers = ["All"] + sorted(df["cloud_provider"].unique().tolist())
selected_provider = st.selectbox("Select Cloud Provider", providers)

# Team filter
teams = ["All"] + sorted(df["team"].unique().tolist())
selected_team = st.selectbox("Select Team", teams)

# Service filter
services = ["All"] + sorted(df["service"].unique().tolist())
selected_service = st.selectbox("Select Service", services)
# Filter dataset
# filtered_df = df[
#     (df["cloud_provider"] == selected_provider) &
#     (df["team"] == selected_team) &
#     (df["service"] == selected_service)
# ]

# # Display filtered data
# st.subheader("Filtered Cloud Cost Data")
# st.dataframe(filtered_df)

# Apply filters
filtered_df = df.copy()

if selected_provider != "All":
    filtered_df = filtered_df[
        filtered_df["cloud_provider"] == selected_provider
    ]

if selected_team != "All":
    filtered_df = filtered_df[
        filtered_df["team"] == selected_team
    ]

if selected_service != "All":
    filtered_df = filtered_df[
        filtered_df["service"] == selected_service
    ]

# Display filtered data

st.dataframe(filtered_df)
# Cloud Provider-wise Cost Chart
st.header("Cloud Provider-wise Expenditure")

provider_cost = filtered_df.groupby("cloud_provider")["cost_usd"].sum()

st.bar_chart(provider_cost)
# Team-wise expenditure
st.header("Team-wise Expenditure")

team_cost = filtered_df.groupby("team")["cost_usd"].sum()
st.bar_chart(team_cost)


# Service-wise expenditure
st.header("Service-wise Expenditure")

service_cost = filtered_df.groupby("service")["cost_usd"].sum()
st.bar_chart(service_cost)
# Cost Summary
st.header("Cloud Cost Summary")

st.write("Highest spending team:", team_cost.idxmax())
st.write("Highest spending service:", service_cost.idxmax())
st.write("Highest spending provider:", provider_cost.idxmax())



# Calculate KPIs
# Calculate KPIs using filtered data
total_cost = filtered_df["cost_usd"].sum()
average_cost = filtered_df["cost_usd"].mean()
total_transactions = filtered_df["transactions"].sum()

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

provider_cost = filtered_df.groupby("cloud_provider")["cost_usd"].sum()
st.bar_chart(provider_cost)


# Team-wise Cloud Expenditure

st.header("Team-wise Cloud Expenditure")

team_cost = filtered_df.groupby("team")["cost_usd"].sum()
st.bar_chart(team_cost)
# Service-wise Cloud Expenditure

st.header("Service-wise Cloud Expenditure")

service_cost = filtered_df.groupby("service")["cost_usd"].sum()

st.bar_chart(service_cost)
# Cloud Cost Optimization
st.header("Cloud Cost Optimization")

st.subheader("Top 3 Expensive Services")

top_services = service_cost.nlargest(3).reset_index()

top_services.columns = ["service", "cost_usd"]

st.dataframe(top_services, use_container_width=True)

st.subheader("Optimization Recommendation")

if len(service_cost) > 0:
    highest_service = service_cost.idxmax()
    highest_cost = service_cost.max()

    st.write("Most expensive service:", highest_service)
    st.write(f"Total cost: ${highest_cost:,.2f}")

    st.info(
        "Recommendation: Review the usage of this service "
        "and identify unused or unnecessary resources."
    )