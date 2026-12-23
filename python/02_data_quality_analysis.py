import pandas as pd

df = pd.read_csv("data/Telco-Customer-Churn.csv")

# Check blank TotalCharges values
df["TotalCharges"] = df["TotalCharges"].astype(str).str.strip()

print("BLANK TOTALCHARGES")
print((df["TotalCharges"] == "").sum())

print("\nCUSTOMERS WITH BLANK TOTALCHARGES")
print(df[df["TotalCharges"] == ""][["customerID", "tenure", "TotalCharges", "Churn"]])

# Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

print("\nMISSING VALUES AFTER CONVERSION")
print(df.isnull().sum())

print("\nCUSTOMERS WITH ZERO TENURE")
print((df["tenure"] == 0).sum())

print("\nDUPLICATE CUSTOMER IDs")
print(df["customerID"].duplicated().sum())
