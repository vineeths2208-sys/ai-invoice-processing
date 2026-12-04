from fastapi import FastAPI
import pandas as pd
import joblib

app = FastAPI(
    title="AI Invoice Processing API"
)

model = joblib.load("models/invoice_error_model.pkl")


@app.post("/analyze")
def analyze_invoices(invoices: list[dict]):

    df = pd.DataFrame(invoices)

    required_columns = [
        "vendor",
        "invoice_number",
        "date",
        "quantity",
        "unit_price",
        "tax",
        "total"
    ]

    if not all(col in df.columns for col in required_columns):
        return {"error": "Missing required invoice columns"}

    numeric_columns = [
        "quantity",
        "unit_price",
        "tax",
        "total"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    if df[numeric_columns].isna().any().any():
        return {"error": "Invalid or missing numeric invoice values"}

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
        df["invoice_number"].isna() |
        df["invoice_number"].astype(str).str.strip().eq("")
    )

    features = df[
        ["quantity", "unit_price", "tax", "total_difference"]
    ]

    df["ml_prediction"] = model.predict(features)

    def final_decision(row):

        if row["missing_invoice_number"]:
            return "Needs Review - Missing Invoice Number"

        if row["duplicate"]:
            return "Needs Review - Duplicate Invoice"

        if row["total_difference"] > 0.01:
            return "Needs Review - Incorrect Total"

        if row["ml_prediction"] == 1:
            return "Needs Review - ML Flag"

        return "Valid"

    df["final_status"] = df.apply(
        final_decision,
        axis=1
    )

    df = df.replace({float("nan"): None})

    return {
        "total_invoices": len(df),
        "results": df.to_dict(orient="records")
    }


@app.get("/")
def home():
    return {
        "message": "AI Invoice Processing API is running"
    }