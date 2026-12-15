import pandas as pd
import os

# Load original dataset
df = pd.read_csv("FinOpsFlow_18/Dataset/cloud_costs.csv")

print("ORIGINAL DATASET")
print(df.head())

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check duplicate rows
print("\nDUPLICATE ROWS")
print(df.duplicated().sum())

# Check duplicate record IDs
print("\nDUPLICATE RECORD IDs")
print(df["record_id"].duplicated().sum())

# Convert date column
df["date"] = pd.to_datetime(
    df["date"], errors="coerce"
)

# Remove duplicate rows
df = df.drop_duplicates()

# Save cleaned dataset
os.makedirs("dataset", exist_ok=True)

df.to_csv(
    "dataset/cleaned_cloud_costs.csv",
    index=False
)

print("\nDATA CLEANING COMPLETED!")
print("Total Records:", len(df))
print("Cleaned dataset saved successfully.")