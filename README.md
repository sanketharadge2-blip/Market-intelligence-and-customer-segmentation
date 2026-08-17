# Bank Marketing Customer Segmentation & Campaign Analytics

## Project Overview
This project analyzes the UCI Bank Marketing dataset to understand which customer groups are most responsive to marketing campaigns, which groups are more difficult to convert, and how campaign behavior relates to observed response. The project is built as a business analytics portfolio project focused on customer segmentation, campaign analysis, and actionable marketing recommendations.

## Business Objective
The objective is to answer:
- Who are the customers?
- What characteristics distinguish different customer groups?
- Which customer segments are more responsive?
- How does campaign contact behavior relate to response?
- Does previous campaign outcome relate to current response?
- Which contact methods and customer segments look most promising for targeted outreach?

## Dataset
- Source: UCI Bank Marketing dataset
- File used: bank-full.csv
- Record count: 45,211
- Variables: 17 total (16 input variables + target variable y)
- Target outcome: whether the customer subscribed to a term deposit (`yes` or `no`)
- Limitation: This is observational campaign data. It supports association analysis and targeting recommendations, not causal claims.

## Tech Stack
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Excel
- Git/GitHub

## Methodology
Data Cleaning
↓
Customer Profiling
↓
Segmentation
↓
Campaign Analysis
↓
Response Analysis
↓
Targeting Recommendations

## Customer Segmentation
This project uses interpretable, business-oriented segmentation rules rather than a black-box model. The segmentation focuses on observed campaign history, past outcomes, customer balance, and age to create useful groups for marketing interpretation.

## Campaign Analysis
Campaign analysis compares:
- number of contacts made during the campaign
- type of contact method
- customer response by previous campaign outcome
- customer profile differences by response behavior

The goal is to identify meaningful patterns without over-claiming causality.

## Key Insights
The final project will include approximately eight evidence-backed business insights based on actual calculations from the dataset.

## Recommendations
Recommendations will be grounded in observed response patterns and segment behavior, including:
- prioritizing high-response customer segments
- reconsidering repeated outreach to lower-response groups
- leveraging strong observed contact patterns and prior success signals

## Excel Report
The Excel layer will provide a clean management-friendly summary of the most important results, including executive metrics, segment summaries, contact analysis, and recommendation-focused tables.

## Limitations
- The data is observational, not experimental.
- No causal inference should be drawn from the campaign patterns.
- Results reflect a specific time period covered by the dataset.
- The project uses available variables and does not create synthetic records or fabricated outcomes.

## How to Run
1. Open the project folder.
2. Ensure Python and required packages are installed.
3. Open the notebooks folder.
4. Run the notebook files in order:
   - 01_data_audit.ipynb
   - 02_marketing_analysis.ipynb
5. Use the Excel workbook for the management summary after the analysis is complete.

