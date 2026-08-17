# Power BI Dashboard Setup Guide
## Bank Marketing Customer Segmentation & Campaign Analytics

**Last Updated:** August 16, 2026  
**Data Source:** `data/processed/bank_marketing_powerbi.csv`  
**Total Records:** 45,211  
**Total Columns:** 23

---

## Quick Start

### Step 1: Open Power BI Desktop
- Launch Power BI Desktop
- Select **Get Data** → **Text/CSV**
- Navigate to: `data/processed/bank_marketing_powerbi.csv`

### Step 2: Load Data
- Power BI will preview the data
- Verify all 45,211 rows are loaded
- Confirm data types are correct (see **Column Types** below)
- Click **Load**

### Step 3: Create Measures (DAX Formulas)
Copy and paste these DAX formulas into Power BI as calculated measures:

```dax
-- Overall Metrics
Total Customers = COUNTA(BankMarketing[age])

Total Responses = CALCULATE(COUNTA(BankMarketing[y_binary]), BankMarketing[y_binary] = 1)

Overall Response Rate = DIVIDE([Total Responses], [Total Customers], 0)

Response Rate % = FORMAT([Overall Response Rate], "0.00%")

Average Age = AVERAGE(BankMarketing[age])

Average Balance = AVERAGE(BankMarketing[balance])

Average Call Duration = AVERAGE(BankMarketing[duration])

Average Campaign Contacts = AVERAGE(BankMarketing[campaign])

Cellular Users Count = CALCULATE(COUNTA(BankMarketing[contact]), BankMarketing[contact] = "cellular")

Cellular User % = DIVIDE([Cellular Users Count], [Total Customers], 0)

Prior Success Rate = CALCULATE([Overall Response Rate], BankMarketing[poutcome] = "success")

High Balance Customers = CALCULATE(COUNTA(BankMarketing[age]), BankMarketing[balance_tier] = "High (Q4)")

-- Segment Metrics
Segment Response Count = CALCULATE(COUNTA(BankMarketing[y_binary]), BankMarketing[y_binary] = 1)

Segment Total Count = COUNTA(BankMarketing[age])

Segment Response Rate = DIVIDE([Segment Response Count], [Segment Total Count], 0)

Segment Avg Balance = CALCULATE(AVERAGE(BankMarketing[balance]))

Segment Avg Duration = CALCULATE(AVERAGE(BankMarketing[duration]))

-- Variance Metrics (for drilling down)
Response Rate vs Overall = [Overall Response Rate] / CALCULATE([Overall Response Rate], ALL(BankMarketing))

Index = FORMAT([Response Rate vs Overall], "0.0%") & " vs average"
```

---

## Recommended Dashboard Pages & Visualizations

### Page 1: Executive Summary (KPI Dashboard)

**Layout:** 5 columns × 3 rows

| Card | Measure | Format |
|------|---------|--------|
| Top-Left | Total Customers | `45,211` |
| Top-Middle | Total Responses | `5,091` |
| Top-Right | Overall Response Rate % | `11.27%` |
| Middle-Left | Average Age | `40.9 years` |
| Middle-Middle | Average Balance | `€1,528` |
| Middle-Right | Average Call Duration | `258 sec (4.3 min)` |
| Bottom-Left | Cellular User % | `66.2%` |
| Bottom-Middle | High Balance Customers | `11,284 (25%)` |
| Bottom-Right | Prior Success Rate | `42.29%` |

**Visuals:**
- **Gauge Chart:** Overall Response Rate (Target: 12%)
- **Clustered Bar Chart:** Top 5 Response Metrics vs. Targets

---

### Page 2: Segment Performance Analysis

**Key Visual:** Matrix/Table

| Dimension | Columns | Values |
|-----------|---------|--------|
| Rows | Segment | Count, Responders, Response Rate %, Avg Balance, Avg Duration |
| Slicers | Contact Method, Previous Outcome | Filter by category |

**Additional Visuals:**
1. **Stacked Bar Chart:** Segment Size (Customers)
2. **Line Chart:** Response Rate by Segment (Descending)
3. **Scatter Plot:** Segment Size vs. Response Rate (bubble size = avg balance)
4. **Card Visuals:** 
   - Tier 1 Segment Count
   - Tier 1 Response Rate
   - Tier 1 Total Customers

**Recommended Sorting:**
- Sort segments by Response Rate (Descending)
- Highlight Tier 1 segments in green, Tier 2 in orange, Tier 3 in red

---

### Page 3: Campaign Analysis

**Layout:** 3 × 2 grid

**Visual 1: Contact Method Performance** (Column Chart)
- X-axis: Contact Method (Cellular, Telephone)
- Y-axis: Response Rate (%)
- Secondary Y-axis: Customer Count
- Color: Response Rate gradient (red to green)

**Visual 2: Campaign Contact Frequency** (Line Chart)
- X-axis: Campaign (1–20 contacts)
- Y-axis: Response Rate (%)
- Color: Steelblue
- Add trend line

**Visual 3: Call Duration Impact** (Column Chart)
- X-axis: Duration Category (<3min, 3-6min, 6-10min, 10-16min, >16min)
- Y-axis: Response Rate (%)
- Color: Teal

**Visual 4: Previous Campaign Outcome** (Donut Chart)
- Values: Response Rate by Previous Outcome
- Tooltip: Count of Customers, Responders

**Visual 5: Month Seasonality** (Line Chart)
- X-axis: Month (Jan–Dec)
- Y-axis: Response Rate (%)
- Line color: Purple
- Mark data points with circles

**Visual 6: Age Group Response** (Bar Chart)
- X-axis: Age Group (<30, 30-40, 40-50, 50-60, 60+)
- Y-axis: Response Rate (%)
- Color: Age gradient

---

### Page 4: Targeting Recommendations

**Key Visual:** Matrix/Table with Conditional Formatting

| Column | Data | Format |
|--------|------|--------|
| Segment | Segment Name | Text |
| Priority Tier | Manual (Tier 1/2/3) | Color: Green/Orange/Red |
| Customer Count | Count | Integer with thousands separator |
| Response Rate | % | Percentage with data bars |
| Avg Balance | € | Currency |
| Recommendation | Text | Text color by Tier |

**Action Buttons (Recommended):**
- Filter by Tier
- Drill-down to individual customer level
- Export recommendations to CSV

**Page Interaction:**
- Add slicers for Contact Method, Previous Outcome, Age Group
- All visuals filter based on slicer selections

---

### Page 5: Business Insights & KPIs

**Visual 1: Insight Cards** (6 Cards in 2×3 grid)

Each card displays:
- Insight Title
- Key Statistic
- Benchmark comparison
- Lift/Variance percentage

```
INSIGHT 1: Prior Success Impact
42.29% vs 9.47% = 3.0x Lift

INSIGHT 2: Call Duration
(>10min) 38.90% vs (<3min) 7.79% = 5.0x Lift

INSIGHT 3: Cellular Advantage
Cellular 12.97% vs Telephone 8.59% = 1.5x Lift

INSIGHT 4: Contact Frequency
Single 13.10% vs Multiple 10.91% = 1.2x

INSIGHT 5: Age Variance
Best age group: {dynamic} vs Worst: {dynamic}

INSIGHT 6: Balance Influence
High (Q4) 14.92% vs Low (Q1) 7.41% = 2.0x
```

**Visual 2: Opportunity Matrix** (Scatter Plot)
- X-axis: Segment Size (Log scale)
- Y-axis: Response Rate
- Bubble size: Avg Balance
- Color: Tier (Tier 1 = Green, etc.)
- Label: Segment names
- Quadrants: Highlight "High Opportunity" (high response, large size)

**Visual 3: Response Rate Distribution** (Histogram)
- Bin: Response Rate (1% increments)
- Color: Count
- Add vertical line for overall average

---

### Page 6: Drill-Down Detail

**Visual 1: Customer Ledger** (Table)

Columns (Hidden by default, can toggle on):
- age
- job
- marital
- education
- balance
- housing
- loan
- contact
- duration
- campaign
- previous
- poutcome
- y_binary
- segment
- age_group
- balance_tier
- duration_category
- campaign_frequency

**Features:**
- Search/Filter by Segment, Age Group, Contact Method
- Sort by any column
- Conditional formatting: y_binary (1=Green, 0=Red)
- Export to Excel

**Visual 2: Job Category Response** (Horizontal Bar Chart)
- X-axis: Response Rate (%)
- Y-axis: Job (sorted descending)
- Top 15 jobs
- Color: Response rate gradient

---

## Column Types & Guidelines

| Column | Type | Format | Power BI Type |
|--------|------|--------|--------------|
| age | Numeric | Integer | Whole Number |
| job | Text | Category | Text |
| marital | Text | Category | Text |
| education | Text | Category | Text |
| default | Text | Yes/No | Text |
| balance | Numeric | Currency | Whole Number |
| housing | Text | Yes/No | Text |
| loan | Text | Yes/No | Text |
| contact | Text | Category | Text |
| day | Numeric | Day of Month | Whole Number |
| month | Text | Month Name | Text |
| duration | Numeric | Seconds | Whole Number |
| campaign | Numeric | Count | Whole Number |
| pdays | Numeric | Days | Whole Number |
| previous | Numeric | Count | Whole Number |
| poutcome | Text | Category | Text |
| y | Text | Yes/No | Text |
| y_binary | Numeric | 0/1 | Whole Number |
| segment | Text | Category | Text |
| age_group | Text | Category | Text |
| balance_tier | Text | Category | Text |
| duration_category | Text | Category | Text |
| campaign_frequency | Text | Category | Text |

---

## Recommended Slicers (Cross-Page Filters)

Place on every page for interactivity:

1. **Segment** (List)
   - Prior Success Responders
   - Established High-Balance Clients
   - No Prior Campaign History
   - Other Prospects
   - Prior Non-Responders

2. **Contact Method** (Buttons)
   - Cellular
   - Telephone
   - All

3. **Previous Outcome** (Dropdown)
   - Success
   - Failure
   - Other
   - Unknown

4. **Age Group** (List)
   - <30
   - 30-40
   - 40-50
   - 50-60
   - 60+

5. **Balance Tier** (Dropdown)
   - Low (Q1)
   - Medium-Low (Q2)
   - Medium-High (Q3)
   - High (Q4)

---

## Color Scheme Recommendations

**Response Rate Gradient (Green = High):**
- < 8%: Red (#E81B23)
- 8–11%: Orange (#F2A900)
- 11–15%: Light Green (#A4373A)
- > 15%: Dark Green (#107C10)

**Tier Colors:**
- Tier 1 (Priority): Green (#107C10)
- Tier 2 (Secondary): Orange (#F2A900)
- Tier 3 (Lower Priority): Red (#E81B23)

**Neutral:**
- Primary: Steelblue (#0078D4)
- Accent: Teal (#26A69A)
- Background: Light Gray (#F3F2F1)

---

## Data Refresh Strategy

### Option 1: Live Connection (Recommended)
- If using Power BI Service: Set up scheduled refresh
- Connect to CSV file and refresh daily/weekly
- File location: `data/processed/bank_marketing_powerbi.csv`

### Option 2: Direct Query
- Load data directly into Power BI
- Refresh when new data is available
- Use Import mode for best performance

### Option 3: Python Script Integration
- Run `src/export_for_powerbi.py` to refresh exports
- Schedule via Windows Task Scheduler
- Power BI auto-refreshes from updated CSV

---

## Performance Tips

1. **Filter early:** Use slicers to reduce data shown on screen
2. **Hide columns:** Keep detail table hidden by default, drill-through on demand
3. **Aggregation:** Pre-calculate summaries in Power Query if needed
4. **Caching:** Enable query folding for CSV connections
5. **Visual count:** Limit to 15–20 visuals per page for responsiveness

---

## Publishing to Power BI Service

1. Save file as `.pbix`: `Bank_Marketing_Analysis.pbix`
2. Open Power BI Service (powerbi.microsoft.com)
3. Select **Upload** or **Publish**
4. Choose workspace
5. Set refresh schedule (if using Import mode)
6. Share with stakeholders

---

## Troubleshooting

**Issue: Data not loading**
- Verify CSV file path is correct
- Check file is not open in Excel
- Ensure all columns are properly formatted

**Issue: Measures showing blanks**
- Confirm all DAX formulas are copy-pasted exactly
- Check measure data types match column types
- Verify no typos in column references

**Issue: Performance slow**
- Reduce date range in slicers
- Hide unused visuals
- Aggregate older data separately
- Consider archiving old records

**Issue: Slicers not filtering**
- Verify slicer is connected to all visuals (Visual interactions)
- Check that slicer displays correct column
- Reset slicer and re-apply

---

## Next Steps

1. Open Power BI Desktop
2. Load `bank_marketing_powerbi.csv`
3. Create calculated measures using DAX formulas provided
4. Build pages according to recommended layouts
5. Add slicers for interactivity
6. Apply formatting and color schemes
7. Publish to Power BI Service
8. Share with stakeholders and business teams

---

## Resources

- **Power BI Documentation:** https://learn.microsoft.com/power-bi/
- **DAX Formula Reference:** https://learn.microsoft.com/dax/dax-function-reference
- **Best Practices Guide:** https://learn.microsoft.com/power-bi/guidance/
- **Data Modeling:** https://learn.microsoft.com/power-bi/transform-model/desktop-modeling-view

---

**Dashboard Status:** Ready for implementation  
**Estimated Build Time:** 2–4 hours  
**Difficulty Level:** Intermediate (DAX formulas required)
