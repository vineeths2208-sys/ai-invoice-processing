import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# 1. Load training data
df = pd.read_csv("data/processed/training_invoices.csv")

# 2. Separate input features and target
X = df[
    [
        "quantity",
        "unit_price",
        "tax",
        "total_difference"
    ]
]

y = df["invoice_status"]

# 3. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# 4. Train Logistic Regression
lr_model = LogisticRegression(max_iter=1000)
lr_model.fit(X_train, y_train)

lr_predictions = lr_model.predict(X_test)

lr_accuracy = accuracy_score(
    y_test,
    lr_predictions
)

# 5. Train Random Forest
rf_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

rf_model.fit(X_train, y_train)

rf_predictions = rf_model.predict(X_test)

rf_accuracy = accuracy_score(
    y_test,
    rf_predictions
)

# 6. Compare models
print("\nMODEL COMPARISON")
print("----------------")

print("Logistic Regression:", lr_accuracy)
print("Random Forest:", rf_accuracy)

# 7. Select model
if rf_accuracy >= lr_accuracy:
    best_model = rf_model
    model_name = "Random Forest"
    predictions = rf_predictions
else:
    best_model = lr_model
    model_name = "Logistic Regression"
    predictions = lr_predictions

print("\nSELECTED MODEL:", model_name)

# 8. Evaluation
print("\nCONFUSION MATRIX")
print(confusion_matrix(y_test, predictions))

print("\nCLASSIFICATION REPORT")
print(classification_report(
    y_test,
    predictions,
    zero_division=0
))

# 9. Save model
joblib.dump(
    best_model,
    "models/invoice_error_model.pkl"
)

print("\nModel saved successfully!")