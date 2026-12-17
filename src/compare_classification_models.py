import pandas as pd

from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    f1_score
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_ROOT / "data/processed/leaf_level_dataset.csv"
OUTPUT_DIR = PROJECT_ROOT / "data/processed"


def main():

    print("Loading leaf-level dataset...")

    data = pd.read_csv(DATA_FILE)

    band_columns = [
        col for col in data.columns
        if col.startswith("Band_")
    ]

    X = data[band_columns]
    y = data["Disease_Label"]
    groups = data["Pot_ID"]

    print("Total leaves:", len(data))
    print("Unique pots:", groups.nunique())
    print("Spectral features:", len(band_columns))

    models = {
        "Random Forest": RandomForestClassifier(
            n_estimators=200,
            class_weight="balanced",
            random_state=42,
            n_jobs=-1
        ),

        "SVM": Pipeline([
            ("scaler", StandardScaler()),
            ("classifier", SVC(
                kernel="rbf",
                class_weight="balanced"
            ))
        ]),

        "Logistic Regression": Pipeline([
            ("scaler", StandardScaler()),
            ("classifier", LogisticRegression(
                class_weight="balanced",
                max_iter=3000,
                random_state=42
            ))
        ])
    }

    cv = StratifiedGroupKFold(
        n_splits=5,
        shuffle=True,
        random_state=42
    )

    results = []

    print("\nStarting model comparison...")

    for fold, (train_idx, test_idx) in enumerate(
        cv.split(X, y, groups), start=1
    ):

        X_train = X.iloc[train_idx]
        X_test = X.iloc[test_idx]

        y_train = y.iloc[train_idx]
        y_test = y.iloc[test_idx]

        train_pots = set(groups.iloc[train_idx])
        test_pots = set(groups.iloc[test_idx])

        if train_pots.intersection(test_pots):
            raise ValueError("Data leakage detected!")

        print(f"\n========== FOLD {fold} ==========")

        for model_name, model in models.items():

            model.fit(X_train, y_train)

            predictions = model.predict(X_test)

            accuracy = accuracy_score(y_test, predictions)
            balanced_accuracy = balanced_accuracy_score(
                y_test, predictions
            )
            f1 = f1_score(
                y_test, predictions, zero_division=0
            )

            results.append({
                "Model": model_name,
                "Fold": fold,
                "Accuracy": accuracy,
                "Balanced_Accuracy": balanced_accuracy,
                "F1_Score": f1,
                "Training_Pots": len(train_pots),
                "Testing_Pots": len(test_pots),
                "Overlapping_Pots": 0
            })

            print("\nModel:", model_name)
            print("Accuracy:", round(accuracy, 4))
            print("Balanced accuracy:", round(balanced_accuracy, 4))
            print("F1-score:", round(f1, 4))

    results_df = pd.DataFrame(results)

    results_df.to_csv(
        OUTPUT_DIR / "model_comparison_results.csv",
        index=False
    )

    summary = results_df.groupby("Model")[
        ["Accuracy", "Balanced_Accuracy", "F1_Score"]
    ].mean().reset_index()

    summary.to_csv(
        OUTPUT_DIR / "model_comparison_summary.csv",
        index=False
    )

    print("\n========== FINAL MODEL COMPARISON ==========")
    print(summary.round(4).to_string(index=False))

    print("\nResults saved successfully!")
    print("model_comparison_results.csv")
    print("model_comparison_summary.csv")


if __name__ == "__main__":
    main()