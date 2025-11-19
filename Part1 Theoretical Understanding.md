# Part 1: Theoretical Understanding

## Q1: Define Algorithmic Bias and Provide Two Examples

### Definition
Algorithmic bias refers to systematic and repeatable errors in an AI system that create unfair outcomes, such as favoring or disadvantaging particular groups of people. These biases often arise from, and reflect, historical, social, or sampling inequities present in the training data.

### Example 1: Historical/Sampling Bias in Data
**Case Study: Amazon Hiring Tool**

The Amazon Hiring Tool was trained primarily on resumes submitted over a 10-year period, during which the tech industry was male-dominated. Consequently, the AI learned to penalize keywords associated with women (e.g., "women's chess club captain") because the historical data reflected a bias against female applicants.

### Example 2: Measurement/Feature Selection Bias
**Case Study: COMPAS Risk Assessment System**

In systems predicting future crime, the "ground truth" used for training is often rearrest rates, which is an imperfect and biased proxy for "criminality." Because of existing biases in policing and the justice system, minority groups are often policed more heavily and have higher arrest rates for similar offenses. The AI learns this correlation, causing it to assign higher risk scores to these groups, even if the actual re-offense rate is similar.

---

## Q2: Transparency vs. Explainability in AI

### Comparison Table

| Feature | Transparency | Explainability (XAI) |
|---------|--------------|----------------------|
| **Focus** | Understanding what the system does | Understanding why the system made a decision |
| **Scope** | Model-level: Overall process, data, and architecture | Decision-level: Specific inputs leading to single output |
| **Example** | A bank's loan model uses gradient boosting, trained on applicant income and credit history | An applicant is told: "Your loan was denied because your debt-to-income ratio exceeds 40%" |

### Why Both Are Important

**Transparency** is crucial for trust and oversight. It allows regulators and auditors to check if the system design adheres to legal standards (e.g., non-discrimination laws) and corporate policies.

**Explainability** is essential for accountability and contestability. It gives individuals the right to understand and challenge decisions that affect them (e.g., loan denial, risk score) and helps developers debug and mitigate bias.

Q3: How does GDPR (General Data Protection Regulation) impact AI development in the EU?
The GDPR significantly impacts AI development, primarily through two key provisions:

Right to Explanation (Article 22): This grants individuals the right not to be subject to a decision based solely on automated processing that produces legal effects or similarly significant effects concerning him or her. While the strict definition is debated, it implies a need for explainability (XAI) so citizens can understand and challenge decisions.

Principles of Lawfulness, Fairness, and Transparency (Article 5): The principle of "fairness" mandates that the data used and the resulting AI outcomes must be non-discriminatory. This directly enforces the need for bias mitigation and fairness auditing in AI systems. Furthermore, using special categories of personal data (like race or health data) for training AI is heavily restricted.

2. Ethical Principles Matching

Principle,Definition
B) Non-maleficence,Ensuring AI does not harm individuals or society.
C) Autonomy,Respecting users’ right to control their data and decisions.
D) Sustainability,Designing AI to be environmentally friendly.
A) Justice,Fair distribution of AI benefits and risks.