# 🌱 TerraSpectra-AI

### Explainable Spectral Intelligence for Wheat Disease Detection

<p align="center">
  <strong>Understanding Wheat Disease Through Hyperspectral Imaging and Explainable Artificial Intelligence</strong>
</p>

---

## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Problem Statement](#-problem-statement)
- [Project Objectives](#-project-objectives)
- [Key Features](#-key-features)
- [Dataset Information](#-dataset-information)
- [System Workflow](#-system-workflow)
- [Project Progress](#-project-progress)
- [Sample-Level EDA](#sample-level-eda)
- [Acquisition Completeness Investigation](#acquisition-completeness-investigation)
- [SWIR Sample Quality Validation](#-swir-sample-quality-validation)
- [Prepared Dataset Validation](#-prepared-dataset-validation)
- [VNIR and SWIR Cross-Sensor Validation](#-vnir-and-swir-cross-sensor-validation)
- [SWIR Leaf Spectral Extraction](#-swir-leaf-spectral-extraction)
- [Visual Results](#-visual-results)
- [SWIR Leaf Spectral Extraction](#-swir-leaf-spectral-extraction)
- [SWIR Explainable Spectral Analysis](#-swir-explainable-spectral-analysis)
- [Visual Results](#-visual-results)
- [ML Feasibility and Data Limitations](#ml-feasibility-and-data-limitations)
- [Technologies Used](#-technologies-used)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [Future Roadmap](#-future-roadmap)
- [Expected Outcome](#-expected-outcome)
- [Project Information](#-project-information)

---

## 🌾 Project Overview

**TerraSpectra-AI** is an individual academic project focused on developing an explainable artificial intelligence system for wheat disease detection using hyperspectral imaging.

The project investigates Visible-Near Infrared (VNIR) and Short-Wave Infrared (SWIR) spectral information collected from wheat leaves to distinguish infected and non-infected samples.

Unlike conventional image classification approaches, hyperspectral imaging captures information across multiple wavelength bands.

The project aims to identify informative wavelengths associated with disease classification and develop interpretable machine learning models.

### 🎯 Main Idea

**Spectral Information → Important Wavelength Identification → Disease Classification → Explainable Predictions**

---

## ⚠️ Problem Statement

Wheat diseases can negatively affect crop health and agricultural productivity.

Traditional disease identification methods often depend on visible symptoms and manual inspection.

Hyperspectral imaging provides additional spectral information that may help distinguish healthy and infected plant samples.

However, identifying the most informative wavelengths and understanding how machine learning models make predictions remain important challenges.

TerraSpectra-AI explores these challenges through spectral analysis, machine learning and explainable AI.

---

## 🎯 Project Objectives

1. Collect and inspect wheat hyperspectral imaging data.
2. Prepare and validate VNIR and SWIR spectral datasets.
3. Analyse spectral characteristics of infected and non-infected samples.
4. Identify important wavelengths for disease classification.
5. Develop machine learning models for wheat disease detection.
6. Apply Explainable AI techniques to understand model predictions.
7. Compare classification performance using full-spectrum and selected-wavelength features.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🌱 Hyperspectral Analysis | Analyse VNIR and SWIR information. |
| 🧹 Data Preprocessing | Inspect, validate and prepare spectral data. |
| 🔬 Spectral Quality Validation | Investigate spectral measurements and zero values. |
| 🎯 Wavelength Selection | Identify informative spectral bands. |
| 🤖 Disease Classification | Develop infected/non-infected classification models. |
| 🧠 Explainable AI | Interpret model predictions. |
| 📊 Model Evaluation | Evaluate and compare model performance. |

*Features are being developed progressively. See the project progress section for implementation status.*

---

## 🧬 Dataset Information

### Dataset Name

**Early detection of Septoria infection on wheat leaves using hyperspectral imaging data**

- Repository: Recherche Data Gouv
- DOI: `10.57745/WVP0FJ`
- Data modalities: VNIR and SWIR hyperspectral imaging
- Sample information: Wheat genotype, treatment, leaf and measurement dates.
- Classes: Infected and Non-infected.

### Spectral Data Modalities

| Data Type | Description |
|---|---|
| VNIR | Visible-Near Infrared spectral imaging |
| SWIR | Short-Wave Infrared spectral imaging |

### Dataset Metadata

The dataset includes information such as:

- Pot identification
- Leaf identification
- Genotype
- Treatment
- Confidence level
- Measurement dates

**Important:** The dataset contains controlled hyperspectral wheat-leaf measurements, not satellite imagery.

---

## 🔄 System Workflow

The planned system follows this workflow:

```mermaid
flowchart TD
    A["Wheat Hyperspectral Dataset"] --> B["VNIR and SWIR Data"]
    B --> C["Data Inspection and Validation"]
    C --> D["Spectral Preprocessing"]
    D --> E["Exploratory Spectral Analysis"]
    E --> F["Important Wavelength Identification"]
    F --> G["Machine Learning Classification"]
    G --> H["Explainable AI"]
    H --> I["Model Evaluation"]
    I --> J["Interpretable Disease Predictions"]
```

---

## 📊 Project Progress

Project development is ongoing.

| Development Stage | Status |
|---|---|
| Project setup and GitHub repository | ✅ Completed |
| Dataset collection and organisation | ✅ Completed |
| Initial metadata inspection and EDA | ✅ Completed |
| Acquisition completeness investigation | ✅ Completed |
| VNIR/SWIR metadata validation | ✅ Completed |
| SWIR hyperspectral image inspection | ✅ Completed for investigated samples |
| SWIR leaf-coordinate validation | ✅ Completed for sample 01_D |
| SWIR leaf spectral extraction | ✅ Completed for one leaf |
| Dataset-wide SWIR quality assessment | ✅ Completed for 256 leaves |
| Zero and saturation measurement investigation | ✅ Completed for investigated data |
| Treatment-wise quality comparison | ✅ Completed |
| Reproducible SWIR preprocessing script | ✅ Completed for one leaf |
| Preprocessing reproducibility validation | ✅ Completed; 98 corrections matched exactly |
| Standard PCA and SNV-PCA | ✅ Completed for one leaf |
| Exploratory PC1 wavelength analysis | ✅ Completed for one leaf |
| Complete spectral preprocessing across samples | 🔄 In progress |
| VNIR spectral analysis | ⏳ Pending |
| Independent infected/non-infected spectral comparison | ⏳ Pending |
| Disease classification | ⏳ Pending |
| Supervised model explainability (SHAP or similar) | ⏳ Pending |
| Model evaluation | ⏳ Pending |

## 🔬 SWIR Sample Quality Validation

On **20 November 2026**, an additional quality validation investigation was performed on one SWIR hyperspectral sample.

### 1. Sample Information

| Parameter | Details |
|---|---|
| Sample | `01_D` |
| Acquisition Date | 11 March 2021 |
| Image Dimensions | 420 × 320 × 256 |
| Interleave | BIL |
| Data Type | Unsigned 16-bit integer |
| Spectral Bands | 256 |
| Wavelength Range | Approximately 964.18–2494.38 nm |
| Leaf Coordinates | 3,846 |

### 2. Spectral Measurement Validation

The extracted leaf region was checked across all 256 spectral bands.

| Validation Metric | Result |
|---|---:|
| Total Leaf Pixels | 3,846 |
| Total Spectral Bands | 256 |
| Total Measurements | 984,576 |
| Zero Measurements | 6 |
| Bands Containing Zero Values | 5 |
| ENVI Ignore-Value Measurements (16383) | 0 |
| Zero Measurement Rate | Approximately 0.00061% |

### 3. Zero-Value Band Details

Six zero measurements were identified across five spectral bands.

| Spectral Band | Number of Zero Measurements |
|---|---:|
| 13 | 1 |
| 163 | 2 |
| 165 | 1 |
| 214 | 1 |
| 248 | 1 |
| **Total** | **6** |

### 4. Validation Activities

The investigation included:

- Verification of hyperspectral image indexing.
- Validation of leaf-coordinate membership.
- Identification of zero-valued spectral measurements.
- Comparison with neighbouring pixel measurements.
- Leaf-specific neighbourhood analysis.
- Quality analysis across all 256 spectral bands.
- Verification of ENVI ignore-value measurements.

### 5. Findings

- All six identified zero measurements belong to the selected leaf-coordinate region.
- The six zero measurements are sparse compared with the total number of measurements.
- No ENVI ignore-value measurements were identified in the selected leaf region.
- The original hyperspectral data was not modified.
- The physical cause of the zero measurements has not yet been established.

**Note:** These findings apply to the investigated SWIR sample only. Further validation is required before drawing conclusions about other samples.

---

## 📊 Prepared Dataset Validation

On **21 November 2026**, the prepared VNIR and SWIR metadata datasets were validated using the existing `validate_prepared_datasets.py` script.

### 1. Dataset Validation Results

| Validation Metric | VNIR | SWIR |
|---|---:|---:|
| Samples | 48 | 48 |
| Columns | 39 | 39 |
| Missing Values | 553 | 553 |
| Duplicate Rows | 0 | 0 |
| Duplicate Pot IDs | 0 | 0 |
| Infinite Values | 0 | 0 |
| Completely Empty Columns | 3 | 3 |

### 2. Sample Distribution

Both datasets have the following distribution:

| Genotype | Infected | Non-infected |
|---|---:|---:|
| EPO_67 | 12 | 12 |
| EPO_68 | 12 | 12 |
| **Total** | **24** | **24** |

### 3. Missing Acquisition Information

Three acquisition columns contain no recorded values:

- `DPI_18_D`
- `DPI_19_D`
- `DPI_20_D`

Both datasets contain 553 missing acquisition values.

These missing values require interpretation using the original acquisition records. They have not been automatically replaced or removed.

### 4. Validation Activities

- Checked dataset dimensions.
- Inspected missing values.
- Checked duplicate records and Pot IDs.
- Verified treatment distribution.
- Verified genotype distribution.
- Checked infinite values.
- Identified completely empty columns.

### 5. Validation Report

The validation script generates:

`data/processed/prepared_dataset_validation.csv`

**Note:** This validation covers prepared metadata tables. It does not represent completed VNIR/SWIR spectral image preprocessing or spectral analysis.

---

## 🔍 VNIR and SWIR Cross-Sensor Validation

**Investigation Date: 23 November 2026**

A detailed investigation was performed to compare the prepared VNIR and SWIR datasets and verify that the preprocessing pipeline correctly preserves the cleaned source data.

### 1. Prepared Dataset Comparison

| Validation Metric | VNIR | SWIR |
|---|---:|---:|
| Pot Records | 48 | 48 |
| Columns | 39 | 39 |
| Duplicate Pot IDs | 0 | 0 |
| Missing Values | 553 | 553 |

Both datasets contain the same Pot IDs, genotype information and treatment labels.

### 2. Cross-Sensor Acquisition Differences

A total of 12 acquisition-count cells differed between VNIR and SWIR.

The differences were identified in the following pots:

- Pot 13
- Pot 20
- Pot 23
- Pot 25
- Pot 47

The investigation identified:

- 10 numerical acquisition-count differences.
- 2 different missing-value positions.

These differences were checked against the original raw VNIR and SWIR datasets. All 12 differences were already present in the original source records.

### 3. Technical Malfunction Records

The following missing measurements were verified:

| Dataset | Pot | DPI | Side |
|---|---:|---:|---|
| VNIR | 47 | 10 | G |
| SWIR | 23 | 10 | G |

These records correspond to the previously identified technical-malfunction entries.

### 4. Cleaned-to-Prepared Dataset Validation

The preparation filtering was reproduced and the expected datasets were compared with the saved prepared datasets.

| Validation Check | VNIR | SWIR |
|---|---|---|
| Dataset Shape | ✅ Pass | ✅ Pass |
| Column Names | ✅ Pass | ✅ Pass |
| Pot IDs | ✅ Pass | ✅ Pass |
| Genotype | ✅ Pass | ✅ Pass |
| Treatment | ✅ Pass | ✅ Pass |
| Acquisition Counts | ✅ Pass | ✅ Pass |
| Missing-Value Patterns | ✅ Pass | ✅ Pass |
| Exact Content Match | ✅ Pass | ✅ Pass |

Both datasets matched their corresponding cleaned datasets exactly after normalizing Pot IDs.

### 5. Conclusion

The investigation confirmed that the prepared VNIR and SWIR datasets correctly preserve their corresponding cleaned datasets.

The differences between the two sensors originated in the original raw acquisition records and were not introduced by the preparation pipeline.

No changes to the original datasets or preprocessing code were required during this investigation.

**Note:** This validation concerns acquisition-count metadata. It does not represent completed spectral image preprocessing or spectral analysis.

---

## 🔬 SWIR Leaf Spectral Extraction

**Investigation Date: 26 November 2026**

A SWIR leaf-pixel spectral extraction process was implemented and validated using the available hyperspectral sample `01_D`.

### 1. Sample Information

| Parameter | Result |
|---|---|
| Sample | `01_D` |
| Image Dimensions | 420 × 320 × 256 |
| Wavelength Bands | 256 |
| Wavelength Range | Approximately 964.18–2494.39 nm |
| Identified Leaf Pixels | 3,846 |

### 2. Leaf Coordinate Orientation Validation

- Investigated the leaf-pixel coordinates using the SWIR hyperspectral image.
- Compared both possible coordinate orientations through visual inspection.
- Confirmed that X represents image rows and Y represents image columns.
- Validated the coordinate mapping against the visible leaf region.

### 3. Spectral Data Extraction

Extracted all 256 wavelength measurements for each of the 3,846 identified leaf pixels.

The exported dataset includes:

| Column | Description |
|---|---|
| `Pixel_ID` | Unique pixel identification |
| `X` | Original image row coordinate |
| `Y` | Original image column coordinate |
| Wavelength columns | Spectral measurements represented in nanometres |

### 4. Exported Dataset Validation

| Validation Metric | Result |
|---|---:|
| Leaf Pixels | 3,846 |
| Spectral Bands | 256 |
| Total Columns | 259 |
| Total Spectral Measurements | 984,576 |
| Missing Values (NaN) | 0 |
| Infinite Values | 0 |

### 5. Output File

Generated spectral dataset:

`data/processed/SWIR_leaf_spectral_data.csv`

The CSV is excluded from Git because it is a generated output that can be recreated by running `inspect_swir.py`.

### 6. Data Quality Note

The extracted dataset preserves the original spectral measurements, including zero and maximum-valued measurements.

No automatic removal or replacement of these measurements was performed during extraction. Their interpretation remains part of the ongoing spectral quality investigation.

**Note:** These extraction results apply to the investigated SWIR sample `01_D`. Extraction and validation across additional samples are still required.

---
## 🔬 SWIR Explainable Spectral Analysis

**Analysis Date: 27–28 November 2026**

Exploratory Principal Component Analysis (PCA) was performed on the SWIR leaf spectral dataset to understand spectral variation and identify important wavelengths.

### Dataset Details

- Number of pixels: 3,846
- Number of spectral bands: 256
- Total spectral measurements: 984,576
- Input: SWIR leaf spectral data after quality-control preprocessing.

### PCA Comparison

Two approaches were investigated:

1. **Standard PCA:** Applied after wavelength-wise StandardScaler transformation.
2. **SNV-PCA:** Applied after Standard Normal Variate (SNV) transformation of individual pixel spectra.

| Metric | Standard PCA | SNV-PCA |
|---|---:|---:|
| PC1 Explained Variance | 95.275% | 69.386% |
| PC2 Explained Variance | 4.061% | 4.721% |
| PC3 Explained Variance | 0.200% | 3.658% |

### Important Wavelength Analysis

- Identified and ranked wavelengths using absolute PC1 loadings.
- Compared wavelength importance between Standard PCA and SNV-PCA.
- No common wavelengths were found between the top 20 rankings of the two approaches.
- The correlation between the absolute PC1 loading profiles was -0.391.

These differences indicate that preprocessing has a substantial influence on the spectral patterns identified by PCA.

### Visualizations

**Overall Wavelength Importance Comparison**

![Wavelength Importance Comparison](docs/images/wavelength_importance_comparison.png)

**Top 20 Wavelength Comparison**

![Top 20 Wavelength Comparison](docs/images/top20_wavelength_comparison.png)

### Implementation

The analysis was implemented using:

- `src/explainable_analysis.py`
- `src/wavelength_comparison.py`

Run the scripts using:

```bash
python src/explainable_analysis.py
python src/wavelength_comparison.py

```
### Important Scientific Note

This is an exploratory, unsupervised analysis based on one infected wheat leaf sample. PCA identifies patterns of spectral variation but does not establish disease-specific biomarkers.

Further validation using independent infected and non-infected leaf samples is required before identifying reliable disease-related wavelengths or developing a classification model.

---
## 🖼️ Visual Results

### 1. SWIR Leaf Coordinate Inspection

This visualisation compares the leaf-coordinate mapping against the hyperspectral image.

![SWIR Leaf Coordinate Check](data/processed/SWIR_leaf_coordinate_check.png)

### 2. Maximum Spectral Value Locations

This plot displays the spatial locations of maximum-value measurements identified during the initial SWIR spectral quality investigation.

![SWIR Maximum Value Locations](data/processed/SWIR_maximum_value_locations.png)

<details>
<summary>📌 View initial SWIR inspection findings</summary>

- Image dimensions: 420 × 320 × 256
- Wavelength range: 964.18–2494.39 nm
- Extracted leaf pixels: 3,846
- Wavelength bands: 256
- Extracted measurements: 984,576
- Maximum-value measurements: 92
- Affected wavelength bands: 8

The maximum-value measurements are still under investigation. They have not been automatically removed or classified as invalid.

</details>

---


## Sample-Level EDA

**Analysis Date: 28 November 2026**

Exploratory Data Analysis was performed on the wheat-leaf sample description dataset to understand the distribution of samples, treatments, genotypes, pot sides and assessment confidence.

### Dataset Summary

| Metric | Result |
|---|---:|
| Total leaf records | 279 |
| Unique pots | 48 |
| Genotypes | 2 |
| Pot sides | 2 |
| Infected leaf records | 139 |
| Non-infected leaf records | 140 |
| High-confidence records | 246 |
| Low-confidence records | 33 |
| Missing values | 0 |
| Duplicate pot-side-leaf records | 0 |

### Visualizations

Five visualizations were generated:

- Treatment distribution
- Genotype distribution
- Pot-side distribution
- Assessment confidence distribution
- Leaves recorded per pot

The visualizations are stored in `docs/images/`:

- `sample_eda_treatment.png`
- `sample_eda_genotype.png`
- `sample_eda_side.png`
- `sample_eda_confidence.png`
- `sample_eda_leaves_per_pot.png`

### Generated Outputs

- `data/processed/sample_eda_summary.csv`
- `data/processed/sample_eda_leaves_per_pot.csv`

Implementation: `src/sample_eda.py`

### Important Data Interpretation

The 279 leaf records are nested within 48 pots and should not be treated as 279 independent plants. Any future leaf-level machine learning evaluation must account for this grouping, for example through pot-level grouped validation.

The confidence field represents assessment confidence, not disease severity. These metadata findings do not establish disease classification performance or spectral biomarkers.

---

## Acquisition Completeness Investigation

**Investigation Date: 28 November 2026**

An acquisition-completeness investigation was performed using the VNIR and SWIR acquisition metadata to understand missing sampling records across measurement dates, pot sides, treatments and genotypes.

### Overall Results

| Metric | VNIR | SWIR |
|---|---:|---:|
| Total groups | 144 | 144 |
| Empty acquisition cells | 552 | 552 |
| Technical NA values | 1 | 1 |
| Unexpected values | 0 | 0 |

### Key Findings

- Both sensors showed identical overall missing-value counts.
- The only technical NA was identified at DPI 10, side G, for non-infected EPO_67 samples.
- This group contained 8 numeric entries, 3 empty cells and 1 technical NA out of 12 pot records.
- Side D had no numeric acquisition entries from DPI 18 onward in the acquisition summary.
- The acquisition records showed missing entries across the investigated groups.

### Generated Reports

- `data/processed/acquisition_completeness_summary.csv`
- `data/processed/acquisition_completeness_by_group.csv`

### Important Data Interpretation

Empty acquisition cells and technical NA values are distinct conditions and should not be treated as interchangeable.

These reports describe metadata-level acquisition completeness. They do not confirm the availability of corresponding hyperspectral image files or spectral measurements.

The currently identified SWIR hyperspectral sample represents one infected leaf. Additional independent infected and non-infected hyperspectral samples with reliable metadata links are required before reliable supervised disease classification can be performed.

## SWIR Dataset-Wide Quality Assessment and Preprocessing

### 1. Dataset-Wide Quality Investigation

A dataset-wide SWIR quality assessment was performed using the available hyperspectral archive.

| Quality Assessment Metric | Result |
|---|---:|
| SWIR image folders processed | 95 |
| Leaf records assessed | 256 |
| Infected leaves | 128 |
| Non-infected leaves | 128 |
| Total leaf-pixel records | 912,825 |

### 2. Measurement Quality Findings

The investigation identified zero-valued and saturated spectral measurements across the assessed leaves.

- Zero measurements: 22,147
- Saturated measurements: 23,256
- ENVI ignore-value measurements: 0

Recurring quality issues were investigated across multiple wavelength bands and spatial positions.

The quality metrics were also compared between infected and non-infected groups. The observed quality rates were similar between the two groups.

### 3. Reproducible SWIR Spectral Preprocessing

A reproducible preprocessing pipeline was implemented in:

`src/spectral_preprocessing.py`

The script processes the extracted SWIR leaf spectral dataset and identifies flagged measurements:

- Zero values
- Saturation values (65535)
- ENVI ignore values (16383)

Flagged values are replaced using wavelength-wise valid median values in a separate output dataset. The original spectral measurements remain unchanged.

### 4. Preprocessing Results for the Investigated Leaf

| Metric | Result |
|---|---:|
| Leaf pixels | 3,846 |
| Spectral bands | 256 |
| Total measurements | 984,576 |
| Zero measurements | 6 |
| Saturated measurements | 92 |
| Ignore-value measurements | 0 |
| Total flagged measurements | 98 |
| Corrected measurements | 98 |

### 5. Reproducibility Validation

The newly implemented preprocessing script was compared against the previously generated quality-controlled dataset.

| Validation Metric | Result |
|---|---:|
| Original and reproduced dataset shapes | Identical |
| Correction log entries | 98 |
| Different spectral values | 0 |
| Maximum absolute difference | 0.0 |
| Metadata comparison | Identical |

The comparison confirmed that the script reproduces the earlier corrections exactly.

### 6. Generated Outputs

The preprocessing script generates:

- `SWIR_leaf_spectral_data_qc_reproduced.csv`
- `SWIR_correction_log.csv`
- `SWIR_preprocessing_quality_summary.csv`

These generated files are excluded from Git.

### Important Scientific Note

The median-replacement approach is currently exploratory. Exact reproduction confirms implementation consistency, but does not establish that median replacement is the scientifically optimal correction method.

The current spectral preprocessing example uses one leaf. Further validation across independent samples is required before extending the method to the complete dataset.

## ML Feasibility and Data Limitations

A feasibility review was conducted to assess whether the currently available data supports supervised machine learning for wheat disease classification.

The review documents the available hyperspectral samples, completed spectral analysis, data limitations and additional data required before reliable model training and evaluation.

**Important finding:** The currently identified SWIR hyperspectral image represents one infected leaf. Its pixels cannot be treated as independent plant samples. Therefore, reliable supervised disease classification cannot yet be validated.

For the detailed findings and recommended future ML workflow, see:

[ML Feasibility and Data Limitations Report](docs/ML_FEASIBILITY_AND_DATA_LIMITATIONS.md)

---
## 🧠 Explainable Machine Learning and Wavelength Reliability

**Analysis Date: 14 December 2026**

The project progressed from individual SWIR sample investigation to multi-leaf spectral extraction, supervised machine learning and explainable wavelength analysis.

### 1. Multi-Leaf Spectral Dataset

SWIR spectral measurements were extracted from the available hyperspectral dataset.

| Metric | Result |
|---|---:|
| Successfully processed leaves | 256 |
| Pixel-level spectral records | 912,825 |
| Spectral bands per pixel | 256 |
| Unique pots | 48 |
| Infected leaves | 128 |
| Non-infected leaves | 128 |
| Missing values in leaf-level dataset | 0 |

Three leaf files could not be processed because their corresponding SWIR cube/header files were unavailable.

### 2. Leaf-Level Dataset Preparation

Pixel-level spectral measurements were aggregated into mean spectral representations for each leaf.

- 256 leaf-level samples were prepared.
- Each leaf contains 256 spectral features.
- Treatment labels were associated using pot metadata.
- The resulting dataset contains 128 infected and 128 non-infected leaves.

### 3. Random Forest Classification

A Random Forest classifier was trained using 256 spectral features.

| Evaluation Metric | Holdout Result |
|---|---:|
| Accuracy | 68.00% |
| Balanced Accuracy | 64.89% |

The holdout split was performed by pot to prevent leaves from the same pot appearing in both training and testing sets.

### 4. SHAP Explainability

SHAP (SHapley Additive exPlanations) was used to investigate the influence of spectral wavelengths on model predictions.

Two important wavelengths identified in the analysis were:

- 1972.32 nm
- 2440.38 nm

Visual results:

**SHAP Summary Plot**

![SHAP Summary](docs/images/shap_summary.png)

**SHAP Feature Importance**

![SHAP Importance](docs/images/shap_importance.png)

SHAP explains how features influence the trained model's predictions. These results do not establish causal relationships or confirmed biological biomarkers.

### 5. Pot-Wise Grouped Cross-Validation

Five-fold Stratified Group Cross-Validation was performed using Pot_ID as the grouping variable.

| Metric | Mean Score |
|---|---:|
| Accuracy | 50.72% |
| Balanced Accuracy | 50.62% |
| F1-score | 49.72% |

No pot overlap was observed between training and validation sets in any fold.

The results indicate limited generalization to unseen pots, despite the higher initial holdout performance.

### 6. Wavelength Reliability Analysis

Previously identified sensor-quality concerns were used to flag 10 spectral bands.

A comparison was performed between the full 256-band dataset and a filtered 246-band dataset.

| Metric | All 256 Bands | Filtered 246 Bands |
|---|---:|---:|
| Mean Accuracy | 50.72% | 51.91% |
| Balanced Accuracy | 50.62% | 51.91% |
| Mean F1-score | 49.72% | 49.93% |

The filtered dataset showed a modest improvement. This does not prove that the remaining wavelengths are free from measurement errors or that they are biologically reliable.

### 7. Scientific Limitations

- The available hyperspectral measurements are leaf-level SWIR data.
- Leaves from the same pot are not independent biological samples.
- Grouped cross-validation indicates limited generalization.
- The identified wavelengths require further independent validation.
- The analysis does not establish disease-specific biomarkers or field-level forecasting capability.

### 8. Implementation Files

| File | Purpose |
|---|---|
| `src/prepare_leaf_level_dataset.py` | Leaf-level spectral aggregation |
| `src/train_test_split.py` | Pot-wise train/test split |
| `src/train_random_forest.py` | Random Forest classification |
| `src/shap_explainability.py` | SHAP interpretation |
| `src/grouped_cross_validation.py` | Five-fold grouped validation |
| `src/wavelength_reliability.py` | Wavelength quality flags |
| `src/grouped_cv_reliability_comparison.py` | Full vs filtered wavelength comparison |

Detailed reports:

- `docs/WAVELENGTH_RELIABILITY_ANALYSIS.md`
- `docs/ML_FEASIBILITY_AND_DATA_LIMITATIONS.md`
- `docs/DAILY_PROGRESS.md`

Generated datasets and trained model files are excluded from GitHub and must be recreated locally.
## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| NumPy | Numerical operations |
| Pandas | Dataset processing |
| Matplotlib | Data visualisation |
| Scikit-learn | PCA and spectral analysis |
| Spectral Python | Hyperspectral image inspection |
| VS Code | Development environment |
| Git | Version control |
| GitHub | Project repository |

---

## 📂 Project Structure

```text
TerraSpectra-AI/
│
├── data/
│   ├── raw/
│   │   ├── Data_description.csv
│   │   ├── SWIR_data.csv
│   │   ├── VNIR_data.csv
│   │   └── SWIR_sample/             # Local raw sample; Git-ignored
│   │
│   └── processed/
│       ├── SWIR_cleaned.csv
│       ├── SWIR_prepared.csv
│       ├── VNIR_cleaned.csv
│       ├── VNIR_prepared.csv
│       └── Generated spectral datasets  # Git-ignored
│
├── src/
│   ├── dataset_quality_report.py
│   ├── metadata_preprocessing.py
│   ├── sample_eda.py
│   ├── visualize_quality_report.py
│   ├── spectral_preprocessing.py
│   ├── explainable_analysis.py
│   └── wavelength_comparison.py
│
├── docs/
│   ├── images/
│   ├── DAILY_PROGRESS.md
│   └── ML_FEASIBILITY_AND_DATA_LIMITATIONS.md
│
├── main.py
├── inspect_raw.py
├── inspect_swir.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/sanjanamdinfo/TerraSpectra-AI.git
```

### Step 2: Open the project

```bash
cd TerraSpectra-AI
```

### Step 3: Install required libraries

```bash
python -m pip install numpy pandas matplotlib spectral scikit-learn
```

### Step 4: Run the metadata inspection and preparation script

```bash
python main.py
```

### Step 5: Inspect the SWIR sample

After placing the required local SWIR sample files in the expected folder, run:

```bash
python inspect_swir.py
```

This script performs SWIR image inspection, leaf-coordinate validation and spectral extraction for the available sample.

### Step 6: Run SWIR quality validation

```bash
python analyze_all_swir_bands.py
```

Additional validation scripts:

```bash
python check_swir_indexing.py
python validate_swir_coordinates.py
python analyze_zero_neighbours.py
python analyze_leaf_band_quality.py
```

---

## 🗺️ Future Roadmap

<details>
<summary>🔬 Phase 1 – Spectral Data Preparation</summary>

- [x] Dataset selection and collection
- [x] Sample-level metadata EDA
- [x] Acquisition completeness investigation
- [x] VNIR and SWIR acquisition missing-value analysis
- [x] Initial data organisation
- [x] SWIR hyperspectral image inspection
- [x] Leaf-coordinate validation
- [x] SWIR leaf-pixel spectral extraction for one sample
- [x] Export and validation of the SWIR spectral CSV
- [x] Dataset-wide SWIR quality assessment across 256 leaves
- [x] Zero and saturation measurement investigation
- [x] Treatment-wise spectral quality comparison
- [x] Spatial investigation of affected wavelength bands
- [x] Reproducible SWIR preprocessing pipeline for one leaf
- [x] Reproducibility validation of 98 corrected measurements
- [ ] Validate preprocessing across additional samples
- [ ] Complete SWIR spectral preprocessing
- [ ] VNIR spectral image inspection and preprocessing

</details>

<details>
<summary>📊 Phase 2 – Spectral Analysis</summary>

- [x] Initial SWIR spectral analysis for one leaf
- [x] Standard PCA analysis
- [x] SNV-PCA analysis
- [x] Exploratory PC1 wavelength importance analysis
- [x] Comparison of wavelength rankings between PCA approaches
- [ ] Analyse spectral signatures across independent samples
- [ ] Compare infected and non-infected spectral measurements
- [ ] Investigate disease-related wavelength patterns
- [ ] Perform and validate wavelength selection

</details>

<details>
<summary>🤖 Phase 3 – Machine Learning</summary>

- [ ] Prepare model-ready spectral datasets
- [ ] Establish independent biological sample-level validation
- [ ] Train disease classification models
- [ ] Compare model performance
- [ ] Evaluate classification results

</details>

<details>
<summary>🧠 Phase 4 – Explainable AI</summary>

- [ ] Integrate SHAP or suitable explainability methods
- [ ] Identify important spectral features using trained models
- [ ] Interpret individual model predictions
- [ ] Compare explanations across disease classes

</details>
## 🌟 Expected Outcome

The expected outcome is an explainable spectral intelligence system that aims to:

- Analyse hyperspectral wheat-leaf measurements.
- Investigate spectral differences between infected and non-infected samples.
- Identify and validate informative wavelengths associated with wheat disease.
- Develop machine learning models for disease classification.
- Provide interpretable predictions using Explainable AI.
- Support research into hyperspectral approaches for early wheat disease detection.

**Current limitation:** Disease classification and supervised model explainability remain future development tasks. The current PCA results are exploratory and are not confirmed disease biomarkers.

## 🌟 Expected Outcome

The expected outcome is an explainable spectral intelligence system that:

- Analyses hyperspectral wheat-leaf measurements.
- Distinguishes infected and non-infected samples.
- Identifies informative wavelengths.
- Provides interpretable machine learning predictions.
- Supports understanding of spectral patterns associated with wheat disease.

---
## 👩‍💻 Developer

<div align="center">

### Sanjana M D

**MCA Student | Aspiring Data Science Professional**

Passionate about Data Science, Machine Learning, Explainable AI and Web Development.

<br>

<a href="https://github.com/sanjanamdinfo">
  <img src="https://img.shields.io/badge/GitHub-Visit%20Profile-181717?style=for-the-badge&logo=github" alt="GitHub Profile">
</a>
&nbsp;
<a href="https://www.linkedin.com/in/sanjana-m-d-1bb256352/">
  <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin" alt="LinkedIn Profile">
</a>

</div>

---
## 👩‍💻 Project Information

**Project:** TerraSpectra-AI  
**Focus:** Explainable AI and Hyperspectral Image Analysis  
**Application:** Wheat Disease Detection  
**Project Type:** Individual Academic Project

---

<p align="center">
  <strong>🌱 Exploring Spectral Intelligence for Smarter Agriculture 🌱</strong>
</p>

<p align="center">
  <sub>Built with Python, Machine Learning and Explainable AI.</sub>
</p>