import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Resolve paths relative to project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "dataset", "cleaned_cloud_costs.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "visualizations")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load and prepare dataset
df = pd.read_csv(DATA_PATH)
df.columns = df.columns.str.strip()
df["date"] = pd.to_datetime(df["date"])
df["month"] = df["date"].dt.to_period("M").astype(str)
df["cost_per_1k_tx"] = (df["cost_usd"] / df["transactions"]) * 1000

sns.set_theme(style="whitegrid")
plt.rcParams["figure.dpi"] = 300

# 1. Total Cloud Spend by Provider
plt.figure(figsize=(8, 5))
provider_spend = df.groupby("cloud_provider")["cost_usd"].sum().sort_values(ascending=False)
ax = sns.barplot(x=provider_spend.index, y=provider_spend.values, hue=provider_spend.index, palette="viridis", legend=False)
plt.title("Total Cloud Spend by Provider ($)", fontsize=13, fontweight="bold", pad=12)
plt.xlabel("Cloud Provider")
plt.ylabel("Total Cost (USD)")
for container in ax.containers:
    ax.bar_label(container, fmt="$%.2f", padding=3, fontsize=9)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "1_spend_by_provider.png"))
plt.close()

# 2. Top 10 Cloud Services by Total Spend
plt.figure(figsize=(10, 6))
service_spend = df.groupby("service")["cost_usd"].sum().sort_values(ascending=False).head(10)
ax = sns.barplot(x=service_spend.values, y=service_spend.index, hue=service_spend.index, palette="magma", legend=False)
plt.title("Top 10 Cloud Services by Spend ($)", fontsize=13, fontweight="bold", pad=12)
plt.xlabel("Total Cost (USD)")
plt.ylabel("Cloud Service")
for container in ax.containers:
    ax.bar_label(container, fmt="$%.2f", padding=4, fontsize=9)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "2_spend_by_service.png"))
plt.close()

# 3. Monthly Spend & Unit Economics Trend (Cost per 1,000 Transactions)
monthly = df.groupby("month", as_index=False).agg(
    total_cost=("cost_usd", "sum"),
    total_tx=("transactions", "sum")
).sort_values("month")
monthly["cost_per_1k_tx"] = (monthly["total_cost"] / monthly["total_tx"]) * 1000

fig, ax1 = plt.subplots(figsize=(9, 5))
sns.barplot(data=monthly, x="month", y="total_cost", color="#4C72B0", alpha=0.8, ax=ax1)
ax1.set_title("Monthly Cloud Spend & Unit Cost Efficiency", fontsize=13, fontweight="bold", pad=12)
ax1.set_xlabel("Month")
ax1.set_ylabel("Total Spend (USD)", color="#4C72B0")

ax2 = ax1.twinx()
sns.lineplot(data=monthly, x="month", y="cost_per_1k_tx", color="#DD8452", marker="o", linewidth=2.5, ax=ax2)
ax2.set_ylabel("Cost per 1,000 Transactions ($)", color="#DD8452")
ax2.grid(False)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "3_monthly_unit_economics.png"))
plt.close()

# 4. Spend Breakdown by Team & Environment
plt.figure(figsize=(9, 5))
team_env = df.groupby(["team", "environment"], as_index=False)["cost_usd"].sum()
sns.barplot(data=team_env, x="team", y="cost_usd", hue="environment", palette="Set2")
plt.title("Cloud Spend by Team & Environment", fontsize=13, fontweight="bold", pad=12)
plt.xlabel("Team")
plt.ylabel("Total Cost (USD)")
plt.legend(title="Environment")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "4_spend_by_team_environment.png"))
plt.close()

# 5. Regional Cost Distribution
plt.figure(figsize=(8, 5))
region_spend = df.groupby("region")["cost_usd"].sum().sort_values(ascending=False)
ax = sns.barplot(x=region_spend.index, y=region_spend.values, hue=region_spend.index, palette="crest", legend=False)
plt.title("Cloud Spend by Region ($)", fontsize=13, fontweight="bold", pad=12)
plt.xlabel("Region")
plt.ylabel("Total Cost (USD)")
for container in ax.containers:
    ax.bar_label(container, fmt="$%.2f", padding=3, fontsize=9)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "5_spend_by_region.png"))
plt.close()

print("All 5 visualizations saved successfully to:", OUTPUT_DIR)