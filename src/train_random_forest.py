import pandas as pd
import numpy as np
import joblib

from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    classification_report,
    confusion_matrix
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data/processed"
MODEL_DIR = PROJECT_ROOT / "models"

TRAIN_FILE = DATA_DIR / "train_leaf_dataset.csv"
TEST_FILE = DATA_DIR / "test_leaf_dataset.csv"


def main():

    print("Loading training and testing datasets...")

    train_data = pd.read_csv(TRAIN_FILE)
    test_data = pd.read_csv(TEST_FILE)

    # Select only spectral wavelength columns
    band_columns = [
        col for col in train_data.columns
        if col.startswith("Band_")
    ]

    X_train = train_data[band_columns]
    y_train = train_data["Disease_Label"]

    X_test = test_data[band_columns]
    y_test = test_data["Disease_Label"]

    print("\nTraining samples:", len(X_train))
    print("Testing samples:", len(X_test))
    print("Spectral features:", len(band_columns))

    # Build Random Forest model
    print("\nTraining Random Forest classifier...")

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=None,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    print("Training completed!")

    # Predictions
    predictions = model.predict(X_test)

    # Evaluation
    print("\n===== MODEL EVALUATION =====")

    print(
        "Accuracy:",
        round(accuracy_score(y_test, predictions), 4)
    )

    print(
        "Balanced Accuracy:",
        round(balanced_accuracy_score(y_test, predictions), 4)
    )

    print("\nClassification Report:")

    print(
        classification_report(
            y_test,
            predictions,
            target_names=["Non-infected", "Infected"],
            zero_division=0
        )
    )

    print("Confusion Matrix:")
    print(confusion_matrix(y_test, predictions))

    # Save trained model
    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    model_path = MODEL_DIR / "random_forest_model.pkl"

    joblib.dump(model, model_path)

    print("\nModel saved:", model_path)

    # Save feature importance
    importance = pd.DataFrame({
        "Wavelength": band_columns,
        "Importance": model.feature_importances_
    })

    importance = importance.sort_values(
        by="Importance",
        ascending=False
    )

    importance.to_csv(
        DATA_DIR / "random_forest_feature_importance.csv",
        index=False
    )

    print("\nTop 10 important wavelengths:")
    print(importance.head(10).to_string(index=False))


if __name__ == "__main__":
    main()