/* Power Query (M Language) Script for Power BI
   Paste this into Power BI Power Query Editor
   Name the query: BankMarketing
*/

let
    // Source: Load CSV file
    Source = Csv.Document(
        File.Contents(
            "c:\Resume_prep\BANK MARKETING CUSTOMER SEGMENTATION & CAMPAIGN ANALYTICS\data\processed\bank_marketing_powerbi.csv"
        ),
        [Delimiter = ",", Columns = 23, Encoding = 65001, QuoteStyle = QuoteStyle.None]
    ),
    
    // Promote headers
    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    
    // Change data types
    #"Changed Type" = Table.TransformColumnTypes(
        #"Promoted Headers",
        {
            {"age", Int64.Type},
            {"job", Text.Type},
            {"marital", Text.Type},
            {"education", Text.Type},
            {"default", Text.Type},
            {"balance", Int64.Type},
            {"housing", Text.Type},
            {"loan", Text.Type},
            {"contact", Text.Type},
            {"day", Int64.Type},
            {"month", Text.Type},
            {"duration", Int64.Type},
            {"campaign", Int64.Type},
            {"pdays", Int64.Type},
            {"previous", Int64.Type},
            {"poutcome", Text.Type},
            {"y", Text.Type},
            {"y_binary", Int64.Type},
            {"segment", Text.Type},
            {"age_group", Text.Type},
            {"balance_tier", Text.Type},
            {"duration_category", Text.Type},
            {"campaign_frequency", Text.Type}
        }
    ),
    
    // Add custom columns for additional metrics
    #"Added Responder" = Table.AddColumn(
        #"Changed Type",
        "Responder",
        each if [y_binary] = 1 then "Yes" else "No",
        Text.Type
    ),
    
    #"Added Response Value" = Table.AddColumn(
        #"Added Responder",
        "Response Index",
        each if [y_binary] = 1 then 100 else 0,
        Int64.Type
    ),
    
    // Final table
    #"Final Query" = #"Added Response Value"
in
    #"Final Query"

// ==============================================================================
// ADVANCED POWER QUERY FEATURES (Optional)
// ==============================================================================

// Date Intelligence (uncomment if you want date hierarchy)
/*
let
    Source = BankMarketing,
    #"Added Year" = Table.AddColumn(Source, "Year", each 2013, Int64.Type),
    #"Added Date" = Table.AddColumn(
        #"Added Year",
        "Contact Date",
        each Date.FromText([Year] & "-" & Text.PadStart(Text.From(List.PositionOf({"jan","feb","mar","apr","may","jun","jul","aug","sep","oct","nov","dec"}, [month]) + 1), 2, "0") & "-" & Text.PadStart(Text.From([day]), 2, "0")),
        Date.Type
    )
in
    #"Added Date"
*/

// ==============================================================================
// REFRESH SCHEDULE (Power BI Service)
// ==============================================================================
/* 
In Power BI Service:
1. Click on dataset
2. Select "Settings" (gear icon)
3. Go to "Scheduled refresh"
4. Toggle ON
5. Set refresh frequency:
   - Daily at 2:00 AM (recommended)
   - Or weekly on Monday
6. Click "Apply"

Note: Free Power BI (Desktop) only: 8x daily refresh limit
Note: Pro/Premium: Unlimited refresh available
*/

// ==============================================================================
// DATA QUALITY CHECKS (Power Query Diagnostics)
// ==============================================================================
/*
Common issues to check:
1. Nulls: Table.IsNull([column_name])
2. Errors: Table.SelectRows(source, each [column] <> null)
3. Duplicates: Table.Distinct(source)
4. Data type mismatch: Table.TransformColumnTypes()

Quality Report DAX:
Total Nulls = COUNTA(FILTER(BankMarketing, BankMarketing[age] = BLANK()))
Null % = DIVIDE([Total Nulls], COUNTA(BankMarketing[age]), 0)
*/
