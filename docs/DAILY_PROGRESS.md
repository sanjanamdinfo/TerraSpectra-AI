# Daily Progress - November 21, 2026

## Project
TerraSpectra-AI: Hyperspectral Crop Disease Forecasting

## Objective
Inspect and validate the prepared VNIR and SWIR datasets.

## Completed Work

1. Inspected the VNIR cleaned dataset.
2. Inspected the VNIR prepared dataset.
3. Reviewed the preprocessing logic in `main.py`.
4. Reviewed the existing `validate_prepared_datasets.py` script.
5. Executed prepared dataset validation for VNIR and SWIR.
6. Verified treatment and genotype distributions.
7. Checked missing values, duplicate records, duplicate Pot IDs, and infinite values.
8. Generated the prepared dataset validation report.

## Validation Results

| Metric | VNIR | SWIR |
|---|---:|---:|
| Samples | 48 | 48 |
| Columns | 39 | 39 |
| Missing values | 553 | 553 |
| Duplicate rows | 0 | 0 |
| Duplicate Pot IDs | 0 | 0 |
| Infinite values | 0 | 0 |
| Completely empty columns | 3 | 3 |

## Sample Distribution

- Infected: 24
- Non-infected: 24
- EPO_67: 24
- EPO_68: 24

Both datasets have equal treatment and genotype distributions.

## Observations

The following acquisition columns contain no recorded values:

- DPI_18_D
- DPI_19_D
- DPI_20_D

The missing acquisition values require interpretation using the original acquisition records.

The validation covers prepared metadata tables, not the actual hyperspectral image measurements.

## Files Inspected

- `main.py`
- `validate_prepared_datasets.py`
- `data/processed/VNIR_cleaned.csv`
- `data/processed/VNIR_prepared.csv`
- `data/processed/SWIR_prepared.csv`

## Generated Report

- `data/processed/prepared_dataset_validation.csv`

## Git Status

- Branch: `main`
- Working tree was clean after validation.
- No existing preprocessing code was modified.

## Next Steps

1. Investigate the missing acquisition values.
2. Review the original acquisition records.
3. Continue the planned hyperspectral data investigation.
---

# Daily Progress - November 22, 2026

## Objective

Investigate missing acquisition values in the prepared VNIR and SWIR datasets using the original dataset records and documentation.

## Initial Status

- Repository checked.
- Main branch synchronized with GitHub.
- Working tree clean.

## Work Status

- Missing acquisition investigation started.

## Next Steps

1. Inspect original dataset documentation.
2. Investigate missing acquisition records.
3. Document findings based on available evidence.
# Daily Progress - November 22, 2026

## Objective

Investigate missing acquisition values in the prepared VNIR and SWIR datasets using the original acquisition records and dataset documentation.

## Work Completed

### 1. Original Dataset Inspection
- Inspected the original `VNIR_data.csv` and `SWIR_data.csv` files.
- Used `cp1252` encoding to read the original CSV files correctly.
- Confirmed that both datasets contain 48 pot records and 18 acquisition dates.

### 2. Missing Acquisition Investigation
- Checked DPI 18, DPI 19 and DPI 20 on side D in both original datasets.
- Confirmed that these columns are empty for all 48 pots.
- Verified that these empty cells are also present in the original records.

### 3. Technical Malfunction Investigation
Identified the following explicit `NA` entries:

| Dataset | Pot | Genotype | Treatment | DPI | Side | Status |
|---|---|---|---|---|---|---|
| VNIR | 47 | EPO_67 | Non-infected | 10 | G | Technical malfunction |
| SWIR | 23 | EPO_67 | Non-infected | 10 | G | Technical malfunction |

### 4. Documentation Verification
The original dataset documentation specifies:
- Empty cells indicate no HSI acquisition due to sampling.
- `NA` indicates missing data due to a technical malfunction.

## Conclusion

The investigation confirmed that the three entirely empty acquisition columns in both prepared datasets originate from the original acquisition records. The identified technical-malfunction entries were also verified in the original files.

No raw datasets or preprocessing code were modified during this investigation.

## Next Steps

1. Review the implications of the confirmed missing acquisition values.
2. Continue the hyperspectral data investigation based on the available project data.
# Daily Progress - November 23, 2026

## Objective

Validate the prepared VNIR and SWIR datasets and investigate differences between the two sensor datasets.

## Work Completed

### 1. Prepared Dataset Validation
- Compared the prepared VNIR and SWIR datasets.
- Confirmed that both datasets contain 48 pot records and 39 columns.
- Verified that there are no duplicate Pot IDs.
- Confirmed that Pot IDs, genotype information and treatment labels match between the datasets.

### 2. VNIR and SWIR Differences
- Identified 12 different acquisition-count cells between the prepared datasets.
- Investigated the differences in Pots 13, 20, 23, 25 and 47.
- Compared the identified records with the original raw VNIR and SWIR datasets.
- Confirmed that the differences were already present in the original source records.

### 3. Cleaned-to-Prepared Dataset Validation
- Reproduced the filtering performed by the preparation pipeline.
- Compared the expected results against the saved prepared datasets.
- Validated dataset dimensions, column names, Pot IDs, genotype, treatment, acquisition counts and missing-value patterns.
- Confirmed exact content matches for both VNIR and SWIR after normalizing Pot IDs.

## Conclusion

Both prepared datasets correctly preserve the corresponding cleaned datasets after the preparation filtering.

The identified VNIR and SWIR acquisition-count differences originate from the original raw records. No preprocessing code or dataset modifications were required during this investigation.

# Daily Progress - November 24, 2026

## Objective

Investigate and correct the VNIR and SWIR metadata preprocessing workflow and validate the cleaned and prepared datasets.

## Work Completed

### 1. Original Dataset Investigation
- Investigated the seven additional blank and explanatory rows in both cleaned metadata datasets.
- Examined the original Git commit and identified that the original raw-to-cleaned preprocessing script was missing.
- Verified that both raw datasets contain 48 actual plant records.

### 2. Metadata Preprocessing Implementation
- Created `src/metadata_preprocessing.py`.
- Implemented reproducible preprocessing for both VNIR and SWIR metadata.
- Removed blank and explanatory rows using Pot, Genotype and Treatment identification fields.
- Preserved legitimate missing acquisition values.
- Generated corrected cleaned datasets containing 48 plant records and 39 columns each.

### 3. Prepared Dataset Regeneration
- Executed `main.py` to regenerate the prepared VNIR and SWIR datasets.
- Confirmed 24 infected and 24 non-infected samples in each dataset.
- Confirmed 24 samples each for genotypes EPO_67 and EPO_68.

### 4. Final Dataset Validation
Compared both cleaned datasets against their corresponding original raw datasets.

| Validation | VNIR | SWIR |
|---|---|---|
| Shape matches | PASS | PASS |
| Column names match | PASS | PASS |
| Exact content matches | PASS | PASS |
| Missing-value patterns match | PASS | PASS |

## Conclusion

Successfully implemented a reproducible metadata preprocessing script for VNIR and SWIR datasets.

Both cleaned datasets now contain exactly 48 valid plant records. All original acquisition values and missing-value patterns are preserved.

Final validation confirmed exact content matches between the cleaned datasets and their corresponding raw source records.

## Next Steps

1. Continue hyperspectral spectral data preparation.
2. Proceed with the next stages of the existing project workflow.

# Daily Progress - November 25, 2026

## Objective

Investigate VNIR and SWIR acquisition-count differences and verify consistency between the two sensor datasets.

## Work Completed

### 1. Cross-Sensor Dataset Comparison
- Compared the prepared VNIR and SWIR datasets.
- Confirmed that both datasets contain 48 pot records and 39 columns.
- Verified that Pot IDs, genotype information and treatment labels match.
- Identified 12 differing acquisition-count cells across Pots 13, 20, 23, 25 and 47.

### 2. Raw Dataset Verification
- Traced all 12 differences back to the original raw VNIR and SWIR datasets.
- Confirmed that the differences were already present in the source records.
- Identified 10 numeric count differences and 2 differences in missing-value status.
- Confirmed that the two missing entries correspond to previously identified technical-malfunction records.

### 3. Acquisition Structure Validation
- Compared the original VNIR and SWIR acquisition date headers.
- Confirmed that both datasets contain the same 18 acquisition dates.
- Verified that both G and D side columns are present for every acquisition date.
- Confirmed that each sensor has 36 acquisition-count measurement columns.

### 4. Leaf Identification Documentation Investigation
- Examined `Data_description.csv` to understand the documented leaf identification structure.
- Confirmed that G represents the left side and D represents the right side of a pot.
- Identified the documented range of 1 to 3 wheat leaves per pot side.
- Compared documented leaf counts with the differing acquisition counts.
- Determined that the documentation does not provide sensor-specific, date-specific acquisition counts, so it cannot explain the numeric differences conclusively.

## Conclusion

The VNIR and SWIR datasets have matching acquisition structures, but 12 acquisition-count cells differ between the sensors.

All identified differences were verified against the original raw datasets. The numeric differences are source-data differences, and their underlying cause remains undetermined.

No raw datasets, processed datasets or preprocessing scripts were modified during this investigation.
# Daily Progress - November 26, 2026

## Objective

Validate SWIR leaf-pixel coordinates and extract spectral measurements for the identified leaf region.

## Work Completed

### 1. SWIR Coordinate Validation
- Investigated the leaf-pixel coordinate mapping using the SWIR hyperspectral image.
- Compared both possible coordinate orientations through visual inspection.
- Confirmed that X represents image rows and Y represents image columns.
- Validated the coordinate mapping against the visible leaf region.

### 2. SWIR Spectral Data Extraction
- Extracted spectral measurements for all 3,846 identified leaf pixels.
- Extracted all 256 wavelength-band measurements for each pixel.
- Generated wavelength-based column names in nanometres.
- Added Pixel_ID, X and Y columns to preserve pixel identification and spatial coordinates.

### 3. Exported Dataset Validation
- Generated `data/processed/SWIR_leaf_spectral_data.csv`.
- Confirmed that the exported dataset contains 3,846 rows and 259 columns.
- Verified that the dataset contains 256 spectral measurement columns and 3 pixel-identification columns.
- Confirmed that no NaN or infinite measurements were present.

### 4. GitHub Version Control
- Updated `.gitignore` to exclude the generated spectral CSV.
- Committed the extraction functionality as `a3df2e3`.
- Successfully pushed the commit to the GitHub main branch.

## Conclusion

Successfully extracted and validated the SWIR leaf-pixel spectral dataset containing 3,846 pixels and 256 wavelength measurements per pixel.

The extraction functionality is committed and available in the GitHub repository. The generated CSV remains locally available and excluded from version control.

# Daily Progress - November 27, 2026

## Objective

Investigate SWIR spectral data quality, perform quality-controlled preprocessing, and compare Standard PCA and SNV-based PCA for exploratory wavelength importance analysis.

## Work Completed

### 1. Spectral Data Quality Investigation
- Inspected all 3,846 extracted leaf-pixel spectra across 256 wavelength bands.
- Identified 6 zero measurements and 92 suspicious maximum-intensity measurements with a value of 65535.
- Verified representative suspicious measurements against the original ENVI hyperspectral image.
- Confirmed that the original header specifies 16383 as the ignore value.
- Investigated the spatial distribution of suspicious measurements and identified 95 unique affected pixels.

### 2. Spectral Quality Control
- Preserved the original extracted spectral dataset.
- Created a separate quality-controlled dataset using wavelength-wise median replacement for the 98 suspicious measurements.
- Verified that the corrected dataset retains the original dimensions and pixel coordinates.
- Confirmed that no zero or 65535 measurements remain in the corrected dataset.
- Confirmed that no missing or infinite values were introduced.

### 3. Standard PCA Analysis
- Installed and used scikit-learn for principal component analysis.
- Applied StandardScaler to the wavelength measurements before PCA.
- Obtained 95.275% explained variance from the first principal component.
- Generated scree and cumulative explained-variance plots.
- Extracted PC1 wavelength loadings and generated a wavelength importance ranking.

### 4. SNV Preprocessing and PCA
- Applied Standard Normal Variate (SNV) transformation independently to each pixel spectrum.
- Performed PCA on the SNV-transformed data.
- Obtained 69.386% explained variance from the first principal component.
- Generated SNV PCA scree and cumulative explained-variance plots.
- Extracted SNV-based PC1 wavelength loadings and generated a second wavelength importance ranking.

### 5. Wavelength Importance Comparison
- Compared the top 20 wavelength rankings from Standard PCA and SNV PCA.
- Identified no common wavelengths between the two top-20 lists.
- Calculated a wavelength-wise correlation of -0.391 between the absolute PC1 loading magnitudes.
- Observed that wavelength importance rankings are sensitive to the preprocessing approach.

### 6. Extreme SNV Value Investigation
- Identified a maximum SNV value of 15.4783 at Pixel 3788, coordinates (150, 296), and wavelength 1588.27 nm.
- Investigated the corresponding original hyperspectral image measurement.
- Confirmed that the original measurement was 65535 and that the quality-controlled dataset contained its median replacement value of 3391.
- Established that the extreme original measurement was not introduced during CSV extraction.

## Key Results

| Metric | Result |
|---|---:|
| Leaf pixels | 3,846 |
| Spectral bands | 256 |
| Suspicious zero measurements | 6 |
| Suspicious maximum measurements | 92 |
| Total corrected measurements | 98 |
| Standard PCA PC1 variance | 95.275% |
| SNV PCA PC1 variance | 69.386% |
| Common top-20 wavelengths | 0 |
| Wavelength-wise loading correlation | -0.391 |

## Conclusion

Completed an initial SWIR spectral quality investigation and generated a separate quality-controlled spectral dataset.

Performed exploratory PCA using both standardization and SNV preprocessing. The comparison showed substantial differences in the resulting wavelength importance rankings.

The identified suspicious measurements were investigated against the original hyperspectral image. Their exact physical causes remain unconfirmed.

The PCA and wavelength importance results are exploratory findings from one infected leaf sample. Additional independent infected and non-infected samples are required before identifying disease-specific wavelengths or validating classification performance.

## Next Steps

1. Investigate the availability of additional hyperspectral samples.
2. Review the generated PCA and wavelength importance plots.
3. Assess the stability of wavelength importance across additional samples.
4. Continue developing the explainable spectral analysis workflow.
## Additional Explainability Work — November 27, 2026

### Completed

- Created `src/explainable_analysis.py` to automate Standard PCA and SNV-PCA analysis.
- Generated explained variance reports and PC1 wavelength importance rankings.
- Generated PCA pixel-score datasets for both preprocessing methods.
- Created individual PCA visualizations, including scree plots, cumulative variance plots, and PC1 loading profiles.
- Created `src/wavelength_comparison.py` to compare wavelength importance across Standard PCA and SNV-PCA.
- Generated a complete wavelength comparison plot and a top-20 wavelength comparison plot.
- Verified that both Python scripts compile successfully.
- Updated `.gitignore` to exclude generated analysis outputs.

### Key Findings

- Standard PCA PC1 explained variance: 95.275%.
- SNV-PCA PC1 explained variance: 69.386%.
- Absolute PC1 loading correlation between the two methods: -0.391.
- No common wavelengths in the respective top-20 rankings.

### Scientific Limitation

These results represent unsupervised spectral variance analysis from one infected leaf sample. PCA loading importance does not establish disease-specific biomarkers. Further validation using independent infected and non-infected leaf samples and supervised model evaluation is required.

## Sample-Level Exploratory Data Analysis — November 28, 2026

### Completed

- Created `src/sample_eda.py` to automate sample-level exploratory data analysis using `data/raw/Data_description.csv`.
- Analysed 279 leaf records collected from 48 pots across two wheat genotypes.
- Examined the distribution of infected and non-infected leaf records.
- Analysed leaf distribution by genotype and pot side (G/D).
- Examined infection-confidence levels.
- Analysed the number of leaf records available per pot.
- Generated five EDA visualizations and saved them in `docs/images/`.
- Generated `sample_eda_summary.csv` and `sample_eda_leaves_per_pot.csv` in `data/processed/`.
- Verified that the cleaned metadata contains no missing values or duplicate pot-side-leaf combinations.

### Key Findings

- Total leaf records: 279.
- Unique pots: 48.
- Unique genotypes: 2 (EPO_67 and EPO_68).
- Infected records: 139.
- Non-infected records: 140.
- High-confidence records: 246.
- Low-confidence records: 33.
- Duplicate pot-side-leaf records: 0.
- Missing values: 0.

### Scientific and Methodological Considerations

The 279 leaf records are nested within 48 pots and should not be treated as 279 independent experimental samples. Future machine learning evaluation should use pot-level grouping to reduce data leakage between training and testing sets.

The confidence level represents the confidence assigned to the infection assessment; it is not a disease severity score.

This analysis describes the available sample metadata and does not establish disease classification performance or disease-specific spectral biomarkers.

## Acquisition Completeness Investigation — November 28, 2026

### Work Completed

- Reviewed `acquisition_completeness_summary.csv` and `acquisition_completeness_by_group.csv`.
- Compared acquisition records across VNIR and SWIR sensors.
- Examined acquisition completeness across 48 pots, two wheat genotypes, two treatments, and both pot sides (G/D).
- Identified empty acquisition cells, technical missing values, and unexpected values.
- Located the technical missing-value group at DPI 10, side G, for non-infected EPO_67 samples.

### Key Findings

| Metric | VNIR | SWIR |
|---|---:|---:|
| Total groups | 144 | 144 |
| Empty acquisition cells | 552 | 552 |
| Technical NA values | 1 | 1 |
| Unexpected values | 0 | 0 |

- Both sensors showed identical overall missing-value counts.
- The only technical NA occurred at DPI 10, side G, for non-infected EPO_67 samples.
- This group contained 8 numeric entries, 3 empty cells, and 1 technical NA out of 12 pot records.
- Side D had no numeric acquisition entries from DPI 18 onward in the summary.

### Data Interpretation

Empty acquisition cells and technical NA values are distinct and should not be treated as interchangeable.

The acquisition tables describe metadata-level sampling completeness. They do not establish the availability of corresponding hyperspectral image files or spectral measurements.

The currently identified SWIR hyperspectral sample represents one infected leaf. Additional independent infected and non-infected hyperspectral samples with reliable metadata links are required before supervised disease classification can be performed reliably.

## ML Feasibility and Data Limitations — November 29, 2026

### Work Completed

- Reviewed the available raw and processed project datasets.
- Inspected the existing metadata preprocessing and explainable spectral analysis scripts.
- Checked the Python files for existing supervised machine learning implementation.
- Investigated whether the available hyperspectral samples support reliable disease classification.
- Created `docs/ML_FEASIBILITY_AND_DATA_LIMITATIONS.md`.
- Updated the README with a summary and link to the feasibility report.

### Key Findings

- Only one SWIR hyperspectral image sample was identified in the available raw data.
- The identified SWIR sample represents one infected leaf and contains 3,846 leaf pixels across 256 wavelength bands.
- No VNIR hyperspectral image cube was identified in the available raw files.
- Existing spectral analysis uses PCA on Standard-scaled and SNV-transformed data.
- Standard PCA PC1 explained 95.275% of variance.
- SNV-PCA PC1 explained 69.386% of variance.
- The correlation between the absolute PC1 loading profiles was -0.391.
- The two approaches had no common wavelengths in their respective top-20 rankings.

### Scientific Considerations

Pixels extracted from one leaf are not independent plant samples. Therefore, they cannot be treated as independent observations for reliable disease classification.

PCA is an unsupervised analysis method. Its wavelength loadings do not independently establish disease biomarkers or classification performance.

Additional independent infected and non-infected hyperspectral samples with reliable metadata links are required before supervised model training and evaluation can be validated.

### Current Status

The feasibility investigation and documentation are complete. Supervised disease classification and model evaluation remain pending sufficient independent spectral data.

## December 2, 2026 - SWIR Data Investigation

### Work Completed

- Investigated the SWIR spectral extraction process in inspect_swir.py.
- Verified that the extracted spectral dataset contains 3,846 pixel records and 256 wavelength bands.
- Confirmed that the original leaf coordinate file contains 3,846 unique coordinates with no duplicates.
- Verified the metadata for Pot 01, Side D, Leaf 1: genotype EPO_68, infected treatment, confidence level 1.
- Inspected the VNIR and SWIR acquisition tables and confirmed that they describe acquisition counts rather than spectral measurements.
- Searched the project and found only one local SWIR hyperspectral image cube and no additional hyperspectral image files.
- Located the original public wheat hyperspectral dataset on Recherche Data Gouv.

### Key Findings

- The currently extracted spectra represent one infected leaf, not independent plant samples.
- The pixel-level spectral CSV retains coordinates but does not include leaf metadata columns.
- Disease-specific supervised analysis requires additional labelled infected and non-infected spectral samples.

### Dataset Acquisition

- Started downloading the public SWIR archive 20210311.zip (approximately 4.3 GB).
- Download was still in progress; extraction and validation have not yet been performed.

### Current Status

The local single-leaf SWIR sample and its metadata association have been investigated. Additional SWIR data acquisition is underway. No disease-specific wavelength conclusions are claimed from the current single-leaf PCA analysis.

## December 3, 2026

### Work Completed

- Continued investigation of the complete SWIR hyperspectral dataset.
- Tested spectral extraction using the 01_D_leaf1 sample.
- Identified 92 saturated measurements (65535) across 8 wavelength bands.
- Identified 6 zero measurements across 5 wavelength bands.
- Investigated the spatial distribution of saturated pixels.
- Generated and inspected a spatial distribution plot.
- Confirmed that saturation occurs across all 420 image rows at the eight affected Y-coordinate and wavelength combinations.
- Investigated the relationship between saturated pixels, image coordinates and spectral bands.

### Key Findings

- Saturation is spatially structured rather than randomly distributed.
- Each affected Y-coordinate corresponds to a specific saturated wavelength band.
- The saturation pattern is present across the full hyperspectral image, not only within the selected leaf.
- The quality-control strategy is still under investigation.

### Pending Work

- Investigate zero measurements across the full image.
- Finalise the spectral quality-control strategy.
- Validate the quality-control approach before extracting all 259 leaves.

## December 6, 2026 – SWIR Quality Investigation

### Work Completed

- Continued hyperspectral image quality investigation using the second SWIR image, `02_D`.
- Verified the image cube and corresponding leaf coordinate file.
- Investigated zero measurements across the full image and selected leaf region.
- Analyzed zero-value distribution across 3,148 pixels in `02_D_leaf1`.
- Identified 162 zero measurements across 131 leaf pixels.
- Identified 82 saturated measurements (`65535`) across 8 wavelength bands.
- Checked for ignore-value measurements (`16383`) and found none inside the selected leaf.
- Identified 212 unique leaf pixels affected by zero or saturated measurements.
- Found one pixel containing both zero and saturated measurements.
- Compared the quality findings with the previously investigated `01_D_leaf1` sample.

### Key Findings

- Zero-value measurements vary considerably between the two investigated leaves.
- Saturation was observed in the same eight wavelength bands in both selected leaf samples.
- The second leaf contains more zero-value measurements than the first.
- Quality issues must be evaluated within actual leaf regions rather than relying only on full-image statistics.

### Pending Work

- Investigate additional representative SWIR images and leaf samples.
- Evaluate the distribution of zero, saturated and ignore values across more samples.
- Finalise and validate the spectral quality-control strategy.
- Apply validated quality checks before large-scale spectral extraction.
- Continue preparation for supervised disease analysis and model evaluation.
## December 6, 2026 – Dataset-Wide SWIR Quality Assessment

### Work Completed

- Created `src/dataset_quality_report.py` to automate quality assessment across available SWIR hyperspectral images.
- Processed 95 SWIR image folders and extracted spectral quality information from 256 leaf samples.
- Generated leaf-level and wavelength-level quality reports.
- Created `src/visualize_quality_report.py` to visualize zero and saturated measurements across all 256 wavelength bands.
- Generated two quality graphs:
  - `docs/images/swir_zero_quality.png`
  - `docs/images/swir_saturation_quality.png`
- Updated the visualization to include all 256 wavelength bands, including bands without recorded quality issues.

### Key Findings

| Metric | Result |
|---|---:|
| Processed leaf samples | 256 |
| Processed image folders | 95 |
| Total leaf-pixel observations | 912,825 |
| Zero measurements | 22,147 |
| Saturated measurements (65535) | 23,256 |
| Ignore measurements (16383) | 0 |

- Zero measurements were concentrated mainly around 964 nm and the upper SWIR wavelength range (2440–2494 nm).
- Saturated measurements were repeatedly observed in eight wavelength bands: 74, 87, 90, 92, 104, 121, 125 and 255.
- All eight saturation-affected bands were observed across the 256 processed leaf samples.
- No ignore-value measurements were found inside the processed leaf regions.

### Data Availability Limitation

- Three leaf coordinate files belonging to `18_D` could not be spectrally assessed because the corresponding hyperspectral image cube and header files were missing.
- Therefore, the quality report covers 256 of the 259 available leaf coordinate files.

### Current Status

Dataset-wide SWIR quality assessment and visualization have been completed for the available image cubes.

The original spectral measurements have not been modified. A final quality-control strategy for handling zero and saturated measurements is still pending scientific evaluation.

## December 7, 2026 – Detailed SWIR Quality Analysis

### Work Completed

- Analysed zero and saturated measurements across 256 processed SWIR leaf samples.
- Calculated the percentage of leaf pixels affected by zero and saturated measurements.
- Identified the 10 leaf samples with the highest percentages of zero-affected pixels.
- Investigated wavelength-specific zero measurements across the complete processed dataset.
- Calculated saturation percentages for the eight recurring saturation-affected wavelength bands.

### Pixel-Level Quality Findings

| Metric | Mean | Median | Maximum |
|---|---:|---:|---:|
| Pixels affected by zeros | 1.892% | 1.193% | 13.918% |
| Pixels affected by saturation | 2.553% | 2.551% | 3.339% |

- Zero-affected pixel percentages varied considerably between leaf samples.
- Saturation-affected pixel percentages were relatively consistent.
- `33_G_leaf2` had the highest zero-affected pixel percentage at 13.918%.

### Wavelength-Level Zero Analysis

The highest zero counts were concentrated around the first and upper spectral boundaries.

| Band | Wavelength (nm) | Zero measurements |
|---:|---:|---:|
| 0 | 964.18 | 5,085 |
| 254 | 2488.39 | 1,999 |
| 255 | 2494.39 | 1,749 |
| 253 | 2482.39 | 1,471 |
| 252 | 2476.39 | 1,262 |
| 251 | 2470.39 | 1,160 |
| 250 | 2464.38 | 1,075 |
| 246 | 2440.38 | 869 |

- Band 0 had zero measurements in 238 processed leaves.
- Band 255 had zero measurements in all 256 processed leaves.
- Zero measurements were concentrated around 964 nm and 2440–2494 nm.

### Wavelength-Level Saturation Analysis

Eight wavelength bands showed recurring saturation measurements (`65535`) across all 256 processed leaves.

| Band | Wavelength (nm) | Saturated measurements |
|---:|---:|---:|
| 255 | 2494.39 | 3,078 |
| 121 | 1690.28 | 2,999 |
| 125 | 1714.28 | 2,942 |
| 87 | 1486.25 | 2,849 |
| 104 | 1588.27 | 2,849 |
| 74 | 1408.24 | 2,848 |
| 90 | 1504.25 | 2,846 |
| 92 | 1516.26 | 2,845 |

- All eight bands contained saturation measurements in all 256 processed leaves.
- Band 255 had the highest saturation count.
- Saturation percentages ranged from approximately 0.312% to 0.337% when calculated relative to the total 912,825 leaf-pixel observations.

### Current Status

- Detailed pixel-level and wavelength-level SWIR quality analysis completed for the 256 assessable leaves.
- Identified wavelength regions with recurring zero measurements and saturation.
- Original hyperspectral measurements remain unchanged.
- No wavelength bands or leaf samples have been removed.
- A scientifically justified strategy for handling flagged measurements is still pending.

### Next Steps

- Investigate the spectral behaviour of affected wavelength bands.
- Evaluate appropriate handling of zero and saturated measurements.
- Develop and validate a separate quality-controlled dataset while preserving the original measurements.
- Continue preparing the spectral data for explainable machine-learning analysis.

## December 8, 2026 – SWIR Quality Comparison by Treatment and Confidence

### 1. Quality Comparison: Infected vs Non-infected Leaves

Compared zero-affected and saturation-affected pixel percentages across 256 assessable SWIR leaves.

| Treatment | Leaves | Mean zero-affected (%) | Median zero-affected (%) | Mean saturation-affected (%) | Median saturation-affected (%) |
|---|---:|---:|---:|---:|---:|
| Infected | 128 | 1.9064 | 1.2075 | 2.5434 | 2.5505 |
| Non-infected | 128 | 1.8776 | 1.1820 | 2.5621 | 2.5528 |

- Both treatment groups showed similar zero and saturation quality measurements.
- No obvious large quality imbalance was observed between infected and non-infected leaves.

### 2. Quality Comparison by Annotation Confidence

Compared SWIR quality measurements between high-confidence (level 1) and low-confidence (level 2) annotations.

| Confidence level | Leaves | Mean zero-affected (%) | Median zero-affected (%) | Mean saturation-affected (%) | Median saturation-affected (%) |
|---|---:|---:|---:|---:|---:|
| High (1) | 223 | 1.8964 | 1.2186 | 2.5546 | 2.5542 |
| Low (2) | 33 | 1.8620 | 0.9604 | 2.5403 | 2.5279 |

- Quality measurements were similar across both confidence groups.
- Annotation confidence represents confidence in the leaf annotation, not disease severity or spectral quality.

### 3. Saturation Comparison by Treatment at Affected Wavelengths

All eight recurring saturation bands contained saturation measurements in all 128 infected and all 128 non-infected leaves.

| Band | Wavelength (nm) | Infected saturation (%) | Non-infected saturation (%) |
|---:|---:|---:|---:|
| 74 | 1408.24 | 0.3104 | 0.3136 |
| 87 | 1486.25 | 0.3108 | 0.3134 |
| 90 | 1504.25 | 0.3088 | 0.3147 |
| 92 | 1516.26 | 0.3108 | 0.3125 |
| 104 | 1588.27 | 0.3110 | 0.3132 |
| 121 | 1690.28 | 0.3270 | 0.3301 |
| 125 | 1714.28 | 0.3233 | 0.3213 |
| 255 | 2494.39 | 0.3386 | 0.3358 |

Percentages were calculated using the total leaf-pixel count within each treatment group.

### 4. Interpretation

- Saturation was observed in both treatment groups across all eight affected bands.
- Treatment-wise saturation percentages were relatively similar.
- Band 255 showed the highest saturation percentage in both groups.
- The current descriptive analysis does not establish these saturation patterns as disease-specific indicators.
- No evidence from these comparisons justifies automatically removing the eight affected bands.

### 5. Current Status

- Completed treatment-wise SWIR quality comparison.
- Completed confidence-wise SWIR quality comparison.
- Completed treatment-wise saturation comparison for eight affected bands.
- Original spectral measurements remain unchanged.
- No bands or samples have been removed.
- Quality-control and correction strategy remains under investigation.

### Next Steps

- Investigate the spectral behaviour of affected wavelengths.
- Evaluate suitable handling of zero and saturated measurements.
- Develop a separate quality-controlled dataset after validating the correction strategy.
- Continue preparing spectral data for explainable machine-learning analysis.

### Band 74 Spatial Quality Investigation

- Compared the SWIR `01_D` and `01_G` acquisitions at Band 74 (1408.241391 nm).
- Identified a saturated spatial row at Y = 300 in both acquisitions.
- Identified 23 zero-valued pixels at Y = 301 in `01_D`.
- Identified 381 zero-valued pixels at Y = 301 in `01_G`, forming a continuous region from X = 39 to X = 419.
- Confirmed that neighbouring Bands 73 and 75 contain nonzero measurements at the inspected boundary coordinates.
- Compared the same spatial positions in both acquisitions and observed that the zero-valued region is specific to `01_G` in this comparison.
- Inspected adjacent spatial rows Y = 300 and Y = 302 to distinguish saturation, zero measurements and nonzero measurements.

**Current observation:** Band 74 exhibits a spatially localized, acquisition-specific data-quality anomaly. Its physical cause remains undetermined. Original raw measurements have been preserved without modification.

**Next steps:**
- Investigate the spatial patterns in other affected bands.
- Evaluate appropriate quality-control flags for zero and saturated measurements.
- Preserve original measurements and validate any proposed quality-control strategy separately.

## December 9, 2026 – Reproducible SWIR Spectral Preprocessing

### 1. Preprocessing Implementation

- Created `src/spectral_preprocessing.py` to make the SWIR spectral quality-control procedure reproducible.
- Loaded the original single-leaf spectral dataset containing 3,846 pixels and 256 wavelength bands.
- Identified zero, saturation (65535), and ignore-value (16383) measurements.
- Implemented wavelength-wise median replacement using valid measurements from each wavelength.
- Preserved the original spectral dataset without modification.
- Generated a separate corrected dataset, a measurement-level correction log, and a wavelength-wise quality summary.

### 2. Quality Assessment

| Measurement | Count |
|---|---:|
| Total spectral measurements | 984,576 |
| Zero measurements | 6 |
| Saturated measurements (65535) | 92 |
| Ignore-value measurements (16383) | 0 |
| Total flagged measurements | 98 |
| Measurements remaining flagged after preprocessing | 0 |

### 3. Reproducibility Validation

- Compared the newly generated corrected dataset against the previously available QC dataset.
- Both datasets contained 3,846 rows and 259 columns.
- All 98 correction-log entries were reproduced.
- Number of differing spectral values: 0.
- Maximum absolute difference: 0.0.
- Pixel identifiers and coordinate metadata were identical.

**Result:** The new preprocessing implementation reproduced the previous QC dataset exactly.

### 4. Generated Outputs

- `data/processed/SWIR_leaf_spectral_data_qc_reproduced.csv`
- `data/processed/SWIR_correction_log.csv`
- `data/processed/SWIR_preprocessing_quality_summary.csv`

Generated CSV outputs are excluded from Git to avoid committing derived datasets.

### 5. Scientific Considerations

- Median replacement is retained as an exploratory preprocessing method for reproducibility.
- Exact reproduction verifies implementation consistency, not scientific optimality.
- The correction strategy requires further evaluation before being treated as a validated spectral correction method.
- Original spectral measurements remain preserved.
- The current PCA analysis still represents pixels from one leaf and does not establish disease-specific wavelength importance or validated disease classification.

### 6. Current Status

- Implemented reproducible SWIR spectral preprocessing.
- Generated a measurement-level correction log.
- Generated a wavelength-wise quality summary.
- Successfully validated the new output against the previous QC dataset.
- Supervised disease classification remains pending sufficient independent labelled spectral samples.

## December 14, 2026 – Explainable Machine Learning and Wavelength Reliability

### 1. Leaf-Level Dataset Preparation

- Created `src/prepare_leaf_level_dataset.py` to aggregate pixel-level spectral measurements into leaf-level mean spectra.
- Processed 912,825 pixel observations.
- Generated a dataset containing 256 leaves and 256 spectral bands.
- Confirmed 48 unique pots, with 128 infected and 128 non-infected leaves.
- Verified that the generated leaf-level dataset contains no missing values.

### 2. Pot-Wise Model Evaluation

- Implemented `src/train_test_split.py` using group-based splitting.
- Ensured that leaves from the same pot were not shared between training and testing datasets.
- Trained a Random Forest baseline using 256 spectral bands.
- Achieved 68% accuracy and approximately 64.89% balanced accuracy on the initial holdout test set.

### 3. SHAP Explainability

- Created `src/shap_explainability.py`.
- Applied SHAP TreeExplainer to interpret Random Forest predictions.
- Generated wavelength importance results.
- Saved SHAP summary and importance visualizations in `docs/images/`.
- Identified influential wavelengths, including 1972.32 nm and 2440.38 nm.

### 4. Grouped Cross-Validation

- Created `src/grouped_cross_validation.py`.
- Implemented five-fold Stratified Group Cross-Validation using `Pot_ID`.
- Verified zero pot overlap between training and validation sets in every fold.

**Mean results:**

| Metric | Mean |
|---|---:|
| Accuracy | 50.72% |
| Balanced Accuracy | 50.62% |
| F1-score | 49.72% |

The grouped cross-validation results indicate limited generalization to unseen pots.

### 5. Wavelength Reliability Assessment

- Created `src/wavelength_reliability.py`.
- Combined Random Forest feature importance and SHAP wavelength importance.
- Compared influential wavelengths against previously identified SWIR quality concerns.
- Identified 10 quality-flagged wavelengths among the 256 spectral bands.
- Generated `wavelength_reliability_report.csv`.

### 6. Quality-Filtered Model Experiment

- Created `src/grouped_cv_reliability_comparison.py`.
- Compared a Random Forest model using all 256 wavelengths against a model using 246 wavelengths after excluding the 10 flagged bands.
- Applied the same five-fold pot-wise cross-validation strategy to both models.

| Metric | All 256 Bands | Filtered 246 Bands |
|---|---:|---:|
| Mean Accuracy | 50.72% | 51.91% |
| Mean Balanced Accuracy | 50.62% | 51.91% |
| Mean F1-score | 49.72% | 49.93% |

### 7. Interpretation and Limitations

- Quality filtering produced a modest improvement in classification metrics.
- The improvement does not establish strong model generalization.
- SHAP importance indicates prediction influence, not causal disease biomarkers.
- Quality flags indicate previously observed measurement concerns and do not prove that every measurement in a flagged band is invalid.
- Further validation using independent plant samples is necessary.

### 8. Generated Outputs

- `data/processed/leaf_level_dataset.csv`
- `data/processed/wavelength_reliability_report.csv`
- `data/processed/wavelength_reliability_cv_results.csv`

Generated datasets and experimental CSV outputs remain excluded from Git version control.

### Outcome

Completed a baseline explainable machine-learning workflow, pot-wise cross-validation, wavelength reliability assessment, and a quality-filtering sensitivity experiment.

The results provide an initial evaluation of hyperspectral disease classification while documenting the limitations in generalization and spectral data quality.