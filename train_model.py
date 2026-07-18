import os

import joblib
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import ConfusionMatrixDisplay


os.makedirs("models", exist_ok=True)
os.makedirs("outputs", exist_ok=True)


df = pd.read_csv("machine_sensor_data.csv")


X = df[
    [
        "temperature",
        "motor_current",
        "voltage",
        "vibration",
        "rpm",
        "oil_pressure"
    ]
]

y = df["failure"]


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)


models = {
    "Logistic Regression": Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression())
    ]),

    "Decision Tree": DecisionTreeClassifier(
        max_depth=3,
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        max_depth=4,
        random_state=42
    )
}


best_model = None
best_model_name = None
best_accuracy = 0


for model_name, model in models.items():
    print("\n" + "=" * 70)
    print(model_name)
    print("=" * 70)

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(
        y_test,
        predictions
    )

    print("Accuracy:")
    print(accuracy)

    print("\nClassification Report:")
    print(
        classification_report(
            y_test,
            predictions,
            zero_division=0
        )
    )

    ConfusionMatrixDisplay.from_predictions(
        y_test,
        predictions
    )

    plt.title(f"{model_name} Confusion Matrix")

    file_name = (
        model_name
        .lower()
        .replace(" ", "_")
        + "_confusion_matrix.png"
    )

    file_path = os.path.join(
        "outputs",
        file_name
    )

    plt.savefig(
        file_path,
        bbox_inches="tight"
    )

    plt.close()

    print("Confusion matrix saved:")
    print(file_path)

    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = model
        best_model_name = model_name


model_path = os.path.join(
    "models",
    "predictive_maintenance_model.pkl"
)

joblib.dump(
    best_model,
    model_path
)


print("\n" + "=" * 70)
print("Best Model")
print("=" * 70)

print("Model:")
print(best_model_name)

print("\nAccuracy:")
print(best_accuracy)

print("\nModel saved:")
print(model_path)