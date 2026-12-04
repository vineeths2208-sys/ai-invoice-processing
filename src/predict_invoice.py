import joblib
import pandas as pd

# Load trained model
model = joblib.load("models/invoice_error_model.pkl")

# Multiple invoices
invoices = pd.DataFrame([
    {
        "quantity": 2,
        "unit_price": 1000,
        "tax": 360,
        "total_difference": 0
    },
    {
        "quantity": 3,
        "unit_price": 500,
        "tax": 270,
        "total_difference": 300
    },
    {
        "quantity": 1,
        "unit_price": 500,
        "tax": 90,
        "total_difference": 100
    },
    {
        "quantity": 4,
        "unit_price": 200,
        "tax": 144,
        "total_difference": 0
    }
])

# Predict all invoices
predictions = model.predict(invoices)

# Add predictions to dataset
invoices["prediction"] = predictions

# Convert prediction into readable status
invoices["status"] = invoices["prediction"].map({
    0: "Valid",
    1: "Needs Review"
})

print("\nBATCH INVOICE PREDICTIONS")
print("------------------------")

print(invoices)