# Power BI Implementation Checklist
## Bank Marketing Customer Segmentation & Campaign Analytics

**Status:** Ready for Power BI Desktop Development  
**Date:** August 16, 2026

---

## Pre-Implementation Checklist

- [ ] Power BI Desktop installed (latest version)
- [ ] CSV file ready: `data/processed/bank_marketing_powerbi.csv`
- [ ] Text editor open for DAX formulas (copy/paste)
- [ ] Power BI Setup Guide reviewed: `POWERBI_SETUP_GUIDE.md`
- [ ] DAX Measure Library accessible: `POWERBI_DAX_LIBRARY.dax`
- [ ] Power Query Script ready: `POWERBI_QUERY_SCRIPT.m`

---

## Step-by-Step Implementation (4 Hours)

### Phase 1: Data Import (15 minutes)

- [ ] Open Power BI Desktop
- [ ] File → Get Data → Text/CSV
- [ ] Browse to: `data/processed/bank_marketing_powerbi.csv`
- [ ] Click Load
- [ ] Verify 45,211 rows load successfully

### Phase 2: Data Modeling (30 minutes)

- [ ] Open Power Query Editor (Edit Queries)
- [ ] Review column types
- [ ] Add custom columns if needed (from `POWERBI_QUERY_SCRIPT.m`)
- [ ] Click Close & Apply
- [ ] Switch to Model View

### Phase 3: Create Measures (60 minutes)

- [ ] Right-click on BankMarketing table → New Measure
- [ ] Copy first measure from `POWERBI_DAX_LIBRARY.dax`
- [ ] Paste into measure editor
- [ ] Rename to match measure name
- [ ] Click Enter
- [ ] Repeat for all measures (approximately 40 core measures)

**Time-saving tip:** Copy/paste multiple measures at once:
- All Core Metrics (Section 1): 10 min
- All Demographics (Section 2): 10 min
- All Campaign Metrics (Section 3): 10 min
- All Contact Method (Section 4): 10 min
- All Previous Outcome (Section 5): 10 min

### Phase 4: Build Dashboard Pages (90 minutes)

**Page 1: Executive Summary** (20 min)
- [ ] Add title
- [ ] Add 9 Card visuals with metrics
- [ ] Format cards with proper formatting
- [ ] Add Gauge chart for response rate

**Page 2: Segment Performance** (20 min)
- [ ] Add Matrix visual: Segment with metrics
- [ ] Add Bar chart: Segment Response Rate
- [ ] Add Scatter plot: Size vs Response Rate
- [ ] Add 3 slicers at top (Segment, Contact Method, Previous Outcome)

**Page 3: Campaign Analysis** (20 min)
- [ ] Add 6 visuals as recommended
- [ ] Contact Method Chart
- [ ] Campaign Frequency Line Chart
- [ ] Call Duration Column Chart
- [ ] Previous Outcome Donut
- [ ] Month Seasonality Line
- [ ] Age Group Bar Chart

**Page 4: Targeting Recommendations** (15 min)
- [ ] Add Matrix with Segment recommendations
- [ ] Add Priority Tier colors
- [ ] Add slicers for filtering

**Page 5: Business Insights** (10 min)
- [ ] Add 6 Insight Cards
- [ ] Add Opportunity Matrix Scatter Plot
- [ ] Add Response Distribution Histogram

**Page 6: Detail Drill-Down** (5 min)
- [ ] Add Customer Table with all columns
- [ ] Add Job Category Response Chart
- [ ] Format with conditional highlighting

### Phase 5: Formatting & Interactivity (45 minutes)

- [ ] Apply color scheme to all pages
- [ ] Add page navigation buttons
- [ ] Enable cross-page filtering
- [ ] Configure visual interactions
- [ ] Add tooltips with additional metrics
- [ ] Set slicers to filter all visuals
- [ ] Add logo/branding if desired

### Phase 6: Testing & Optimization (30 minutes)

- [ ] Test all filters and slicers
- [ ] Verify all formulas calculate correctly
- [ ] Check for null or error values
- [ ] Optimize performance (hide/aggregate detail views)
- [ ] Preview on different screen resolutions
- [ ] Review formatting consistency

### Phase 7: Publishing (15 minutes)

- [ ] Save file as: `Bank_Marketing_Analysis.pbix`
- [ ] Upload to Power BI Service (if applicable)
- [ ] Set refresh schedule
- [ ] Share with stakeholders
- [ ] Add users to workspace
- [ ] Document access permissions

---

## File Locations & References

| File | Purpose | Location |
|------|---------|----------|
| Data Source | CSV for Power BI import | `data/processed/bank_marketing_powerbi.csv` |
| Setup Guide | Complete dashboard design specs | `POWERBI_SETUP_GUIDE.md` |
| DAX Library | 90+ calculated measures | `POWERBI_DAX_LIBRARY.dax` |
| Query Script | Power Query (M language) | `POWERBI_QUERY_SCRIPT.m` |
| Supplementary Data | Pre-calculated summaries | `data/processed/segment_summary.csv` etc. |

---

## Quick Reference: Essential Measures

**Copy these 10 measures first** (minimum viable dashboard):

```dax
1. Total Customers = COUNTA(BankMarketing[age])
2. Total Responses = CALCULATE(COUNTA(BankMarketing[y_binary]), BankMarketing[y_binary] = 1)
3. Overall Response Rate = DIVIDE([Total Responses], [Total Customers], 0)
4. Average Age = AVERAGE(BankMarketing[age])
5. Average Balance = AVERAGE(BankMarketing[balance])
6. Average Call Duration Minutes = DIVIDE(AVERAGE(BankMarketing[duration]), 60, 0)
7. Cellular Response Rate = CALCULATE([Overall Response Rate], BankMarketing[contact] = "cellular")
8. Telephone Response Rate = CALCULATE([Overall Response Rate], BankMarketing[contact] = "telephone")
9. Prior Success Rate = CALCULATE([Overall Response Rate], BankMarketing[poutcome] = "success")
10. Segment Response Rate = DIVIDE(CALCULATE(COUNTA(BankMarketing[y_binary]), BankMarketing[y_binary] = 1), COUNTA(BankMarketing[segment]), 0)
```

---

## Common Mistakes to Avoid

❌ **Don't:** Import all 45K rows without filtering  
✅ **Do:** Use slicers to show aggregated summaries

❌ **Don't:** Create too many visuals per page (>15)  
✅ **Do:** Keep pages focused; use drill-through for detail

❌ **Don't:** Hard-code values in measures  
✅ **Do:** Reference columns dynamically (flexibility for updates)

❌ **Don't:** Forget to test slicers  
✅ **Do:** Verify each slicer filters correct visuals

❌ **Don't:** Use Import mode without optimizing  
✅ **Do:** Remove unused columns; aggregate old data

---

## Performance Benchmarks

| Metric | Expected | Target |
|--------|----------|--------|
| Page Load Time | < 3 seconds | < 2 seconds |
| Filter Response | < 1 second | < 500ms |
| Visual Count | 15–20 per page | ≤ 10 for optimal |
| Refresh Time | 5–10 minutes | < 5 minutes |
| File Size | 10–20 MB | < 50 MB |

---

## Support Resources

**Power BI Learning:**
- https://learn.microsoft.com/power-bi/create-reports/
- https://learn.microsoft.com/dax/dax-overview
- YouTube: "Power BI for Business Analysts"

**Community & Forums:**
- Power BI Community: https://community.powerbi.com
- Stack Overflow: [power-bi] tag
- Microsoft Tech Community: https://techcommunity.microsoft.com

**Advanced Topics (Optional):**
- Row-Level Security (RLS)
- Incremental Refresh
- Composite Models
- Performance Analyzer
- Query Folding

---

## Next Steps After Dashboard Creation

1. **Share with Stakeholders**
   - Publish to Power BI Service
   - Set up row-level security if needed
   - Create usage training guide

2. **Monitoring & Maintenance**
   - Track refresh failures
   - Monitor performance
   - Collect user feedback

3. **Iteration & Enhancement**
   - Add new KPIs based on feedback
   - Expand to additional data sources
   - Create drill-through pages

4. **Documentation**
   - Maintain data dictionary
   - Document business logic
   - Create user guide

---

## Success Criteria

✅ Dashboard loads in < 3 seconds  
✅ All slicers work without errors  
✅ Response rate calculations match Excel/notebooks  
✅ Segment drill-down shows correct detail rows  
✅ Users can export data for analysis  
✅ Refresh completes without failures  
✅ Dashboard accessible to all stakeholders  

---

## Troubleshooting Quick Reference

| Problem | Solution |
|---------|----------|
| "Column not found" error | Verify column names match exactly (case-sensitive) |
| Measures showing blank | Check data type compatibility; use COERCE functions |
| Slicer not filtering | Enable visual interactions; verify slicer column |
| Performance slow | Reduce detail rows; hide unused columns; aggregate |
| File won't save | Check file permissions; free up disk space |
| Refresh failing | Verify CSV file path; check file access permissions |

---

## Estimated Timeline

- **Setup:** 15 min
- **Data Import:** 15 min
- **Measures:** 60 min
- **Dashboard Design:** 90 min
- **Formatting:** 45 min
- **Testing:** 30 min
- **Publishing:** 15 min

**Total Time:** ~4 hours (includes breaks)

---

## Approval & Sign-Off

- [ ] Data import verified
- [ ] Formulas tested and validated
- [ ] Dashboard pages complete
- [ ] Formatting and branding applied
- [ ] All slicers functional
- [ ] Performance acceptable
- [ ] Ready for stakeholder review

**Dashboard Status: READY FOR DEVELOPMENT**

---

*Next: Open Power BI Desktop and start with the Data Import phase*

*Questions? Refer to POWERBI_SETUP_GUIDE.md for detailed instructions*
