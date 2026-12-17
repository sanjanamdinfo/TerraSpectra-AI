import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
from scipy.stats import ttest_ind

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data/processed"

DATA_FILE = DATA_DIR / "leaf_level_dataset.csv"

FLAGGED_BANDS = [
    "Band_1_964.18nm",
    "Band_75_1408.24nm",
    "Band_88_1486.25nm",
    "Band_91_1504.25nm",
    "Band_93_1516.26nm",
    "Band_105_1588.27nm",
    "Band_122_1690.28nm",
    "Band_126_1714.28nm",
    "Band_255_2488.39nm",
    "Band_256_2494.39nm"
]


def calculate_fdr(p_values):

    p_values = np.asarray(p_values)
    n = len(p_values)

    order = np.argsort(p_values)
    sorted_p = p_values[order]

    adjusted = sorted_p * n / np.arange(1, n + 1)

    adjusted = np.minimum.accumulate(
        adjusted[::-1]
    )[::-1]

    adjusted = np.clip(adjusted, 0, 1)

    result = np.empty(n)
    result[order] = adjusted

    return result


def main():

    print("Loading leaf-level dataset...")

    df = pd.read_csv(DATA_FILE)

    all_bands = [
        col for col in df.columns
        if col.startswith("Band_")
    ]

    missing = [
        band for band in FLAGGED_BANDS
        if band not in all_bands
    ]

    if missing:
        raise ValueError(
            f"Expected flagged bands missing: {missing}"
        )

    reliable_bands = [
        band for band in all_bands
        if band not in FLAGGED_BANDS
    ]

    print("\n===== WAVELENGTH SUMMARY =====")
    print("Original wavelengths:", len(all_bands))
    print("Excluded flagged wavelengths:", len(FLAGGED_BANDS))
    print("Reliable wavelengths:", len(reliable_bands))

    if len(reliable_bands) != 246:
        raise ValueError(
            "Expected exactly 246 unflagged wavelengths."
        )

    # Apply SNV using only the 246 unflagged wavelengths
    print("\nApplying SNV to 246 unflagged wavelengths...")

    spectra = df[reliable_bands].to_numpy(dtype=float)

    row_means = spectra.mean(axis=1, keepdims=True)
    row_stds = spectra.std(axis=1, keepdims=True)

    if np.any(row_stds == 0):
        raise ValueError("A spectrum has zero standard deviation.")

    snv_spectra = (spectra - row_means) / row_stds

    snv_df = pd.DataFrame(
        snv_spectra,
        columns=reliable_bands
    )

    snv_df["Pot_ID"] = df["Pot_ID"].values
    snv_df["Disease_Label"] = df["Disease_Label"].values

    # Check pot labels
    pot_label_counts = snv_df.groupby("Pot_ID")[
        "Disease_Label"
    ].nunique()

    if (pot_label_counts > 1).any():
        raise ValueError(
            "Some pots contain multiple disease labels."
        )

    # One mean spectrum per pot
    pot_data = snv_df.groupby(
        ["Pot_ID", "Disease_Label"]
    )[reliable_bands].mean().reset_index()

    infected = pot_data[pot_data["Disease_Label"] == 1]
    non_infected = pot_data[pot_data["Disease_Label"] == 0]

    print("\n===== POT SUMMARY =====")
    print("Total pots:", len(pot_data))
    print("Infected pots:", len(infected))
    print("Non-infected pots:", len(non_infected))

    infected_mean = infected[reliable_bands].mean()
    non_infected_mean = non_infected[reliable_bands].mean()

    infected_std = infected[reliable_bands].std()
    non_infected_std = non_infected[reliable_bands].std()

    wavelengths = [
        float(band.split("_")[2].replace("nm", ""))
        for band in reliable_bands
    ]

    differences = []
    p_values = []
    effect_sizes = []

    for band in reliable_bands:

        infected_values = infected[band].dropna()
        non_infected_values = non_infected[band].dropna()

        difference = (
            infected_values.mean()
            - non_infected_values.mean()
        )

        pooled_std = np.sqrt(
            (
                infected_values.var(ddof=1)
                * (len(infected_values) - 1)
                +
                non_infected_values.var(ddof=1)
                * (len(non_infected_values) - 1)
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
        DATA_DIR / "reliable_wavelength_snv_results.csv",
        index=False
    )

    print("\n===== TOP 20 RELIABLE SNV WAVELENGTHS =====")
    print(results.head(20).to_string(index=False))

    significant = (
        results["FDR_Adjusted_P_Value"] < 0.05
    ).sum()

    print("\nFDR-significant wavelengths:", significant)

    # Plot mean spectra
    plot_data = results.sort_values("Wavelength_nm")

    plt.figure(figsize=(14, 6))

    plt.plot(
        plot_data["Wavelength_nm"],
        plot_data["Infected_Mean"],
        label="Infected Pots"
    )

    plt.plot(
        plot_data["Wavelength_nm"],
        plot_data["Non_Infected_Mean"],
        label="Non-infected Pots"
    )

    plt.xlabel("Wavelength (nm)")
    plt.ylabel("Mean SNV Value")
    plt.title("SNV Spectral Signatures - 246 Unflagged Wavelengths")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        DATA_DIR / "reliable_snv_mean_spectra.png",
        dpi=300
    )

    plt.close()

    # Plot spectral differences
    plt.figure(figsize=(14, 6))

    plt.plot(
        plot_data["Wavelength_nm"],
        plot_data["Absolute_Difference"]
    )

    plt.xlabel("Wavelength (nm)")
    plt.ylabel("Absolute SNV Difference")
    plt.title("Spectral Differences - 246 Unflagged Wavelengths")

    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        DATA_DIR / "reliable_snv_spectral_difference.png",
        dpi=300
    )

    plt.close()

    print("\nAnalysis completed successfully!")
    print("Saved: reliable_wavelength_snv_results.csv")
    print("Saved: reliable_snv_mean_spectra.png")
    print("Saved: reliable_snv_spectral_difference.png")


if __name__ == "__main__":
    main()