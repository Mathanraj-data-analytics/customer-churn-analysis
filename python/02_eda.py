
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

file_path = project_folder / "data" / "processed" / "customer_churn_cleaned.csv"
df = pd.read_csv(file_path)

print("\n--- CUSTOMER CHURN ANALYSIS ---")

print("\nTotal Customers:", len(df))

print("\n--- CHURN DISTRIBUTION ---")
print(df["Churn"].value_counts())

print("\n--- CHURN PERCENTAGE ---")
print(df["Churn"].value_counts(normalize=True) * 100)

print("\n--- CUSTOMER GENDER ---")
print(df["gender"].value_counts())

print("\n--- CONTRACT TYPE ---")
print(df["Contract"].value_counts())

print("\n--- MONTHLY CHARGES ---")
print(df["MonthlyCharges"].describe())

print("\n--- CHURN BY CONTRACT TYPE ---")

contract_churn = pd.crosstab(
    df["Contract"],
    df["Churn"]
)

print(contract_churn)

print("\n--- CHURN RATE BY CONTRACT (%) ---")

contract_churn_rate = (
    pd.crosstab(
        df["Contract"],
        df["Churn"],
        normalize="index"
    ) * 100
)

print(contract_churn_rate.round(2))

print("\n--- CHURN BY TENURE GROUP ---")

df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=["0-12 Months", "13-24 Months", "25-48 Months", "49-72 Months"]
)

tenure_churn = pd.crosstab(
    df["TenureGroup"],
    df["Churn"],
    normalize="index"
) * 100

print(tenure_churn.round(2))

print("\n--- CHURN BY PAYMENT METHOD ---")

payment_churn = pd.crosstab(
    df["PaymentMethod"],
    df["Churn"],
    normalize="index"
) * 100

print(payment_churn.round(2))

print("\n--- CHURN BY INTERNET SERVICE ---")

internet_churn = pd.crosstab(
    df["InternetService"],
    df["Churn"],
    normalize="index"
) * 100

print(internet_churn.round(2))

print("\n--- MONTHLY CHARGES BY CHURN ---")

monthly_charges = df.groupby("Churn")["MonthlyCharges"].mean()

print(monthly_charges.round(2))

print("\n--- TENURE BY CHURN ---")

tenure_analysis = df.groupby("Churn")["tenure"].mean()

print(tenure_analysis.round(2))
