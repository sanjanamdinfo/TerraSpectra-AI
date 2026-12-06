import os
import numpy as np
import pandas as pd
import spectral as sp

DATA_DIR = r"C:\TerraSpectra-Data\20210311"
OUTPUT_DIR = r"C:\TerraSpectra-Data\quality_reports"

os.makedirs(OUTPUT_DIR, exist_ok=True)

leaf_results = []
band_results = []

print("Starting dataset-wide SWIR quality assessment...")

for folder_name in sorted(os.listdir(DATA_DIR)):

    folder = os.path.join(DATA_DIR, folder_name)

    if not os.path.isdir(folder):
        continue

    hdr_path = os.path.join(folder, f"{folder_name}.hdr")

    if not os.path.exists(hdr_path):
        continue

    print(f"\nProcessing {folder_name}...")

    try:
        image = sp.open_image(hdr_path)
        cube = np.asarray(image.load())
        wavelengths = np.asarray(
            image.metadata["wavelength"], dtype=float
        )

        for filename in sorted(os.listdir(folder)):

            if not filename.endswith(".csv"):
                continue

            if "_leaf" not in filename:
                continue

            coords_path = os.path.join(folder, filename)

            coords = pd.read_csv(
                coords_path,
                header=None
            ).to_numpy(dtype=int)

            spectra = cube[coords[:, 0], coords[:, 1], :]

            zero_mask = spectra == 0
            saturated_mask = spectra == 65535
            ignore_mask = spectra == 16383

            leaf_name = filename.replace(".csv", "")

            leaf_results.append({
                "Image": folder_name,
                "Leaf": leaf_name,
                "Pixel_Count": len(coords),
                "Zero_Count": int(zero_mask.sum()),
                "Saturated_Count": int(saturated_mask.sum()),
                "Ignore_Count": int(ignore_mask.sum()),
                "Pixels_With_Zeros": int(
                    np.any(zero_mask, axis=1).sum()
                ),
                "Pixels_With_Saturation": int(
                    np.any(saturated_mask, axis=1).sum()
                ),
                "Pixels_With_Ignore": int(
                    np.any(ignore_mask, axis=1).sum()
                )
            })

            for band in range(spectra.shape[1]):

                zero_count = int(zero_mask[:, band].sum())
                saturated_count = int(
                    saturated_mask[:, band].sum()
                )
                ignore_count = int(ignore_mask[:, band].sum())

                if zero_count or saturated_count or ignore_count:
                    band_results.append({
                        "Image": folder_name,
                        "Leaf": leaf_name,
                        "Band": band,
                        "Wavelength_nm": wavelengths[band],
                        "Zero_Count": zero_count,
                        "Saturated_Count": saturated_count,
                        "Ignore_Count": ignore_count
                    })

    except Exception as error:
        print(f"Error processing {folder_name}: {error}")

leaf_df = pd.DataFrame(leaf_results)
band_df = pd.DataFrame(band_results)

leaf_path = os.path.join(
    OUTPUT_DIR, "SWIR_leaf_quality_report.csv"
)

band_path = os.path.join(
    OUTPUT_DIR, "SWIR_band_quality_report.csv"
)

leaf_df.to_csv(leaf_path, index=False)
band_df.to_csv(band_path, index=False)

print("\n========== ASSESSMENT COMPLETED ==========")
print("Total leaf files processed:", len(leaf_df))
print("Total image folders processed:", leaf_df["Image"].nunique())
print("Total wavelength records:", len(band_df))

print("\nLeaf report:", leaf_path)
print("Band report:", band_path)