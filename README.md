# Customer Churn & Retention Analytics


## Power BI Dashboard Preview

![Customer Churn and Retention Dashboard](powerbi/Customer_Churn_Retention_Dashboard.png)


## Project Overview
This project analyses customer churn patterns and retention trends using the IBM Telco Customer Churn dataset. The objective is to identify customer segments with higher churn rates and generate actionable business insights that can help improve customer retention.

## Tools & Technologies
- **Python:** Pandas, NumPy, data cleaning and exploratory data analysis
- **SQL:** SQLite, business queries and customer segmentation
- **Power BI:** Interactive dashboard, DAX measures and data visualisation

## Dataset
- Source: IBM Telco Customer Churn dataset
- Total records: 7,043 customers
- Original columns: 21

## Project Workflow

### 1. Data Exploration & Cleaning
- Examined dataset structure and data types.
- Identified missing values and duplicate customer records.
- Converted TotalCharges into a numeric field.
- Handled 11 blank TotalCharges values by replacing them with zero because those customers had zero tenure.
- Generated a cleaned dataset.

### 2. Exploratory Data Analysis
- Analysed churned and retained customers.
- Calculated churn and retention rates.
- Examined customer tenure, contract types, internet services and payment methods.
- Identified customer segments associated with higher churn.

### 3. SQL Analysis
- Loaded 7,043 customer records into SQLite.
- Created SQL queries to analyse churn patterns.
- Examined churn by contract, internet service, payment method and tenure group.
- Analysed monthly charges and customer segments.

### 4. Power BI Dashboard
Developed an interactive dashboard containing:

**Key Performance Indicators**
- Total Customers
- Churned Customers
- Retained Customers
- Churn Rate
- Retention Rate
- Average Monthly Charges

**Visualisations**
- Churn by Contract
- Churn by Internet Service
- Churn by Tenure Group
- Churn by Payment Method

**Interactive Filters**
- Contract
- Internet Service
- Payment Method

## Key Business Insights

1. Overall customer churn rate is **26.54%**, while the retention rate is **73.46%**.
2. Month-to-month contract customers have a churn rate of approximately **42.71%**.
3. Customers with tenure between 0 and 12 months have the highest churn rate at **47.44%**.
4. Electronic check users have a churn rate of approximately **45.29%**.
5. Customers without tech support have a churn rate of approximately **41.64%**.
6. Fiber optic customers show a churn rate of approximately **41.89%**.

These findings indicate customer segments that may benefit from targeted retention strategies. The observed relationships are associations and do not establish causation.

## Project Structure

```text
customer-churn-analytics/
│
├── data/
├── python/
├── sql/
├── powerbi/
└── README.md
```

## Project Outcome

This project demonstrates practical skills in data cleaning, exploratory data analysis, SQL querying, business analysis, DAX calculations and interactive dashboard development.

It provides a data-driven view of customer churn patterns and potential opportunities for improving customer retention.
