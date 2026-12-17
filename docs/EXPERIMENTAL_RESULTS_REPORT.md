\# TerraSpectra-AI: Experimental Results and Analysis Report



\## 1. Project Overview



TerraSpectra-AI is an explainable artificial intelligence prototype that investigates hyperspectral SWIR measurements for classifying infected and non-infected wheat leaves.



The project combines spectral data preprocessing, machine learning, wavelength reliability assessment, and explainability techniques.



The primary objective is to investigate whether spectral information can help distinguish infected and non-infected wheat leaf samples.



\## 2. Dataset Description



The project uses SWIR hyperspectral wheat-leaf measurements.



\### Dataset Summary



| Parameter | Value |

|---|---:|

| Successfully processed leaves | 256 |

| Infected leaves | 128 |

| Non-infected leaves | 128 |

| Total pots | 48 |

| Infected pots | 24 |

| Non-infected pots | 24 |

| Original spectral wavelengths | 256 |

| Missing values in leaf-level dataset | 0 |



The leaf-level dataset was created by calculating average spectral values from the extracted pixel spectra for each leaf.



Each row represents one leaf sample.



\## 3. Data Quality Assessment



A dataset-wide quality assessment was conducted to identify potential spectral measurement problems.



\### Quality Assessment Results



| Quality parameter | Result |

|---|---:|

| Total extracted pixels | 912,825 |

| Zero-valued measurements | 22,147 |

| Saturated measurements | 23,256 |

| Ignore-valued measurements | 0 |

| Quality-flagged wavelengths | 10 |

| Remaining unflagged wavelengths | 246 |



Ten wavelengths were excluded in subsequent reliability experiments.



These 246 wavelengths are described as unflagged by the project's current quality-control criteria. They are not assumed to be scientifically perfect.



\## 4. Machine Learning Model Comparison



Three machine learning algorithms were evaluated using five-fold StratifiedGroupKFold cross-validation.



Pot\_ID was used as the grouping variable to prevent samples from the same pot appearing in both training and validation sets.



\### Model Comparison: All 256 Wavelengths



| Model | Mean Accuracy | Balanced Accuracy | F1 Score |

|---|---:|---:|---:|

| Logistic Regression | 46.06% | 45.79% | 43.15% |

| Random Forest | 50.72% | 50.62% | 49.72% |

| SVM | 54.58% | 54.45% | 58.67% |



\### Model Comparison: 246 Unflagged Wavelengths



| Model | Mean Accuracy | Balanced Accuracy | F1 Score |

|---|---:|---:|---:|

| Logistic Regression | 45.68% | 45.40% | 42.43% |

| Random Forest | 51.91% | 51.81% | 49.93% |

| SVM | 54.97% | 54.84% | 59.17% |



\### Model Comparison Conclusion



SVM achieved the highest mean grouped cross-validation accuracy among the evaluated models.



Using 246 unflagged wavelengths, SVM achieved:



\- Accuracy: 54.97%

\- Balanced Accuracy: 54.84%

\- F1 Score: 59.17%



The improvement over all 256 wavelengths was modest.



The results indicate that classification performance on unseen pots remains limited.



\## 5. Random Forest Holdout Evaluation



A Random Forest classifier was also evaluated using a separate pot-wise training and testing split.



\### Results



| Metric | Result |

|---|---:|

| Accuracy | 68% |

| Balanced Accuracy | 64.89% |



\### Confusion Matrix



| Actual / Predicted | Non-infected | Infected |

|---|---:|---:|

| Non-infected | 9 | 7 |

| Infected | 9 | 25 |



The holdout results are better than the grouped cross-validation average.



However, the two evaluations use different validation procedures and should not be interpreted as equivalent estimates of model performance.



\## 6. Explainable AI Using SHAP



SHAP was used to investigate which spectral wavelengths influenced Random Forest predictions.



Some of the important wavelengths identified included:



\- 1972.32 nm

\- 2440.38 nm

\- 2494.39 nm



SHAP provides information about model prediction influence.



These wavelengths are not confirmed biological disease biomarkers, and model importance does not establish causation.



\## 7. Wavelength Reliability Analysis



A reliability experiment compared model performance using:



1\. All 256 spectral wavelengths.

2\. The 246 wavelengths remaining after excluding 10 quality-flagged wavelengths.



\### Random Forest Results



| Dataset | Mean Accuracy | Balanced Accuracy | F1 Score |

|---|---:|---:|---:|

| All 256 wavelengths | 50.72% | 50.62% | 49.72% |

| 246 unflagged wavelengths | 51.91% | 51.81% | 49.93% |



The results show a modest improvement after removing quality-flagged wavelengths.



The experiment suggests that wavelength quality assessment may help improve model reliability, although further validation is required.



\## 8. Infected vs Non-infected Spectral Analysis



Mean spectral signatures were calculated for infected and non-infected wheat leaves.



The analysis included:



\- Infected group mean spectrum.

\- Non-infected group mean spectrum.

\- Absolute differences between group means.

\- Standard deviation for each group.



The largest leaf-level mean difference was observed at approximately 1312.23 nm.



The two spectral signatures followed similar overall patterns, with noticeable differences in certain wavelength regions.



These results are exploratory and do not independently demonstrate reliable disease classification.



\## 9. Pot-wise Statistical Spectral Analysis



To reduce the risk of treating multiple leaves from the same pot as independent observations, spectral measurements were averaged at the pot level.



\### Pot-wise Dataset



| Parameter | Value |

|---|---:|

| Total pots | 48 |

| Infected pots | 24 |

| Non-infected pots | 24 |

| Wavelengths | 256 |



The largest raw spectral mean difference was observed at approximately 1312.23 nm.



\### Statistical Testing



Welch's independent-samples t-test was applied to the pot-level averages at each wavelength.



Benjamini-Hochberg false discovery rate correction was applied to account for multiple wavelength comparisons.



\*\*Result:\*\* No wavelength achieved an FDR-adjusted p-value below 0.05.



The observed differences therefore cannot be considered statistically significant after multiple-testing correction.



\## 10. SNV Normalization Analysis



Standard Normal Variate normalization was applied independently to each leaf spectrum.



The normalized spectra were then averaged at the pot level.



The experiment investigated whether disease-group differences remained after reducing overall spectral scale and scattering-related variation.



\### Results



\- Total pots: 48

\- Infected pots: 24

\- Non-infected pots: 24

\- Wavelengths: 256

\- FDR-significant wavelengths: 0



The largest normalized spectral difference was observed at approximately 1504.25 nm.



Several of the strongest differences occurred at wavelengths already flagged by the quality assessment.



No wavelength achieved statistical significance after FDR correction.



\## 11. SNV Analysis Using 246 Unflagged Wavelengths



A further experiment excluded the ten quality-flagged wavelengths before applying SNV normalization.



This resulted in 246 unflagged wavelengths.



\### Results



| Parameter | Result |

|---|---:|

| Original wavelengths | 256 |

| Excluded wavelengths | 10 |

| Remaining wavelengths | 246 |

| Total pots | 48 |

| Infected pots | 24 |

| Non-infected pots | 24 |

| FDR-significant wavelengths | 0 |



The largest SNV difference among the remaining wavelengths was observed at approximately 970.18 nm.



No statistically significant wavelength was identified after FDR correction.



Because the SNV normalization reference changed from 256 to 246 wavelengths, this experiment changes both wavelength selection and normalization.



\## 12. Overall Experimental Findings



The experiments produced the following findings:



1\. A labelled leaf-level SWIR spectral dataset was successfully constructed.

2\. Spectral quality assessment identified ten potentially problematic wavelengths.

3\. SVM achieved the best mean grouped cross-validation performance among the evaluated models.

4\. Removing quality-flagged wavelengths resulted in a modest improvement for SVM and Random Forest.

5\. SHAP identified wavelengths influencing Random Forest predictions.

6\. Raw spectral comparisons revealed differences between infected and non-infected group averages.

7\. Pot-wise statistical analysis did not identify significant wavelengths after FDR correction.

8\. SNV normalization changed the wavelengths showing the largest differences.

9\. Filtering to 246 unflagged wavelengths did not produce statistically significant disease-group separation.



\## 13. Project Limitations



The current project has several limitations:



\- The dataset contains only 256 successfully processed leaf samples.

\- Model performance on unseen pots remains limited.

\- No wavelength has been established as a statistically significant disease biomarker.

\- SHAP importance represents model behaviour rather than biological causation.

\- The current experiments use leaf-level SWIR measurements rather than georeferenced farm-scale observations.

\- The project does not establish future disease forecasting or early prediction before symptoms appear.

\- Additional datasets and independent validation are required.



\## 14. Future Enhancements



Possible future improvements include:



\- Collecting larger and more diverse hyperspectral datasets.

\- Evaluating additional machine learning algorithms.

\- Improving generalization across unseen pots and growing conditions.

\- Investigating wavelength selection using nested cross-validation.

\- Conducting independent biological validation of candidate wavelengths.

\- Exploring additional spectral preprocessing techniques.

\- Developing a user-friendly interface for spectral analysis and model interpretation.



\## 15. Final Conclusion



TerraSpectra-AI demonstrates an end-to-end experimental workflow for hyperspectral wheat-leaf disease classification and explainable spectral analysis.



The project integrates data extraction, quality assessment, machine learning, pot-wise validation, SHAP explainability, wavelength comparison, and statistical analysis.



Although the current classification performance and statistical findings indicate limitations, the experiments provide a transparent assessment of the potential and challenges of using SWIR hyperspectral measurements for wheat-leaf disease classification.



The project establishes a foundation for further research into reliable spectral analysis and explainable machine learning.

