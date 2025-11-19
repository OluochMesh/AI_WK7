# Audit of Racial Bias in COMPAS Recidivism Scores

---

## Methodology

I conducted a fairness audit on the COMPAS compas-scores-two-years dataset to evaluate racial bias in algorithmic risk assessment. The analysis focused on the **False Positive Rate (FPR)**—the probability that a defendant who does not re-offend is incorrectly classified as "High Risk" (Decile Score ≥ 5). We compared these rates between African-American and Caucasian defendants using Python and pandas.

---

## Key Findings

The audit reveals a stark disparity in error rates between the two demographic groups:

| Demographic Group | False Positive Rate | Interpretation |
|-------------------|-------------------|-----------------|
| **African-American Defendants** | 44.8% | Nearly half of all Black defendants who did not re-offend were flagged as high-risk |
| **Caucasian Defendants** | 23.5% | Less than one-quarter of white defendants who did not re-offend were flagged as high-risk |

### Disparity Analysis

African-American defendants are **approximately 1.91 times (nearly twice)** as likely to be falsely labeled as high-risk compared to similarly situated white defendants.

---

## Ethical Implications

This type of bias (Disparity in Error Rates) is particularly harmful in criminal justice. A "False Positive" is not just a statistical error; it represents a human being who may be subjected to:

- Stricter pre-trial detention
- Higher bail amounts
- Longer sentences

Based on a flawed prediction, the system effectively penalizes Black defendants for "crimes they did not commit," violating the principles of:
- **Justice**: Unbiased and equitable treatment under law
- **Non-maleficence**: Avoiding harm to vulnerable populations

---

## Remediation Steps

To mitigate this bias, I propose the following interventions:

### 1. Error Rate Balance
Calibrate the model to enforce **Equalized Odds**, ensuring that False Positive Rates are similar across groups, even if this reduces overall accuracy.

### 2. Threshold Adjustment
Raise the risk threshold required to label an African-American defendant as "High Risk" until the error rates align with those of Caucasian defendants.