\# Wavelength Reliability Analysis



\## 1. Objective



The objective of this experiment was to investigate whether hyperspectral wavelengths affected by previously identified data-quality issues influence disease classification performance.



Random Forest feature importance and SHAP explainability results were combined with the dataset quality report to identify potentially unreliable wavelengths.



\## 2. Dataset Summary



\- Total leaves: 256

\- Total pots: 48

\- Infected leaves: 128

\- Non-infected leaves: 128

\- Total spectral wavelengths: 256

\- Quality-flagged wavelengths: 10

\- Remaining wavelengths after filtering: 246



The quality flags were based on earlier observations of zero measurements and recurring saturation in specific spectral bands.



\## 3. Important Wavelength Findings



The explainability analysis identified several influential wavelengths.



| Wavelength | SHAP Importance | Quality Status |

|---|---:|---|

| 1972.32 nm | 0.008927 | Not flagged |

| 2440.38 nm | 0.008825 | Not flagged |

| 2494.39 nm | 0.007170 | Flagged |

| 1978.32 nm | 0.006806 | Not flagged |

| 2446.38 nm | 0.006623 | Not flagged |

| 2488.39 nm | 0.005294 | Flagged |



The results show that some influential wavelengths were also associated with previously identified sensor-quality concerns.



SHAP importance indicates model prediction
