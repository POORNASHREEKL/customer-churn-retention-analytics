import sqlite3

conn = sqlite3.connect("data/customer_churn.db")

queries = [
    ("CHURN BY CONTRACT", """
        SELECT Contract, COUNT(*) AS total_customers,
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned,
        ROUND(100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*), 2) AS churn_rate
        FROM customers
        GROUP BY Contract
        ORDER BY churn_rate DESC
    """),

    ("CHURN BY INTERNET SERVICE", """
        SELECT InternetService, COUNT(*) AS total_customers,
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned,
        ROUND(100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*), 2) AS churn_rate
        FROM customers
        GROUP BY InternetService
        ORDER BY churn_rate DESC
    """),

    ("CHURN BY PAYMENT METHOD", """
        SELECT PaymentMethod, COUNT(*) AS total_customers,
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned,
        ROUND(100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*), 2) AS churn_rate
        FROM customers
        GROUP BY PaymentMethod
        ORDER BY churn_rate DESC
    """),

    ("AVERAGE MONTHLY CHARGES", """
        SELECT Churn, ROUND(AVG(MonthlyCharges), 2)
        FROM customers
        GROUP BY Churn
    """),

    ("AVERAGE TENURE", """
        SELECT Churn, ROUND(AVG(tenure), 2)
        FROM customers
        GROUP BY Churn
    """)
]

cursor = conn.cursor()

for title, query in queries:
    print(f"\n{title}")
    print("-" * 45)

    cursor.execute(query)

    for row in cursor.fetchall():
        print(row)

conn.close()
