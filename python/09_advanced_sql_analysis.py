import sqlite3

conn = sqlite3.connect("data/customer_churn.db")

queries = [
    ("CHURN BY TENURE GROUP", """
        SELECT TenureGroup, COUNT(*),
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END),
        ROUND(100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*), 2)
        FROM customers
        GROUP BY TenureGroup
        ORDER BY 4 DESC
    """),

    ("MONTHLY CHARGES BY CHURN STATUS", """
        SELECT Churn, COUNT(*),
        ROUND(SUM(MonthlyCharges), 2),
        ROUND(AVG(MonthlyCharges), 2)
        FROM customers
        GROUP BY Churn
    """),

    ("CHURN BY GENDER", """
        SELECT gender, COUNT(*),
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END),
        ROUND(100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*), 2)
        FROM customers
        GROUP BY gender
    """),

    ("CHURN BY TECH SUPPORT", """
        SELECT TechSupport, COUNT(*),
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END),
        ROUND(100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*), 2)
        FROM customers
        GROUP BY TechSupport
        ORDER BY 4 DESC
    """),

    ("AVERAGE MONTHLY CHARGES BY CONTRACT", """
        SELECT Contract, COUNT(*),
        ROUND(AVG(MonthlyCharges), 2)
        FROM customers
        GROUP BY Contract
        ORDER BY 3 DESC
    """)
        ,
    ("REVENUE BY INTERNET SERVICE", """
        SELECT InternetService, COUNT(*),
        ROUND(SUM(MonthlyCharges), 2),
        ROUND(AVG(MonthlyCharges), 2)
        FROM customers
        GROUP BY InternetService
        ORDER BY 3 DESC
    """),

    ("REVENUE BY PAYMENT METHOD", """
        SELECT PaymentMethod, COUNT(*),
        ROUND(SUM(MonthlyCharges), 2),
        ROUND(AVG(MonthlyCharges), 2)
        FROM customers
        GROUP BY PaymentMethod
        ORDER BY 3 DESC
    """),

    ("TOP 10 CUSTOMERS BY MONTHLY CHARGES", """
        SELECT customerID, Contract, InternetService,
        MonthlyCharges, Churn
        FROM customers
        ORDER BY MonthlyCharges DESC
        LIMIT 10
    """)
]

cursor = conn.cursor()

for title, query in queries:
    print(f"\n{title}")
    print("-" * 50)

    cursor.execute(query)

    for row in cursor.fetchall():
        print(row)

conn.close()
