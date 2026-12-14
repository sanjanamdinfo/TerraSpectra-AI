import pandas as pd
import shap
import joblib
import matplotlib.pyplot as plt

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data/processed"
MODEL_FILE = PROJECT_ROOT / "models/random_forest_model.pkl"
TRAIN_FILE = DATA_DIR / "train_leaf_dataset.csv"
TEST_FILE = DATA_DIR / "test_leaf_dataset.csv"

OUTPUT_DIR = PROJECT_ROOT / "docs/images"


def main():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("Loading datasets and trained model...")

    train_data = pd.read_csv(TRAIN_FILE)
    test_data = pd.read_csv(TEST_FILE)

    model = joblib.load(MODEL_FILE)

    band_columns = [
        col for col in train_data.columns
        if col.startswith("Band_")
    ]

    X_train = train_data[band_columns]
    X_test = test_data[band_columns]

    print("Training samples:", len(X_train))
    print("Testing samples:", len(X_test))
    print("Spectral features:", len(band_columns))

    print("\nCalculating SHAP values...")

    explainer = shap.TreeExplainer(model)

    shap_values = explainer.shap_values(X_test)

    # Handle different SHAP output formats
    if isinstance(shap_values, list):
        shap_values = shap_values[1]

    elif len(shap_values.shape) == 3:
        shap_values = shap_values[:, :, 1]

    print("SHAP calculation completed!")

    # Calculate mean absolute SHAP importance
    importance = pd.DataFrame({
        "Wavelength": band_columns,
        "Mean_Absolute_SHAP": abs(shap_values).mean(axis=0)
    })

    importance = importance.sort_values(
        by="Mean_Absolute_SHAP",
        ascending=False
    )

    importance.to_csv(
        DATA_DIR / "shap_wavelength_importance.csv",
        index=False
    )

    print("\n===== TOP 15 IMPORTANT WAVELENGTHS =====")
    print(importance.head(15).to_string(index=False))

    # SHAP summary plot
    print("\nGenerating SHAP summary plot...")

    shap.summary_plot(
        shap_values,
        X_test,
        show=False,
        max_display=20
    )

    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "shap_summary.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # SHAP bar plot
    print("Generating SHAP importance plot...")

    shap.summary_plot(
        shap_values,
        X_test,
        plot_type="bar",
        show=False,
        max_display=20
    )

    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "shap_importance.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print("\n===== EXPLAINABLE AI COMPLETED =====")
    print("SHAP summary saved: docs/images/shap_summary.png")
    print("SHAP importance saved: docs/images/shap_importance.png")
    print("Wavelength ranking saved: data/processed/shap_wavelength_importance.csv")


if __name__ == "__main__":
    main()