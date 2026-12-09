from pathlib import Path

import numpy as np
import pandas as pd


# ==========================================
# PATH CONFIGURATION
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "SWIR_leaf_spectral_data.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"

OUTPUT_FILE = OUTPUT_DIR / "SWIR_leaf_spectral_data_qc_reproduced.csv"

CORRECTION_LOG = OUTPUT_DIR / "SWIR_correction_log.csv"

QUALITY_REPORT = OUTPUT_DIR / "SWIR_preprocessing_quality_summary.csv"


# ==========================================
# INVALID VALUE CONFIGURATION
# ==========================================

INVALID_VALUES = [0, 65535, 16383]

METADATA_COLUMNS = ["Pixel_ID", "X", "Y"]


# ==========================================
# LOAD ORIGINAL SPECTRAL DATA
# ==========================================

def main():

    print("===== SWIR SPECTRAL PREPROCESSING =====")

    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    original_df = pd.read_csv(INPUT_FILE)

    print("Original dataset shape:", original_df.shape)

    spectral_columns = [
        column
        for column in original_df.columns
        if column not in METADATA_COLUMNS
    ]

    if not spectral_columns:
        raise ValueError("No spectral wavelength columns found.")

    spectra = original_df[spectral_columns].to_numpy(dtype=float)

    print("Number of pixels:", spectra.shape[0])
    print("Number of wavelength bands:", spectra.shape[1])


    # ==========================================
    # IDENTIFY INVALID MEASUREMENTS
    # ==========================================

    invalid_mask = np.isin(spectra, INVALID_VALUES)

    print("\n===== QUALITY ASSESSMENT =====")

    print("Total spectral measurements:", spectra.size)
    print("Zero measurements:", np.sum(spectra == 0))
    print("Saturated measurements:", np.sum(spectra == 65535))
    print("Ignore-value measurements:", np.sum(spectra == 16383))
    print("Total flagged measurements:", invalid_mask.sum())


    # ==========================================
    # CALCULATE WAVELENGTH-WISE MEDIANS
    # ==========================================

    valid_mask = (
        np.isfinite(spectra)
        & ~invalid_mask
    )

    valid_values = np.where(valid_mask, spectra, np.nan)

    wavelength_medians = np.nanmedian(
        valid_values,
        axis=0
    )

    if np.isnan(wavelength_medians).any():
        raise ValueError(
            "At least one wavelength has no valid measurements."
        )


    # ==========================================
    # CREATE SEPARATE CORRECTED DATASET
    # ==========================================

    corrected_spectra = spectra.copy()

    correction_rows = []

    pixel_ids = original_df["Pixel_ID"].to_numpy()
    x_coordinates = original_df["X"].to_numpy()
    y_coordinates = original_df["Y"].to_numpy()

    for pixel_index, band_index in np.argwhere(invalid_mask):

        original_value = spectra[pixel_index, band_index]

        replacement_value = wavelength_medians[band_index]

        corrected_spectra[pixel_index, band_index] = replacement_value

        correction_rows.append({
            "Pixel_ID": pixel_ids[pixel_index],
            "X": x_coordinates[pixel_index],
            "Y": y_coordinates[pixel_index],
            "Band_Index": band_index,
            "Wavelength": spectral_columns[band_index],
            "Original_Value": original_value,
            "Replacement_Value": replacement_value,
            "Correction_Method": "Wavelength-wise median"
        })


    # ==========================================
    # SAVE CORRECTED DATASET
    # ==========================================

    corrected_df = original_df.copy()

    corrected_df[spectral_columns] = corrected_spectra

    corrected_df.to_csv(OUTPUT_FILE, index=False)


    # ==========================================
    # SAVE CORRECTION LOG
    # ==========================================

    log_columns = [
        "Pixel_ID",
        "X",
        "Y",
        "Band_Index",
        "Wavelength",
        "Original_Value",
        "Replacement_Value",
        "Correction_Method"
    ]

    correction_df = pd.DataFrame(
        correction_rows,
        columns=log_columns
    )

    correction_df.to_csv(CORRECTION_LOG, index=False)


    # ==========================================
    # SAVE QUALITY SUMMARY
    # ==========================================

    summary_rows = []

    for band_index, wavelength in enumerate(spectral_columns):

        summary_rows.append({
            "Band_Index": band_index,
            "Wavelength": wavelength,
            "Original_Zero_Count": np.sum(spectra[:, band_index] == 0),
            "Original_Saturation_Count": np.sum(
                spectra[:, band_index] == 65535
            ),
            "Original_Ignore_Count": np.sum(
                spectra[:, band_index] == 16383
            ),
            "Original_Flagged_Count": np.sum(
                invalid_mask[:, band_index]
            ),
            "Replacement_Median": wavelength_medians[band_index]
        })

    summary_df = pd.DataFrame(summary_rows)

    summary_df.to_csv(QUALITY_REPORT, index=False)


    # ==========================================
    # FINAL VALIDATION
    # ==========================================

    remaining_invalid = np.isin(
        corrected_spectra,
        INVALID_VALUES
    ).sum()

    print("\n===== PREPROCESSING RESULTS =====")

    print("Corrected measurements:", invalid_mask.sum())
    print("Remaining flagged measurements:", remaining_invalid)
    print("Corrected dataset shape:", corrected_df.shape)

    print("\nSaved files:")
    print(OUTPUT_FILE)
    print(CORRECTION_LOG)
    print(QUALITY_REPORT)

    print("\nOriginal dataset preserved:", INPUT_FILE.exists())

    print("\n===== PREPROCESSING COMPLETED =====")


if __name__ == "__main__":
    main()