import pandas as pd
import sqlite3

# Load SQL-ready dataset
df = pd.read_csv("data/customer_churn_sql_ready.csv")

# Connect to SQLite database
conn = sqlite3.connect("data/customer_churn.db")

# Load data into database table
df.to_sql(
    "customers",
    conn,
    if_exists="replace",
    index=False
)

# Verify records
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM customers")
total_records = cursor.fetchone()[0]

print("DATABASE CREATED SUCCESSFULLY!")
print("Table name: customers")
print("Total records loaded:", total_records)

# Display sample records
print("\nFIRST 5 RECORDS")
print(pd.read_sql_query(
    "SELECT * FROM customers LIMIT 5",
    conn
))

conn.close()
