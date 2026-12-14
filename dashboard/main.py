import pandas as pd

# Load the dataset
df = pd.read_csv("FinOpsFlow_18/Dataset/cloud_costs.csv")

# Display first 5 rows
print("FIRST 5 ROWS OF DATASET")
print(df.head())

# Display dataset information
print("\nDATASET INFORMATION")
print(df.info())

# Display number of rows and columns
print("\nDATASET SHAPE")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES")
print(df.columns)

# Display statistical information
print("\nSTATISTICAL SUMMARY")
print(df.describe())