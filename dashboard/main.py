import pandas as pd

# Load the dataset
try:
    df = pd.read_csv("Dataset/cloud_costs.csv")

    print("DATASET LOADED SUCCESSFULLY!")

    # Display first 5 rows
    print("\nFIRST 5 ROWS OF DATASET")
    print(df.head())

    # Display dataset information
    print("\nDATASET INFORMATION")
    df.info()

    # Display number of rows and columns
    print("\nDATASET SHAPE")
    print(df.shape)

    # Display column names
    print("\nCOLUMN NAMES")
    print(df.columns.tolist())

    # Check missing values
    print("\nMISSING VALUES")
    print(df.isnull().sum())

    # Check duplicate rows
    print("\nDUPLICATE ROWS")
    print(df.duplicated().sum())

    # Statistical summary
    print("\nSTATISTICAL SUMMARY")
    print(df.describe())

except FileNotFoundError:
    print("ERROR: Dataset file not found. Check the file path.")

except pd.errors.EmptyDataError:
    print("ERROR: Dataset file is empty.")