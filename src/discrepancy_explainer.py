
import ollama


def explain_discrepancy(
    quantity,
    unit_price,
    tax,
    actual_total,
    status
):
    expected_total = (quantity * unit_price) + tax
    difference = actual_total - expected_total

    prompt = f"""
You are an AI Invoice Financial Analyst.

Analyze the following invoice validation result.

Quantity: {quantity}
Unit price: {unit_price}
Tax: {tax}
Actual invoice total: {actual_total}
Expected total: {expected_total}
Difference: {difference}
Validation status: {status}

Explain:
1. Whether the invoice calculation is correct.
2. Why the invoice received this validation status.
3. What action should be taken.

Rules:
- Use the supplied numbers.
- Do not invent invoice information.
- Explain in simple language.
- Clearly distinguish calculation differences from missing information.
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

    return response["message"]["content"]


if __name__ == "__main__":

    result = explain_discrepancy(
        quantity=10,
        unit_price=500,
        tax=500,
        actual_total=5700,
        status="Needs Review"
    )

    print("\nFINANCIAL DISCREPANCY EXPLANATION")
    print("--------------------------------")
    print(result)

