import pandas as pd

data = {
    "quantity": [
        1, 2, 3, 4, 5,
        1, 2, 3, 4, 5,
        2, 3, 1, 4, 5,
        1, 2, 3, 4, 5
    ],

    "unit_price": [
        500, 1000, 500, 200, 100,
        500, 1000, 500, 200, 100,
        1000, 500, 500, 200, 100,
        500, 1000, 500, 200, 100
    ],

    "tax": [
        90, 360, 270, 144, 90,
        90, 360, 270, 144, 90,
        360, 270, 90, 144, 90,
        90, 360, 270, 144, 90
    ],

    "total_difference": [
        0, 0, 0, 0, 0,
        100, 500, 200, 50, 100,
        0, 300, 100, 0, 200,
        0, 0, 0, 100, 0
    ],

    "invoice_status": [
        0, 0, 0, 0, 0,
        1, 1, 1, 1, 1,
        0, 1, 1, 0, 1,
        0, 0, 0, 1, 0
    ]
}

df = pd.DataFrame(data)

df.to_csv(
    "data/processed/training_invoices.csv",
    index=False
)

print(df)
print("\nTraining dataset created successfully!")