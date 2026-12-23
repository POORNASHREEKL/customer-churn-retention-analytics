import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned_customer_churn.csv")

# Create tenure groups
df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=[
        "0-12 Months",
        "13-24 Months",
        "25-48 Months",
        "49-72 Months"
    ]
)

# Create churn flag
df["ChurnFlag"] = df["Churn"].map({
    "Yes": 1,
    "No": 0
})

# Create customer status
df["CustomerStatus"] = df["Churn"].map({
    "Yes": "Churned",
    "No": "Retained"
})

# Save Power BI dataset
df.to_csv(
    "data/customer_churn_powerbi.csv",
    index=False
)

print("POWER BI DATASET CREATED!")
print("Total rows:", len(df))
print("Total columns:", len(df.columns))
print("\nNew columns:")
print(df[["TenureGroup", "ChurnFlag", "CustomerStatus"]].head())

print("\nDataset saved successfully!")
