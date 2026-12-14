import pandas as pd
from pathlib import Path
import re

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent

METADATA_FILE = PROJECT_ROOT / "data/processed/SWIR_cleaned.csv"
INPUT_DIR = PROJECT_ROOT / "data/processed/multi_leaf_spectra"
OUTPUT_DIR = PROJECT_ROOT / "data/processed"
OUTPUT_FILE = OUTPUT_DIR / "SWIR_labelled_spectral_dataset.csv"


def main():

    print("Loading SWIR metadata...")

    metadata = pd.read_csv(METADATA_FILE)

    metadata["Pot"] = metadata["Pot"].astype(int)

    # Create pot-to-treatment mapping
    treatment_map = dict(
        zip(metadata["Pot"], metadata["Treatment"])
    )

    all_data = []

    files = sorted(INPUT_DIR.glob("*_spectral_data.csv"))

    print("Spectral files found:", len(files))

    for file in files:

        # Extract pot number from filename
        match = re.match(r"(\d+)_([DG])_leaf(\d+)_spectral_data\.csv", file.name)

        if not match:
            print("Skipped invalid filename:", file.name)
            continue

        pot = int(match.group(1))
        side = match.group(2)
        leaf = int(match.group(3))

        if pot not in treatment_map:
            print("Missing treatment for pot:", pot)
            continue

        treatment = treatment_map[pot]

        df = pd.read_csv(file)

        # Add identification and disease labels
        extra_columns = pd.DataFrame({
            "Pot": [pot] * len(df),
            "Side": [side] * len(df),
            "Leaf": [leaf] * len(df),
            "Treatment": [treatment] * len(df),
            "Disease_Label": [1 if treatment == "Infected" else 0] * len(df)
        }, index=df.index)

        df = pd.concat([df, extra_columns], axis=1)

        all_data.append(df)
    if not all_data:
        raise ValueError("No valid spectral files found.")

    # Combine all leaf spectra
    combined = pd.concat(all_data, ignore_index=True)

    # Save combined dataset
    combined.to_csv(OUTPUT_FILE, index=False)

    print("\n===== DATASET SUMMARY =====")

    print("Total pixels:", len(combined))
    print("Total columns:", len(combined.columns))

    print("\nTreatment distribution:")
    print(combined["Treatment"].value_counts())

    print("\nPot distribution:")
    print(combined.groupby("Treatment")["Pot"].nunique())

    print("\nMissing values:", combined.isna().sum().sum())

    print("\nSaved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()