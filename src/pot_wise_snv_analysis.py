import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
from scipy.stats import ttest_ind

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data/processed"

DATA_FILE = DATA_DIR / "leaf_level_dataset.csv"


def calculate_fdr(p_values):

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

    print("Total leaves:", len(df))
    print("Total wavelengths:", len(band_columns))

    # Apply SNV normalization to each leaf independently
    print("\nApplying SNV normalization...")

    spectra = df[band_columns].to_numpy(dtype=float)

    row_means = np.mean(spectra, axis=1, keepdims=True)
    row_stds = np.std(spectra, axis=1, keepdims=True)

    if np.any(row_stds == 0):
        raise ValueError("A leaf spectrum has zero standard deviation.")

    snv_spectra = (spectra - row_means) / row_stds

    snv_df = pd.DataFrame(
        snv_spectra,
        columns=band_columns,
        index=df.index
    )

    # Keep pot and disease information
    snv_df["Pot_ID"] = df["Pot_ID"].values
    snv_df["Disease_Label"] = df["Disease_Label"].values

    # Check that each pot belongs to one disease class
    pot_label_counts = snv_df.groupby("Pot_ID")[
        "Disease_Label"
    ].nunique()

    if (pot_label_counts > 1).any():
        raise ValueError(
            "Some pots contain multiple disease labels."
        )

    # Calculate one normalized mean spectrum per pot
    print("\nCalculating pot-wise SNV averages...")

    pot_data = snv_df.groupby(
        ["Pot_ID", "Disease_Label"]
    )[band_columns].mean().reset_index()

    infected = pot_data[pot_data["Disease_Label"] == 1]
    non_infected = pot_data[pot_data["Disease_Label"] == 0]

    print("\n===== POT SUMMARY =====")
    print("Total pots:", len(pot_data))
    print("Infected pots:", len(infected))
    print("Non-infected pots:", len(non_infected))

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

    # Statistical comparison at pot level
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

    results.to_csv(
        DATA_DIR / "pot_wise_snv_comparison.csv",
        index=False
    )

    print("\n===== TOP 20 SNV SPECTRAL DIFFERENCES =====")
    print(results.head(20).to_string(index=False))

    significant = (
        results["FDR_Adjusted_P_Value"] < 0.05
    ).sum()

    print("\nFDR-significant wavelengths:", significant)

    # Plot SNV mean spectra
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
    plt.ylabel("Mean SNV Value")
    plt.title("Pot-wise SNV Spectral Signatures")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        DATA_DIR / "pot_wise_snv_mean_spectra.png",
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
    plt.ylabel("Absolute SNV Difference")
    plt.title("Pot-wise SNV Spectral Differences")

    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        DATA_DIR / "pot_wise_snv_difference.png",
        dpi=300
    )

    plt.close()

    print("\nSNV analysis completed successfully!")
    print("Saved: pot_wise_snv_comparison.csv")
    print("Saved: pot_wise_snv_mean_spectra.png")
    print("Saved: pot_wise_snv_difference.png")


if __name__ == "__main__":
    main()