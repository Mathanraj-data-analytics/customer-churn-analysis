
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

file_path = project_folder / "data" / "processed" / "customer_churn_cleaned.csv"
df = pd.read_csv(file_path)

sns.set_theme(style="whitegrid")
output_folder = project_folder / "reports" / "visualizations"

print("Dataset loaded successfully!")
print("Total customers:", len(df))


churn_counts = df["Churn"].value_counts()

plt.figure(figsize=(7, 5))

ax = sns.barplot(
    x=churn_counts.index,
    y=churn_counts.values
)

ax.bar_label(ax.containers[0], fmt="%.0f", padding=5)

plt.title("Customer Churn Distribution")
plt.xlabel("Customer Status")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig(output_folder / "01_churn_distribution.png", bbox_inches="tight")
plt.show()

churn_counts = df["Churn"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    churn_counts.values,
    labels=churn_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Customer Churn Percentage")
plt.savefig(output_folder / "02_churn_percentage.png", bbox_inches="tight")
plt.show()


plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x="MonthlyCharges",
    bins=30,
    kde=True
)

plt.title("Monthly Charges Distribution")
plt.xlabel("Monthly Charges ($)")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig(output_folder / "03_monthly_charges_distribution.png", bbox_inches="tight")
plt.show()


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

tenure_churn = tenure_churn.reset_index()


plt.figure(figsize=(9, 5))

ax = sns.barplot(
    data=tenure_churn,
    x="TenureGroup",
    y="Yes"
)

ax.bar_label(ax.containers[0], fmt="%.2f%%", padding=5)

plt.title("Churn Rate by Customer Tenure")
plt.xlabel("Customer Tenure")
plt.ylabel("Churn Rate (%)")

plt.tight_layout()
plt.savefig(output_folder / "04_churn_by_tenure.png", bbox_inches="tight")
plt.show()


contract_churn = pd.crosstab(
    df["Contract"],
    df["Churn"],
    normalize="index"
) * 100

contract_churn = contract_churn.reset_index()

plt.figure(figsize=(8, 5))

ax = sns.barplot(
    data=contract_churn,
    x="Contract",
    y="Yes"
)

ax.bar_label(ax.containers[0], fmt="%.2f%%", padding=5)

plt.title("Churn Rate by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Churn Rate (%)")

plt.tight_layout()
plt.savefig(output_folder / "05_churn_by_contract.png", bbox_inches="tight")
plt.show()


payment_churn = pd.crosstab(
    df["PaymentMethod"],
    df["Churn"],
    normalize="index"
) * 100

payment_churn = payment_churn.reset_index()

plt.figure(figsize=(10, 5))

ax = sns.barplot(
    data=payment_churn,
    x="PaymentMethod",
    y="Yes"
)

ax.bar_label(ax.containers[0], fmt="%.2f%%", padding=5)

plt.title("Churn Rate by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=15)

plt.tight_layout()
plt.savefig(output_folder / "06_churn_by_payment_method.png", bbox_inches="tight")
plt.show()


internet_churn = pd.crosstab(
    df["InternetService"],
    df["Churn"],
    normalize="index"
) * 100

internet_churn = internet_churn.reset_index()

plt.figure(figsize=(8, 5))

ax = sns.barplot(
    data=internet_churn,
    x="InternetService",
    y="Yes"
)

ax.bar_label(ax.containers[0], fmt="%.2f%%", padding=5)

plt.title("Churn Rate by Internet Service")
plt.xlabel("Internet Service")
plt.ylabel("Churn Rate (%)")

plt.tight_layout()
plt.savefig(output_folder / "07_churn_by_internet_service.png", bbox_inches="tight")
plt.show()
