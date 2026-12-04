import pandas as pd

# Load invoice dataset
df = pd.read_csv("data/raw/invoices.csv")

print("INVOICE DATA")
print(df)

print("\nDATA INFORMATION")
print(df.info())
print("\nMISSING VALUES")

print(df.isnull().sum())
print("\nDUPLICATE INVOICES")

duplicates = df[df.duplicated(
    subset=["vendor", "invoice_number"],
    keep=False
)]

print(duplicates)
print("\nTOTAL VALIDATION")

df["expected_total"] = (
    df["quantity"] * df["unit_price"] + df["tax"]
)

df["total_status"] = df.apply(
    lambda row: "Valid"
    if abs(row["total"] - row["expected_total"]) < 0.01
    else "Invalid",
    axis=1
)

print(df[[
    "invoice_number",
    "total",
    "expected_total",
    "total_status"
]])
df.to_csv(
    "data/processed/processed_invoices.csv",
    index=False
)
print("\nProcessed invoice data saved successfully!")