# Customer Churn Analysis

## Project Overview
This project analyzes customer churn behavior using the IBM Telco Customer Churn dataset. The objective is to identify customer segments with higher churn rates and understand the patterns associated with customer retention.

## Dataset
- Total Records: 7,043 customers
- Total Columns: 21
- Target Variable: Churn
- Churned Customers: 1,869
- Retained Customers: 5,174
- Overall Churn Rate: 26.54%

## Tools & Technologies
- Python – Data Cleaning and Exploratory Data Analysis
- Pandas & NumPy – Data Processing
- Matplotlib – Data Visualization
- MySQL – Data Analysis
- Power BI – Interactive Dashboard
- DAX – KPI Measures
- Git & GitHub – Version Control

## Project Workflow
1. Dataset inspection and data cleaning using Python.
2. Exploratory Data Analysis (EDA).
3. Data storage and analysis using MySQL.
4. Visualization using Python and Matplotlib.
5. Interactive dashboard development using Power BI.
6. Business insights and recommendations.

## Key Findings
- Overall customer churn rate is 26.54%.
- Month-to-month contract customers have a churn rate of 42.71%.
- Customers with 0–12 months of tenure have a churn rate of 47.44%.
- Electronic check users have a churn rate of 45.29%.
- Fiber optic customers have a churn rate of 41.89%.
- Average monthly charges are $74.44 for churned customers and $61.27 for retained customers.

## Business Recommendations
- Improve onboarding and engagement for new customers.
- Review retention strategies for month-to-month contracts.
- Investigate electronic check payment experience.
- Review fiber optic service and pricing.
- Identify high-risk customers early and provide retention support.

## Power BI Dashboard
The dashboard includes:
- Total Customers
- Churned Customers
- Retained Customers
- Churn Rate
- Average Monthly Charges
- Average Tenure
- Customer churn analysis by contract, payment method, internet service, and tenure.

## Project Structure
```text
Customer Churn Analysis/
├── data/
│   ├── raw/
│   └── processed/
├── python/
├── sql/
├── powerbi/
├── reports/
│   ├── visualizations/
│   └── eda_findings.md
└── README.md
```

## Conclusion
This project helped identify customer segments associated with higher churn rates and provided actionable recommendations to support customer retention.

**Note:** The findings represent associations in the dataset and do not establish causation.

## Author
Mathanraj K  
BE Computer Science and Engineering | 2026 Graduate

GitHub: https://github.com/Mathanraj-data-analytics

## Dashboard Preview

### Page 1 – Customer Churn Dashboard
![Customer Churn Dashboard](reports/visualizations/PowerBI_Dashboard_Page1.png)

### Page 2 – Business Insights
![Business Insights](reports/visualizations/PowerBI_Dashboard_Page2.png)
