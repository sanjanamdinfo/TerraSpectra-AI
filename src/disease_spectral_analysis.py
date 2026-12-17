import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data/processed"

DATA_FILE = DATA_DIR / "leaf_level_dataset.csv"


def main():

    print("Loading leaf-level spectral dataset...")

    df = pd.read_csv(DATA_FILE)

    band_columns = [
        col for col in df.columns
        if col.startswith("Band_")
    ]

    infected = df[df["Disease_Label"] == 1]
    non_infected = df[df["Disease_Label"] == 0]

    print("\nDataset summary:")
    print("Total leaves:", len(df))
    print("Infected leaves:", len(infected))
    print("Non-infected leaves:", len(non_infected))
    print("Total wavelengths:", len(band_columns))

    # Calculate average spectral signatures
    infected_mean = infected[band_columns].mean()
    non_infected_mean = non_infected[band_columns].mean()

    # Calculate standard deviation
    infected_std = infected[band_columns].std()
    non_infected_std = non_infected[band_columns].std()

    # Extract wavelength values from column names
    wavelengths = [
        float(col.split("_")[2].replace("nm", ""))
        for col in band_columns
    ]

    # Calculate absolute difference
    difference = np.abs(
        infected_mean.values - non_infected_mean.values
    )

    results = pd.DataFrame({
        "Wavelength_nm": wavelengths,
        "Infected_Mean": infected_mean.values,
        "Non_Infected_Mean": non_infected_mean.values,
        "Absolute_Difference": difference,
        "Infected_Std": infected_std.values,
        "Non_Infected_Std": non_infected_std.values
    })

    results = results.sort_values(
        "Absolute_Difference",
        ascending=False
    )

    results.to_csv(
        DATA_DIR / "disease_spectral_comparison.csv",
        index=False
    )

    print("\n===== TOP 20 DIFFERENT WAVELENGTHS =====")

    print(
        results.head(20).to_string(index=False)
    )

    # Plot complete mean spectral signatures
    plt.figure(figsize=(14, 6))

    plt.plot(
        wavelengths,
        infected_mean.values,
        label="Infected Leaves"
    )

    plt.plot(
        wavelengths,
        non_infected_mean.values,
        label="Non-infected Leaves"
    )

    plt.xlabel("Wavelength (nm)")
    plt.ylabel("Mean Spectral Intensity")
    plt.title("Mean SWIR Spectral Signatures")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        DATA_DIR / "infected_vs_noninfected_spectra.png",
        dpi=300
    )

    plt.close()

    # Plot absolute spectral differences
    plt.figure(figsize=(14, 6))

    plt.plot(
        results.sort_values("Wavelength_nm")["Wavelength_nm"],
        results.sort_values("Wavelength_nm")["Absolute_Difference"]
    )

    plt.xlabel("Wavelength (nm)")
    plt.ylabel("Absolute Mean Difference")
    plt.title("Spectral Difference Between Disease Groups")

    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        DATA_DIR / "disease_spectral_difference.png",
        dpi=300
    )

    plt.close()

    print("\nAnalysis completed!")
    print("Saved: disease_spectral_comparison.csv")
    print("Saved: infected_vs_noninfected_spectra.png")
    print("Saved: disease_spectral_difference.png")


if __name__ == "__main__":
    main()