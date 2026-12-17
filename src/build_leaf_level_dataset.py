import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data/processed/SWIR_labelled_spectral_dataset.csv"
OUTPUT_FILE = PROJECT_ROOT / "data/processed/leaf_level_dataset.csv"

CHUNK_SIZE = 50000


def main():

    print("Loading labelled spectral dataset...")

    band_columns = [
        col for col in pd.read_csv(INPUT_FILE, nrows=0).columns
        if col.startswith("Band_")
    ]

    metadata_columns = [
        "Pot_ID", "Side", "Leaf_ID", "Treatment", "Disease_Label"
    ]

    use_columns = metadata_columns + band_columns

    partial_sums = []
    partial_counts = []
    metadata_parts = []

    reader = pd.read_csv(
        INPUT_FILE,
        usecols=use_columns,
        chunksize=CHUNK_SIZE
    )

    for number, chunk in enumerate(reader, start=1):

        print(f"Processing chunk {number}...")

        grouped = chunk.groupby("Leaf_ID")

        partial_sums.append(
            grouped[band_columns].sum()
        )

        partial_counts.append(
            grouped[band_columns].count()
        )

        metadata_parts.append(
            grouped[metadata_columns].first()
        )

    print("Combining leaf-level statistics...")

    sums = pd.concat(partial_sums).groupby(level=0).sum()
    counts = pd.concat(partial_counts).groupby(level=0).sum()

    metadata = pd.concat(metadata_parts)

    # Verify metadata consistency across chunks
    for column in metadata_columns:
        unique_counts = metadata.groupby(level=0)[column].nunique()

        if (unique_counts > 1).any():
            raise ValueError(
                f"Inconsistent metadata found in column: {column}"
            )

    metadata = metadata.groupby(level=0).first()

    averages = sums.div(counts)

    result = metadata.join(averages)

    result = result.reset_index()

    result.to_csv(OUTPUT_FILE, index=False)

    print("\n===== LEAF-LEVEL DATASET SUMMARY =====")
    print("Total leaves:", len(result))
    print("Total columns:", len(result.columns))
    print("\nTreatment distribution:")
    print(result["Treatment"].value_counts())
    print("\nDisease label distribution:")
    print(result["Disease_Label"].value_counts())
    print("\nMissing values:", result.isna().sum().sum())

    print("\nSaved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()