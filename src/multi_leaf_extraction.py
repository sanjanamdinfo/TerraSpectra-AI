import os
import traceback

import numpy as np
import pandas as pd
from spectral import envi


# ==========================================
# CONFIGURATION
# ==========================================

DATA_ROOT = r"C:\TerraSpectra-Data\20210311"

OUTPUT_DIR = os.path.join(
    "data", "processed", "multi_leaf_spectra"
)

SUMMARY_PATH = os.path.join(
    "data", "processed",
    "multi_leaf_extraction_summary.csv"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)


# ==========================================
# EXTRACT ALL LEAVES
# ==========================================

summary = []

folders = sorted(
    [
        folder for folder in os.listdir(DATA_ROOT)
        if os.path.isdir(os.path.join(DATA_ROOT, folder))
    ]
)

for folder in folders:

    folder_path = os.path.join(DATA_ROOT, folder)

    hdr_path = os.path.join(folder_path, folder + ".hdr")
    cube_path = os.path.join(folder_path, folder + ".hyspex")

    leaf_files = sorted(
        [
            file for file in os.listdir(folder_path)
            if file.endswith(".csv")
            and "_leaf" in file
        ]
    )

    if not leaf_files:
        continue

    if not os.path.exists(hdr_path) or not os.path.exists(cube_path):

        for leaf_file in leaf_files:
            summary.append({
                "Folder": folder,
                "Leaf": leaf_file,
                "Status": "FAILED",
                "Pixels": 0,
                "Error": "Missing SWIR cube or header"
            })

        continue

    print(f"\nProcessing folder: {folder}")

    try:

        # Load cube once per folder
        img = envi.open(hdr_path, cube_path)
        data = img.load()

        wavelengths = img.bands.centers

        band_columns = [
            f"Band_{i+1}_{w:.2f}nm"
            for i, w in enumerate(wavelengths)
        ]

        for leaf_file in leaf_files:

            leaf_path = os.path.join(
                folder_path, leaf_file
            )

            try:

                leaf_df = pd.read_csv(
                    leaf_path,
                    header=None,
                    names=["X", "Y"]
                )

                if leaf_df.empty:
                    raise ValueError("Empty coordinate file")

                if leaf_df.isna().any().any():
                    raise ValueError("Missing coordinates")

                x = leaf_df["X"].to_numpy(dtype=int)
                y = leaf_df["Y"].to_numpy(dtype=int)

                # Validate image boundaries
                if (
                    np.any(x < 0)
                    or np.any(x >= data.shape[0])
                    or np.any(y < 0)
                    or np.any(y >= data.shape[1])
                ):
                    raise ValueError(
                        "Coordinates outside image boundaries"
                    )

                if leaf_df.duplicated().any():
                    raise ValueError("Duplicate coordinates")

                # Extract spectra
                spectra = data[x, y, :]

                output_df = pd.DataFrame(
                    spectra,
                    columns=band_columns
                )

                output_df.insert(0, "Y", y)
                output_df.insert(0, "X", x)

                output_df.insert(
                    0,
                    "Leaf_ID",
                    os.path.splitext(leaf_file)[0]
                )

                output_df.insert(0, "Side", folder[-1])
                output_df.insert(0, "Pot_ID", folder[:2])

                output_df.insert(
                    0,
                    "Pixel_ID",
                    range(1, len(output_df) + 1)
                )

                output_name = (
                    os.path.splitext(leaf_file)[0]
                    + "_spectral_data.csv"
                )

                output_path = os.path.join(
                    OUTPUT_DIR, output_name
                )

                output_df.to_csv(
                    output_path,
                    index=False
                )

                summary.append({
                    "Folder": folder,
                    "Leaf": leaf_file,
                    "Status": "SUCCESS",
                    "Pixels": len(output_df),
                    "Error": ""
                })

                print(
                    f"  SUCCESS: {leaf_file} "
                    f"({len(output_df)} pixels)"
                )

            except Exception as error:

                summary.append({
                    "Folder": folder,
                    "Leaf": leaf_file,
                    "Status": "FAILED",
                    "Pixels": 0,
                    "Error": str(error)
                })

                print(
                    f"  FAILED: {leaf_file} - {error}"
                )

        del data
        del img

    except Exception as error:

        print(f"  Cube loading failed: {error}")

        for leaf_file in leaf_files:

            if not any(
                item["Folder"] == folder
                and item["Leaf"] == leaf_file
                for item in summary
            ):
                summary.append({
                    "Folder": folder,
                    "Leaf": leaf_file,
                    "Status": "FAILED",
                    "Pixels": 0,
                    "Error": str(error)
                })


# ==========================================
# SAVE SUMMARY
# ==========================================

summary_df = pd.DataFrame(summary)

summary_df.to_csv(
    SUMMARY_PATH,
    index=False
)

print("\n===================================")
print("MULTI-LEAF EXTRACTION COMPLETED")
print("===================================")

print("Total leaves:", len(summary_df))

if not summary_df.empty:

    print(
        "Successful:",
        (summary_df["Status"] == "SUCCESS").sum()
    )

    print(
        "Failed:",
        (summary_df["Status"] == "FAILED").sum()
    )

    print(
        "Total extracted pixels:",
        summary_df["Pixels"].sum()
    )

print("\nSummary saved:", SUMMARY_PATH)
print("Output folder:", OUTPUT_DIR)
