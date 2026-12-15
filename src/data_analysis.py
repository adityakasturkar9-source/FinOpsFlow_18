import pandas as pd

# Load cleaned dataset
df = pd.read_csv("Dataset/cleaned_cloud_costs.csv")

# 1. Total cloud expenditure
total_cost = df["cost_usd"].sum()

print("TOTAL CLOUD EXPENDITURE:")
print(total_cost)

# 2. Average cloud expenditure
average_cost = df["cost_usd"].mean()

print("\nAVERAGE CLOUD EXPENDITURE:")
print(average_cost)

# 3. Provider-wise expenses
provider_cost = df.groupby(
    "cloud_provider"
)["cost_usd"].sum()

print("\nPROVIDER-WISE EXPENSES:")
print(provider_cost)

# 4. Team-wise expenses
team_cost = df.groupby(
    "team"
)["cost_usd"].sum()

print("\nTEAM-WISE EXPENSES:")
print(team_cost)

# 5. Service-wise expenses
service_cost = df.groupby(
    "service"
)["cost_usd"].sum()

print("\nSERVICE-WISE EXPENSES:")
print(service_cost)

# 6. Most expensive service
expensive_service = service_cost.idxmax()

print("\nMOST EXPENSIVE SERVICE:")
print(expensive_service)

# 7. Cost per transaction
total_transactions = df["transactions"].sum()

cost_per_transaction = total_cost / total_transactions

print("\nCOST PER TRANSACTION:")
print(cost_per_transaction)

print("\nCLOUD COST ANALYSIS COMPLETED!")