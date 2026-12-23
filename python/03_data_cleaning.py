import pandas as pd

# Load original dataset
df = pd.read_csv("data/Telco-Customer-Churn.csv")

# Remove extra spaces
df.columns = df.columns.str.strip()

# Clean TotalCharges
df["TotalCharges"] = df["TotalCharges"].astype(str).str.strip()

# Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

# Handle blank TotalCharges for zero-tenure customers
df.loc[
    (df["tenure"] == 0) & (df["TotalCharges"].isna()),
    "TotalCharges"
] = 0

# Check missing values
print("MISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

# Check data types
print("\nUPDATED DATA TYPES")
print(df.dtypes)

# Check dataset shape
print("\nFINAL DATASET SHAPE")
print(df.shape)

# Save cleaned dataset
df.to_csv("data/cleaned_customer_churn.csv", index=False)

print("\nCleaned dataset saved successfully!")
