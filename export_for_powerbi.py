import pandas as pd
import numpy as np
from pathlib import Path

# Load and prepare data
data_path = Path(r'c:\Resume_prep\BANK MARKETING CUSTOMER SEGMENTATION & CAMPAIGN ANALYTICS\bank+marketing\bank\bank-full.csv')
df = pd.read_csv(data_path, sep=';')

# Clean and standardize
for col in ['job', 'marital', 'education', 'default', 'housing', 'loan', 'contact', 'month', 'poutcome', 'y']:
    if col in df.columns:
        df[col] = df[col].astype(str).str.strip().str.lower()

df['y_binary'] = df['y'].map({'yes': 1, 'no': 0}).astype(int)

# Add segmentation
med_balance = df['balance'].median()
def segment_rule(row):
    if row['poutcome'] == 'success':
        return 'Prior Success Responders'
    elif row['previous'] == 0 or row['poutcome'] == 'unknown':
        return 'No Prior Campaign History'
    elif row['previous'] > 0 and row['poutcome'] == 'failure':
        return 'Prior Non-Responders'
    elif row['balance'] >= med_balance and row['age'] >= 40:
        return 'Established High-Balance Clients'
    else:
        return 'Other Prospects'

df['segment'] = df.apply(segment_rule, axis=1)

# Add additional calculated columns for Power BI
df['age_group'] = pd.cut(df['age'], bins=[0, 30, 40, 50, 60, 100], labels=['<30', '30-40', '40-50', '50-60', '60+'])
df['balance_tier'] = pd.cut(df['balance'], bins=[df['balance'].quantile(q) for q in [0, 0.25, 0.5, 0.75, 1.0]], 
                             labels=['Low (Q1)', 'Medium-Low (Q2)', 'Medium-High (Q3)', 'High (Q4)'], include_lowest=True)
df['duration_category'] = pd.cut(df['duration'], bins=[0, 180, 360, 600, 1000, 5000], 
                                  labels=['<3min', '3-6min', '6-10min', '10-16min', '>16min'])
df['campaign_frequency'] = pd.cut(df['campaign'], bins=[0, 1, 2, 3, 5, 100], 
                                   labels=['1 contact', '2 contacts', '3 contacts', '4-5 contacts', '6+ contacts'])

# Convert categorical columns to proper types
categorical_cols = ['job', 'marital', 'education', 'default', 'housing', 'loan', 'contact', 'month', 'poutcome', 'y']
for col in categorical_cols:
    if col in df.columns:
        df[col] = df[col].astype('category')

# Export cleaned data
output_path = Path(r'c:\Resume_prep\BANK MARKETING CUSTOMER SEGMENTATION & CAMPAIGN ANALYTICS\data\processed\bank_marketing_powerbi.csv')
output_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_path, index=False)

print(f'✓ Power BI data export created: {output_path}')
print(f'  Records: {len(df):,}')
print(f'  Columns: {len(df.columns)}')
print(f'\nColumns available for Power BI:')
for col in df.columns:
    print(f'  - {col} ({df[col].dtype})')

# Also export pre-calculated summaries for quick reference
summary_data = {
    'Segment Summary': df.groupby('segment').agg({
        'y_binary': ['count', 'sum', 'mean']
    }).round(4),
    'Age Group Summary': df.groupby('age_group').agg({
        'y_binary': ['count', 'sum', 'mean']
    }).round(4),
    'Contact Method': df.groupby('contact').agg({
        'y_binary': ['count', 'sum', 'mean'],
        'duration': 'mean'
    }).round(4),
    'Previous Outcome': df.groupby('poutcome').agg({
        'y_binary': ['count', 'sum', 'mean']
    }).round(4)
}

for sheet_name, data in summary_data.items():
    csv_path = Path(r'c:\Resume_prep\BANK MARKETING CUSTOMER SEGMENTATION & CAMPAIGN ANALYTICS\data\processed') / f'{sheet_name.lower().replace(" ", "_")}.csv'
    data.to_csv(csv_path)
    print(f'✓ Created: {csv_path.name}')
