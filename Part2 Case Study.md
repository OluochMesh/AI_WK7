# Part 2: Case Study Analysis

---

## Case Study 1: Biased Hiring Tool — Amazon

### Scenario Summary
Amazon developed an AI system to automate resume screening. The model learned patterns from historical hiring data, which heavily favored male applicants. As a result, the algorithm began systematically penalizing resumes from women and reinforcing gender bias.

### 1. Identify the Source of Bias

#### a) Historical Data Bias
The dataset used for training came from a male-dominated tech workforce. Because most of the historically "successful" resumes were from men, the model interpreted maleness as a signal of strong performance.

#### b) Feature Selection Bias
The model penalized resumes that contained words associated with women's institutions, such as:
- "Women's chess club"
- "Women's university"

This happened because the AI learned correlations that reflected gendered patterns in historical data.

#### c) Lack of Fairness Constraints
No fairness-aware techniques (reweighing, disparate impact checks, or regular audits) were used during development. Without guardrails, the model freely learned and amplified gendered patterns.

### 2. Propose Three Fixes to Make the Tool Fairer

#### Fix 1: Rebuild the Dataset with Gender Balance
- Curate a training dataset with equal representation of male and female applicants
- Remove gender-indicating features or words
- Use data augmentation to ensure diversity in job profiles and backgrounds

#### Fix 2: Apply Fairness-Aware Machine Learning Techniques
- **Reweighing**: Give equal statistical importance to male and female samples
- **Adversarial Debiasing**: Train the model to perform the task while not being able to detect gender
- **Disparate Impact Removal**: Pre-process features to remove gender-related signals

#### Fix 3: Add Human-in-the-Loop Review
- AI should only recommend candidates, not make final decisions
- Recruiters review decisions, especially rejected candidates
- Regular audits ensure the model remains fair as data changes

### 3. Fairness Metrics to Evaluate the Model After Fixes

| Metric | Definition | Target |
|--------|-----------|--------|
| **Disparate Impact Ratio** | Selection rate for women ÷ selection rate for men | ≥ 0.8 |
| **Equal Opportunity Difference** | Difference in true positive rates between male and female applicants | Near 0 |
| **Statistical Parity Difference** | Difference in probability of selection between groups | Near 0 |

These metrics ensure that the system no longer discriminates against female applicants after corrections.

---

## Case Study 2: Facial Recognition in Policing

### Scenario Summary
A facial recognition system used by police departments shows significantly higher error rates for minority groups, especially Black individuals. This leads to misidentification, wrongful detentions, and erosion of trust in law enforcement.

### 1. Ethical Risks

#### a) Wrongful Arrests and Misidentification
Higher false positive rates mean minorities are more likely to be flagged incorrectly, leading to:
- Unjust arrests
- Questioning
- Detentions
- Criminal records

#### b) Systematic Discrimination
When deployed in already over-policed communities, facial recognition amplifies existing racial inequalities.

#### c) Privacy and Surveillance Violations
- Continuous monitoring without consent infringes on civil liberties
- People lose autonomy when they can be tracked simply by appearing in public

#### d) Erosion of Public Trust
When communities experience unfair treatment, they lose confidence in the justice system. This harms long-term cooperation and public safety.

### 2. Recommend Policies for Responsible Deployment

#### Policy 1: Mandatory Independent Bias Audits
- Facial recognition systems should undergo regular third-party testing
- Accuracy must be measured separately for each demographic group

#### Policy 2: Strict Limitations on When It Can Be Used
- Only for severe crimes (e.g., violent crimes, terrorism)
- No use for general public surveillance
- Require a court-issued warrant before running searches

#### Policy 3: Human Confirmation Required
- AI matches should be treated as leads, not evidence
- Officers must manually verify identities before taking action
- No arrests based solely on algorithm output

#### Policy 4: Transparency and Public Notification
- The public should know when and where facial recognition is used
- Full documentation of accuracy, limitations, and audit results must be accessible

#### Policy 5: Community Oversight Boards
- Diverse community committees should oversee deployments
- Include ethicists, technologists, civil rights groups, and elected representatives
