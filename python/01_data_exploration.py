import pandas as pd

# Dataset path
file_path = "data/Telco-Customer-Churn.csv"

# Load dataset
df = pd.read_csv(file_path)

# Display basic information
print("FIRST 5 ROWS")
print(df.head())

print("\nDATASET SHAPE")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns.tolist())

print("\nDATA TYPES")
print(df.dtypes)

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE ROWS")
print(df.duplicated().sum())

print("\nCHURN DISTRIBUTION")
print(df["Churn"].value_counts())

print("\nSTATISTICAL SUMMARY")
print(df.describe(include="all"))
