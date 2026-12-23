import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned_customer_churn.csv")

# Overall customer statistics
total_customers = len(df)
churned_customers = (df["Churn"] == "Yes").sum()
retained_customers = (df["Churn"] == "No").sum()

churn_rate = (churned_customers / total_customers) * 100
retention_rate = (retained_customers / total_customers) * 100

print("CUSTOMER CHURN OVERVIEW")
print("----------------------")
print("Total Customers:", total_customers)
print("Churned Customers:", churned_customers)
print("Retained Customers:", retained_customers)
print("Churn Rate:", round(churn_rate, 2), "%")
print("Retention Rate:", round(retention_rate, 2), "%")

# Churn by contract type
print("\nCHURN BY CONTRACT TYPE")
print("----------------------")
print(pd.crosstab(df["Contract"], df["Churn"]))

# Churn by internet service
print("\nCHURN BY INTERNET SERVICE")
print("-------------------------")
print(pd.crosstab(df["InternetService"], df["Churn"]))

# Average monthly charges by churn status
print("\nAVERAGE MONTHLY CHARGES")
print("-----------------------")
print(df.groupby("Churn")["MonthlyCharges"].mean().round(2))

# Average tenure by churn status
print("\nAVERAGE TENURE")
print("---------------")
print(df.groupby("Churn")["tenure"].mean().round(2))
