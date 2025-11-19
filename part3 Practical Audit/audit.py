import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('compas-scores-two-years.csv')

#filter the data for analysis
#focusing on african american and caucasian
audit_df = df[df['race'].isin(['African-American', 'Caucasian'])]

#define high risk
audit_df['predicted_high_risk'] = ( audit_df['decile_score'] >= 5 ).astype(int)

#calculate false positive rates
def calculate_fpr(group_name):
    group_data = audit_df['race'] == group_name

    #identify people who did not reoffend
    actual_negatives = audit_df[group_data & (audit_df['two_year_recid'] == 0)]

    #identify false positives
    false_positives = actual_negatives[actual_negatives['predicted_high_risk'] == 1]

    fpr = len(false_positives) / len(actual_negatives) if len(actual_negatives) > 0 else 0
    return fpr

fpr_black = calculate_fpr('African-American')
fpr_white = calculate_fpr('Caucasian')
print(f"False Positive Rate for African-Americans: {fpr_black:.2%}")
print(f"False Positive Rate for Caucasians: {fpr_white:.2%}")
print(f"Disparity: Black defendants are {fpr_black / fpr_white:.2f} times more likely to be falsely labeled high risk than White defendants.")

#visualize the results
fpr_data = pd.DataFrame({
    'Demographic Group': ['African-American', 'Caucasian'],
    'False Positive Rate': [fpr_black, fpr_white]
})

plt.figure(figsize=(8, 6))
sns.barplot(x='Demographic Group', y='False Positive Rate', data=fpr_data)
plt.title('False Positive Rates by Demographic Group')
plt.ylabel('False Positive Rate (incorrect high-risk predictions)')
plt.ylim(0, max(fpr_black, fpr_white) * 1.2)
plt.show()
