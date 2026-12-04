import pandas as pd
import joblib

# Load trained ML model
model = joblib.load("models/invoice_error_model.pkl")

# Load processed invoices
df = pd.read_csv("data/processed/processed_invoices.csv")

# Rule-based validation
df["expected_total"] = (
    df["quantity"] * df["unit_price"] + df["tax"]
)

df["total_difference"] = (
    df["total"] - df["expected_total"]
).abs()

df["duplicate"] = df.duplicated(
    subset=["vendor", "invoice_number"],
    keep=False
)

df["missing_invoice_number"] = (
    df["invoice_number"].isna()
)

# ML prediction
features = df[
    ["quantity", "unit_price", "tax", "total_difference"]
]

df["ml_prediction"] = model.predict(features)

# Final decision
def analyze_invoice(row):

    if row["missing_invoice_number"]:
        return "Needs Review - Missing Invoice Number"

    if row["duplicate"]:
        return "Needs Review - Duplicate Invoice"

    if row["total_status"] == "Invalid":
        return "Needs Review - Incorrect Total"

    if row["ml_prediction"] == 1:
        return "Needs Review - ML Flag"

    return "Valid"

df["final_status"] = df.apply(
    analyze_invoice,
    axis=1
)

print("\nFINAL INVOICE ANALYSIS")
print("----------------------")

print(df[[
    "invoice_number",
    "total",
    "final_status"
]])

# Save final results
df.to_csv(
    "outputs/final_invoice_report.csv",
    index=False
)

print("\nFinal invoice report saved successfully!")

