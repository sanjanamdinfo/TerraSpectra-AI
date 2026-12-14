import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data/processed"
OUTPUT_DIR = PROJECT_ROOT / "docs/images"

RF_FILE = DATA_DIR / "random_forest_feature_importance.csv"
SHAP_FILE = DATA_DIR / "shap_wavelength_importance.csv"


def main():

    print("Loading wavelength importance results...")

    rf = pd.read_csv(RF_FILE)
    shap = pd.read_csv(SHAP_FILE)

    combined = rf.merge(
        shap,
        on="Wavelength",
        how="inner"
    )

    # Flag wavelengths identified in earlier quality checks.
    # These are band numbers from the original zero-based QC report.
    # The corresponding one-based CSV band number is band + 1.
    quality_flagged_bands = [0, 74, 87, 90, 92, 104, 121, 125, 254, 255]

    flagged_names = {
        f"Band_{band + 1}_"
        for band in quality_flagged_bands
    }

    combined["Quality_Flag"] = combined["Wavelength"].apply(
        lambda name: any(
            name.startswith(prefix) for prefix in flagged_names
        )
    )

    combined = combined.sort_values(
        "Mean_Absolute_SHAP",
        ascending=False
    )

    combined.to_csv(
        DATA_DIR / "wavelength_reliability_report.csv",
        index=False
    )

    print("\n===== TOP 20 WAVELENGTHS =====")
    print(combined.head(20).to_string(index=False))

    print("\n===== QUALITY-FLAGGED IMPORTANT WAVELENGTHS =====")

    flagged = combined[combined["Quality_Flag"]]

    if flagged.empty:
        print("No flagged wavelengths in the ranking.")
    else:
        print(flagged.head(20).to_string(index=False))

    print("\nTotal wavelengths:", len(combined))
    print("Flagged wavelengths:", len(flagged))

    print("\nSaved:")
    print(DATA_DIR / "wavelength_reliability_report.csv")


if __name__ == "__main__":
    main()