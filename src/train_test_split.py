import pandas as pd
from sklearn.model_selection import GroupShuffleSplit
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data/processed/leaf_level_dataset.csv"
OUTPUT_DIR = PROJECT_ROOT / "data/processed"

def main():

    print("Loading leaf-level dataset...")

    data = pd.read_csv(INPUT_FILE)

    X = data.drop(columns=["Treatment", "Disease_Label"])
    y = data["Disease_Label"]
    groups = data["Pot_ID"]

    splitter = GroupShuffleSplit(
        n_splits=1,
        test_size=0.20,
        random_state=42
    )

    train_indices, test_indices = next(
        splitter.split(X, y, groups)
    )

    train_data = data.iloc[train_indices].copy()
    test_data = data.iloc[test_indices].copy()

    train_data.to_csv(
        OUTPUT_DIR / "train_leaf_dataset.csv",
        index=False
    )

    test_data.to_csv(
        OUTPUT_DIR / "test_leaf_dataset.csv",
        index=False
    )

    print("\n===== POT-WISE SPLIT SUMMARY =====")

    print("Training leaves:", len(train_data))
    print("Testing leaves:", len(test_data))

    print("Training pots:", train_data["Pot_ID"].nunique())
    print("Testing pots:", test_data["Pot_ID"].nunique())

    overlap = set(train_data["Pot_ID"]) & set(test_data["Pot_ID"])

    print("Overlapping pots:", len(overlap))

    print("\nTraining treatment distribution:")
    print(train_data["Treatment"].value_counts())

    print("\nTesting treatment distribution:")
    print(test_data["Treatment"].value_counts())

    print("\nSaved training and testing datasets successfully.")


if __name__ == "__main__":
    main()