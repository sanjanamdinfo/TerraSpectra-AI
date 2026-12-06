import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import spectral as sp
import os

INPUT = r"C:\TerraSpectra-Data\quality_reports\SWIR_wavelength_summary.csv"
HEADER = r"C:\TerraSpectra-Data\20210311\01_D\01_D.hdr"
OUTPUT = r"C:\TerraSpectra-AI\docs\images"

os.makedirs(OUTPUT, exist_ok=True)

# Read quality report
df = pd.read_csv(INPUT)

# Read actual wavelengths for all 256 bands
image = sp.open_image(HEADER)
wavelengths = np.array(image.metadata["wavelength"], dtype=float)

# Create a complete 256-band dataset
all_bands = pd.DataFrame({
    "Band": range(256),
    "Wavelength_nm": wavelengths
})

# Add quality counts and fill missing bands with zero
df["Band"] = df["Band"].astype(int)

full_df = all_bands.merge(
    df[["Band", "Total_Zeros", "Total_Saturation"]],
    on="Band",
    how="left"
)

full_df[["Total_Zeros", "Total_Saturation"]] = (
    full_df[["Total_Zeros", "Total_Saturation"]].fillna(0)
)

# Graph 1: Zero measurements
plt.figure(figsize=(14, 6))
plt.plot(full_df["Wavelength_nm"], full_df["Total_Zeros"])
plt.xlabel("Wavelength (nm)")
plt.ylabel("Number of zero measurements")
plt.title("SWIR Zero Measurements Across All 256 Bands")
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT, "swir_zero_quality.png"),
    dpi=300
)
plt.close()

# Graph 2: Saturated measurements
plt.figure(figsize=(14, 6))
plt.plot(full_df["Wavelength_nm"], full_df["Total_Saturation"])
plt.xlabel("Wavelength (nm)")
plt.ylabel("Number of saturated measurements")
plt.title("SWIR Saturation Across All 256 Bands")
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT, "swir_saturation_quality.png"),
    dpi=300
)
plt.close()

print("Quality graphs generated successfully!")
print("Total wavelength bands:", len(full_df))
print("Zero measurements:", int(full_df["Total_Zeros"].sum()))
print("Saturated measurements:", int(full_df["Total_Saturation"].sum()))
print("Saved in:", OUTPUT)