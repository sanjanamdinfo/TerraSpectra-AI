import pandas as pd
import numpy as np

from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    f1_score
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data/processed"

DATA_FILE = DATA_DIR / "leaf_level_dataset.csv"

QUALITY_FLAGGED_BANDS = [
    0, 74, 87, 90, 92, 104, 121, 125, 254, 255
]


def evaluate_model(X, y, groups, model_name):

    cv = StratifiedGroupKFold(
        n_splits=5,
        shuffle=True,
        random_state=42
    )

    results = []

    print(f"\n===== {model_name} =====")

    for fold, (train_idx, test_idx) in enumerate(
        cv.split(X, y, groups), start=1
    ):

        X_train = X.iloc[train_idx]
        X_test = X.iloc[test_idx]

        y_train = y.iloc[train_idx]
        y_test = y.iloc[test_idx]

        train_groups = set(groups.iloc[train_idx])
        test_groups = set(groups.iloc[test_idx])

        assert train_groups.isdisjoint(test_groups)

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
        f1 = f1_score(
            y_test, predictions, zero_division=0
        )

        results.append({
            "Model": model_name,
            "Fold": fold,
            "Accuracy": accuracy,
            "Balanced_Accuracy": balanced_accuracy,
            "F1_Score": f1,
            "Train_Pots": len(train_groups),
            "Test_Pots": len(test_groups)
        })

        print(
            f"Fold {fold}: "
            f"Accuracy={accuracy:.4f}, "
            f"Balanced Accuracy={balanced_accuracy:.4f}, "
            f"F1={f1:.4f}, "
            f"Pot Overlap=0"
        )

    return results


def main():

    print("Loading leaf-level dataset...")

    df = pd.read_csv(DATA_FILE)

    band_columns = [
        col for col in df.columns
        if col.startswith("Band_")
    ]

    y = df["Disease_Label"]
    groups = df["Pot_ID"]

    # Model 1: All 256 wavelengths
    X_all = df[band_columns]

    # Model 2: Exclude quality-flagged wavelengths
    excluded_columns = [
        f"Band_{band + 1}_"
        for band in QUALITY_FLAGGED_BANDS
    ]

    reliable_columns = [
        col for col in band_columns
        if not any(
            col.startswith(prefix)
            for prefix in excluded_columns
        )
    ]

    X_reliable = df[reliable_columns]

    print("\nDataset summary:")
    print("Total leaves:", len(df))
    print("Total pots:", groups.nunique())
    print("All wavelengths:", len(band_columns))
    print("Reliable wavelengths:", len(reliable_columns))
    print("Excluded wavelengths:", len(band_columns) - len(reliable_columns))

    all_results = []

    all_results.extend(
        evaluate_model(
            X_all, y, groups,
            "All 256 Wavelengths"
        )
    )

    all_results.extend(
        evaluate_model(
            X_reliable, y, groups,
            "Quality-Filtered Wavelengths"
        )
    )

    results_df = pd.DataFrame(all_results)

    output_file = DATA_DIR / "wavelength_reliability_cv_results.csv"

    results_df.to_csv(output_file, index=False)

    print("\n===== FINAL COMPARISON =====")

    summary = results_df.groupby("Model")[
        ["Accuracy", "Balanced_Accuracy", "F1_Score"]
    ].agg(["mean", "std"])

    print(summary.round(4))

    print("\nSaved results to:")
    print(output_file)


if __name__ == "__main__":
    main()