import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
from scipy.stats import ttest_ind

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data/processed"

DATA_FILE = DATA_DIR / "leaf_level_dataset.csv"


def calculate_fdr(p_values):
    """Benjamini-Hochberg correction."""
    p_values = np.asarray(p_values)
    n = len(p_values)

    order = np.argsort(p_values)
    sorted_p = p_values[order]

    adjusted = sorted_p * n / np.arange(1, n + 1)
    adjusted = np.minimum.accumulate(adjusted[::-1])[::-1]
    adjusted = np.clip(adjusted, 0, 1)

    result = np.empty(n)
    result[order] = adjusted

    return result


def main():

    print("Loading leaf-level dataset...")

    df = pd.read_csv(DATA_FILE)

    band_columns = [
        col for col in df.columns
        if col.startswith("Band_")
    ]

    # Check disease labels
    print("\nDisease label counts:")
    print(df["Disease_Label"].value_counts())

    # Verify that each pot belongs to only one disease class
    pot_label_counts = df.groupby("Pot_ID")[
        "Disease_Label"
    ].nunique()

    mixed_pots = pot_label_counts[pot_label_counts > 1]

    if not mixed_pots.empty:
        print("\nSome pots contain multiple disease labels.")
        print("Cannot safely treat each pot as one independent class.")
        print(mixed_pots)
        return

    # Calculate one average spectrum per pot
    print("\nCalculating average spectrum for each pot...")

    pot_data = df.groupby(
        ["Pot_ID", "Disease_Label"]
    )[band_columns].mean().reset_index()

    infected = pot_data[pot_data["Disease_Label"] == 1]
    non_infected = pot_data[pot_data["Disease_Label"] == 0]

    print("\n===== POT SUMMARY =====")
    print("Total pots:", len(pot_data))
    print("Infected pots:", len(infected))
    print("Non-infected pots:", len(non_infected))

    # Calculate group averages across pots
    infected_mean = infected[band_columns].mean()
    non_infected_mean = non_infected[band_columns].mean()

    infected_std = infected[band_columns].std()
    non_infected_std = non_infected[band_columns].std()

    wavelengths = [
        float(col.split("_")[2].replace("nm", ""))
        for col in band_columns
    ]

    differences = []
    p_values = []
    effect_sizes = []

    # Compare groups using independent pot-level observations
    for band in band_columns:

        infected_values = infected[band].dropna()
        non_infected_values = non_infected[band].dropna()

        difference = (
            infected_values.mean() -
            non_infected_values.mean()
        )

        pooled_std = np.sqrt(
            (
                infected_values.var(ddof=1) *
                (len(infected_values) - 1)
                +
                non_infected_values.var(ddof=1) *
                (len(non_infected_values) - 1)
            )
            /
            (
                len(infected_values)
                + len(non_infected_values) - 2
            )
        )

        effect_size = (
            difference / pooled_std
            if pooled_std > 0 else np.nan
        )

        test = ttest_ind(
            infected_values,
            non_infected_values,
            equal_var=False
        )

        differences.append(abs(difference))
        p_values.append(test.pvalue)
        effect_sizes.append(effect_size)

    # Prepare results
    results = pd.DataFrame({
        "Wavelength_nm": wavelengths,
        "Infected_Mean": infected_mean.values,
        "Non_Infected_Mean": non_infected_mean.values,
        "Absolute_Difference": differences,
        "Infected_Std": infected_std.values,
        "Non_Infected_Std": non_infected_std.values,
        "Effect_Size": effect_sizes,
        "P_Value": p_values
    })

    results["FDR_Adjusted_P_Value"] = calculate_fdr(
        results["P_Value"]
    )

    results = results.sort_values(
        "Absolute_Difference",
        ascending=False
    )

    output_file = DATA_DIR / "pot_wise_spectral_comparison.csv"

    results.to_csv(output_file, index=False)

    print("\n===== TOP 20 POT-WISE SPECTRAL DIFFERENCES =====")

    print(results.head(20).to_string(index=False))

    print("\nWavelengths with FDR-adjusted p-value < 0.05:",
          (results["FDR_Adjusted_P_Value"] < 0.05).sum())

    # Plot pot-wise mean spectra
    plt.figure(figsize=(14, 6))

    plt.plot(
        wavelengths,
        infected_mean.values,
        label="Infected Pots"
    )

    plt.plot(
        wavelengths,
        non_infected_mean.values,
        label="Non-infected Pots"
    )

    plt.xlabel("Wavelength (nm)")
    plt.ylabel("Mean Spectral Intensity")
    plt.title("Pot-wise Mean SWIR Spectral Signatures")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        DATA_DIR / "pot_wise_mean_spectra.png",
        dpi=300
    )

    plt.close()

    # Plot absolute differences
    plot_data = results.sort_values("Wavelength_nm")

    plt.figure(figsize=(14, 6))

    plt.plot(
        plot_data["Wavelength_nm"],
        plot_data["Absolute_Difference"]
    )

    plt.xlabel("Wavelength (nm)")
    plt.ylabel("Absolute Mean Difference")
    plt.title("Pot-wise Spectral Differences")

    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        DATA_DIR / "pot_wise_spectral_difference.png",
        dpi=300
    )

    plt.close()

    print("\nAnalysis completed successfully!")
    print("Saved:", output_file.name)
    print("Saved: pot_wise_mean_spectra.png")
    print("Saved: pot_wise_spectral_difference.png")


if __name__ == "__main__":
    main()