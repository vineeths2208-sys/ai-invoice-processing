
import joblib
import ollama
import pandas as pd


# Load the trained ML model
model = joblib.load(
    "models/invoice_error_model.pkl"
)


def analyze_invoice(
    quantity,
    unit_price,
    tax,
    actual_total
):
    # 1. Calculate expected total using Python
    expected_total = (quantity * unit_price) + tax

    # 2. Calculate difference
    difference = actual_total - expected_total

    # 3. Prepare ML model input
    input_data = pd.DataFrame(
        [[quantity, unit_price, tax, difference]],
        columns=[
            "quantity",
            "unit_price",
            "tax",
            "total_difference"
        ]
    )

    # 4. Predict invoice status
    predicted_status = model.predict(input_data)[0]

    # 5. Prepare LLM explanation
    prompt = f"""
You are an AI Invoice Assistant.

Explain this ML invoice validation result.

Quantity: {quantity}
Unit price: {unit_price}
Tax: {tax}
Expected total: {expected_total}
Actual total: {actual_total}
Difference: {difference}
ML predicted status: {predicted_status}

Rules:
- Use the supplied numerical values.
- Do not change the ML prediction.
- Do not invent the reason for a discrepancy.
- Explain the result in simple language.
- Recommend checking the invoice if a discrepancy exists.
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return {
        "expected_total": expected_total,
        "actual_total": actual_total,
        "difference": difference,
        "predicted_status": predicted_status,
        "explanation": response["message"]["content"]
    }


if __name__ == "__main__":

    result = analyze_invoice(
        quantity=10,
        unit_price=500,
        tax=500,
        actual_total=5700
    )

    print("\nAI + ML INVOICE ANALYSIS")
    print("------------------------")

    print("Expected Total:", result["expected_total"])
    print("Actual Total:", result["actual_total"])
    print("Difference:", result["difference"])
    print("ML Predicted Status:", result["predicted_status"])

    print("\nLLM EXPLANATION:")
    print(result["explanation"])

