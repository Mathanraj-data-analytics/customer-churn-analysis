import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "data" / "raw" / "Telco-Customer-Churn.csv"

df = pd.read_csv(file_path)

print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- FIRST FIVE ROWS ---")
print(df.head())

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())


print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

print("\n--- DATASET INFO ---")
df.info()


print("\n--- TOTAL CHARGES INVESTIGATION ---")

print("Data type:", df["TotalCharges"].dtype)

print("Blank values:", (df["TotalCharges"].str.strip() == "").sum())

print("Sample values:")
print(df["TotalCharges"].head(10).tolist())

df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"].str.strip(),
    errors="coerce"
)

print("\n--- AFTER CONVERSION ---")
print("TotalCharges data type:", df["TotalCharges"].dtype)
print("Missing TotalCharges:", df["TotalCharges"].isnull().sum())

print("\n--- AFFECTED CUSTOMER RECORDS ---")
print(df[df["TotalCharges"].isnull()][
    ["customerID", "tenure", "MonthlyCharges", "TotalCharges", "Churn"]
])

df["TotalCharges"] = df["TotalCharges"].fillna(0)

print("\n--- FINAL DATA QUALITY CHECK ---")
print("Dataset shape:", df.shape)
print("TotalCharges data type:", df["TotalCharges"].dtype)
print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())
print("Zero TotalCharges:", (df["TotalCharges"] == 0).sum())

output_path = project_folder / "data" / "processed" / "customer_churn_cleaned.csv"

output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("\n--- CLEANED DATASET SAVED ---")
print("File location:", output_path)
print("Final rows:", len(df))
print("Final columns:", len(df.columns))
