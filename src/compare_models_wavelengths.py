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
DATA_DIR = PROJECT_ROOT / "data/processed"

DATA_FILE = DATA_DIR / "leaf_level_dataset.csv"

QUALITY_FLAGGED_BANDS = [
    0, 74, 87, 90, 92, 104, 121, 125, 254, 255
]


def create_models():

    return {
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


def main():

    print("Loading leaf-level dataset...")

    df = pd.read_csv(DATA_FILE)

    band_columns = [
        col for col in df.columns
        if col.startswith("Band_")
    ]

    excluded_prefixes = [
        f"Band_{band + 1}_"
        for band in QUALITY_FLAGGED_BANDS
    ]

    reliable_columns = [
        col for col in band_columns
        if not any(
            col.startswith(prefix)
            for prefix in excluded_prefixes
        )
    ]

    y = df["Disease_Label"]
    groups = df["Pot_ID"]

    datasets = {
        "All 256 Wavelengths": df[band_columns],
        "Reliable 246 Wavelengths": df[reliable_columns]
    }

    print("\nDataset summary:")
    print("Leaves:", len(df))
    print("Pots:", groups.nunique())
    print("All wavelengths:", len(band_columns))
    print("Reliable wavelengths:", len(reliable_columns))

    cv = StratifiedGroupKFold(
        n_splits=5,
        shuffle=True,
        random_state=42
    )

    all_results = []

    for dataset_name, X in datasets.items():

        print(f"\n========== {dataset_name} ==========")

        for fold, (train_idx, test_idx) in enumerate(
            cv.split(X, y, groups), start=1
        ):

            X_train = X.iloc[train_idx]
            X_test = X.iloc[test_idx]

            y_train = y.iloc[train_idx]
            y_test = y.iloc[test_idx]

            train_pots = set(groups.iloc[train_idx])
            test_pots = set(groups.iloc[test_idx])

            if not train_pots.isdisjoint(test_pots):
                raise ValueError("Pot leakage detected!")

            models = create_models()

            for model_name, model in models.items():

                model.fit(X_train, y_train)

                predictions = model.predict(X_test)

                accuracy = accuracy_score(
                    y_test, predictions
                )

                balanced_accuracy = balanced_accuracy_score(
                    y_test, predictions
                )

                f1 = f1_score(
                    y_test, predictions,
                    zero_division=0
                )

                all_results.append({
                    "Dataset": dataset_name,
                    "Model": model_name,
                    "Fold": fold,
                    "Accuracy": accuracy,
                    "Balanced_Accuracy": balanced_accuracy,
                    "F1_Score": f1,
                    "Training_Pots": len(train_pots),
                    "Testing_Pots": len(test_pots),
                    "Pot_Overlap": 0
                })

                print(
                    f"Fold {fold} | {model_name} | "
                    f"Accuracy: {accuracy:.4f} | "
                    f"Balanced Accuracy: {balanced_accuracy:.4f} | "
                    f"F1: {f1:.4f}"
                )

    results_df = pd.DataFrame(all_results)

    results_df.to_csv(
        DATA_DIR / "model_wavelength_comparison_results.csv",
        index=False
    )

    summary = results_df.groupby(
        ["Dataset", "Model"]
    )[
        ["Accuracy", "Balanced_Accuracy", "F1_Score"]
    ].agg(["mean", "std"])

    summary.to_csv(
        DATA_DIR / "model_wavelength_comparison_summary.csv"
    )

    print("\n========== FINAL SUMMARY ==========")
    print(summary.round(4))

    print("\nBoth result files saved successfully!")


if __name__ == "__main__":
    main()