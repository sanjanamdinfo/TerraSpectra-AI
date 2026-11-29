# Machine Learning Feasibility and Data Limitations

## 1. Purpose

This report evaluates whether the currently available TerraSpectra-AI dataset is sufficient for reliable supervised machine learning for wheat disease classification.

The project investigates hyperspectral data analysis, explainable spectral patterns, and important wavelength identification for wheat disease research.

The purpose of this assessment is to distinguish completed spectral analysis from the additional data requirements for supervised disease classification.

## 2. Available Dataset

The current project contains the following data:

| Dataset component | Available information |
|---|---|
| Data description | Leaf-level metadata and sample information |
| Wheat genotypes | EPO_67 and EPO_68 |
| Treatments | Infected and Non-infected |
| Unique pots | 48 |
| Leaf records | 279 |
| Infected leaf records | 139 |
| Non-infected leaf records | 140 |
| SWIR hyperspectral image | One identified image sample |
| VNIR hyperspectral image | No image cube identified in the available raw files |

The prepared VNIR and SWIR metadata datasets contain 48 pots, with 24 infected and 24 non-infected pots.

The acquisition tables contain acquisition or leaf-count information. Their numeric entries are not spectral reflectance measurements.

## 3. Current Spectral Analysis

One SWIR hyperspectral image and its associated leaf-coordinate file are currently available.

The extracted leaf dataset contains:

- 3,846 pixel spectra.
- 256 wavelength bands.
- 984,576 spectral measurements before quality correction.

The existing project performs the following analyses:

1. SWIR leaf spectral extraction.
2. Spectral quality validation.
3. Standard scaling and PCA.
4. Standard Normal Variate (SNV) preprocessing.
5. SNV-PCA.
6. PC1 wavelength importance analysis.
7. Comparison of wavelength importance between Standard PCA and SNV-PCA.

These analyses provide information about spectral variation within the available sample.

## 4. Why Supervised Disease Classification Is Not Yet Reliable

### 4.1 Insufficient Independent Spectral Samples

Only one actual SWIR hyperspectral image sample has been identified in the available raw dataset.

The sample represents an infected leaf. An independent non-infected hyperspectral image has not yet been identified.

Consequently, the available spectral data do not provide independent infected and non-infected image samples for supervised disease classification.

### 4.2 Pixels Are Not Independent Plants

The extracted dataset contains 3,846 pixels, but all these pixels originate from one leaf.

Pixels from the same leaf share biological and acquisition characteristics. They cannot be treated as 3,846 independent plants or leaves.

Randomly dividing these pixels into training and testing datasets could produce data leakage and misleading evaluation results.

### 4.3 Metadata Is Not Spectral Reflectance

The prepared VNIR and SWIR metadata datasets contain acquisition-related information.

Their measurement columns represent acquisition or leaf counts, not actual wavelength-based reflectance measurements.

Therefore, these metadata tables cannot be used as substitutes for hyperspectral features in a spectral disease-classification model.

### 4.4 PCA Does Not Establish Disease Classification

PCA is an unsupervised dimensionality-reduction technique.

The current PCA analysis identifies major sources of spectral variation and ranks wavelengths using absolute PC1 loadings.

These results do not demonstrate that the identified wavelengths distinguish infected leaves from non-infected leaves.

Disease-specific wavelength identification requires appropriate labelled spectral samples and independent validation.

## 5. Existing Analysis Results

| Analysis | Result |
|---|---|
| Standard PCA PC1 explained variance | 95.275% |
| SNV-PCA PC1 explained variance | 69.386% |
| Absolute PC1 loading correlation | -0.391 |
| Standard PCA top-20 vs SNV-PCA top-20 | No common wavelengths |

These values describe the current single-leaf spectral analysis. They must not be interpreted as disease-classification accuracy or validated disease biomarkers.

## 6. Additional Data Required

Before implementing reliable supervised disease classification, the project requires:

1. Multiple independent infected wheat-leaf hyperspectral samples.
2. Multiple independent non-infected wheat-leaf hyperspectral samples.
3. Actual VNIR and/or SWIR spectral measurements for those samples.
4. Reliable links between spectral image files and their corresponding leaf, pot, genotype, treatment, and acquisition metadata.
5. Sufficient independent pots and biological samples to support model training and evaluation.
6. Consistent acquisition and quality-control procedures.

The number of samples required should be determined from the experimental design and available biological variability rather than treating individual pixels as independent observations.

## 7. Recommended Future Machine Learning Workflow

Once sufficient labelled spectral samples are available, the following workflow can be implemented:

1. Validate spectral image files and metadata links.
2. Perform spectral preprocessing and quality control.
3. Extract representative leaf-level spectral features.
4. Investigate wavelength selection using appropriate feature-selection methods.
5. Develop supervised classification models such as Logistic Regression, Support Vector Machine, and Random Forest.
6. Split data using pot-level or other appropriate biological grouping to prevent data leakage.
7. Apply grouped cross-validation where the sample size permits.
8. Evaluate models using accuracy, precision, recall, F1-score, and confusion matrices.
9. Examine model explanations and validate important wavelengths independently.

Model selection and evaluation should only be performed when the available sample structure supports a meaningful independent test.

## 8. Current Project Status

| Component | Status |
|---|---|
| Metadata preprocessing | Completed |
| Prepared dataset validation | Completed |
| Sample-level EDA | Completed |
| Acquisition completeness investigation | Completed |
| SWIR spectral extraction | Completed for one leaf |
| Spectral quality assessment | Completed for the available sample |
| Standard PCA | Completed |
| SNV-PCA | Completed |
| Explainable wavelength analysis | Completed |
| Wavelength comparison visualizations | Completed |
| Supervised disease classification | Pending sufficient independent spectral data |
| Model performance evaluation | Pending sufficient independent spectral data |

## 9. Conclusion

TerraSpectra-AI has completed substantial metadata analysis, spectral quality assessment, PCA-based spectral analysis, and explainable wavelength comparison.

However, the currently identified spectral data are insufficient for reliable supervised infected-versus-non-infected disease classification.

The main limitation is the lack of multiple independent labelled hyperspectral leaf samples, rather than the absence of machine-learning algorithms.

The scientifically appropriate next step is to obtain and validate additional independent hyperspectral samples before developing and evaluating a disease-classification model.

Until then, the existing explainable spectral analysis should be presented as exploratory analysis rather than validated disease detection.
