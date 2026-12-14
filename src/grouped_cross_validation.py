import pandas as pd

from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    f1_score,
    classification_report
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

    cv = StratifiedGroupKFold(
        n_splits=5,
        shuffle=True,
        random_state=42
    )

    results = []

    print("\nStarting 5-fold grouped cross-validation...")

    for fold, (train_idx, test_idx) in enumerate(
        cv.split(X, y, groups), start=1
    ):

        X_train = X.iloc[train_idx]
        X_test = X.iloc[test_idx]

        y_train = y.iloc[train_idx]
        y_test = y.iloc[test_idx]

        train_pots = set(groups.iloc[train_idx])
        test_pots = set(groups.iloc[test_idx])

        overlap = train_pots.intersection(test_pots)

        if overlap:
            raise ValueError("Data leakage detected!")

        model = RandomForestClassifier(
            n_estimators=200,
            class_weight="balanced",
            random_state=42,
            n_jobs=-1
        )

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)

        accuracy = accuracy_score(y_test, predictions)
        balanced_accuracy = balanced_accuracy_score(
            y_test, predictions
        )
        f1 = f1_score(y_test, predictions)

        results.append({
            "Fold": fold,
            "Training_Leaves": len(train_idx),
            "Testing_Leaves": len(test_idx),
            "Training_Pots": len(train_pots),
            "Testing_Pots": len(test_pots),
            "Accuracy": accuracy,
            "Balanced_Accuracy": balanced_accuracy,
            "F1_Score": f1,
            "Overlapping_Pots": len(overlap)
        })

        print(f"\nFold {fold}")
        print("Training leaves:", len(train_idx))
        print("Testing leaves:", len(test_idx))
        print("Training pots:", len(train_pots))
        print("Testing pots:", len(test_pots))
        print("Accuracy:", round(accuracy, 4))
        print("Balanced accuracy:", round(balanced_accuracy, 4))
        print("F1-score:", round(f1, 4))
        print("Overlapping pots:", len(overlap))

    results_df = pd.DataFrame(results)

    results_df.to_csv(
        OUTPUT_DIR / "grouped_cv_results.csv",
        index=False
    )

    print("\n===== CROSS-VALIDATION SUMMARY =====")

    print(results_df.to_string(index=False))

    print("\nMean Accuracy:",
          round(results_df["Accuracy"].mean(), 4))

    print("Mean Balanced Accuracy:",
          round(results_df["Balanced_Accuracy"].mean(), 4))

    print("Mean F1-score:",
          round(results_df["F1_Score"].mean(), 4))

    print("\nResults saved to grouped_cv_results.csv")


if __name__ == "__main__":
    main()