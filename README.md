An interactive Business Intelligence (BI) dashboard built in **Tableau Public** using an original retail sales dataset prepared and cleaned with **Python (pandas)** in **VS Code**.

- `Data/raw_sales_data.csv` — Raw retail sales dataset with duplicates, missing region values, and uncleaned text fields.
- `Data/CleanedSalesData.csv` — Cleaned dataset (23 records) with calculated `Gross_Sales`, `Discount_Amount`, `Net_Sales`, and `Estimated_Profit`.
- `Scripts/CleanData.py` — Python cleaning and feature-engineering script.
- `tableau/` — Packaged Tableau workbook (`.twbx`) / workbook files.
- `README.md` — Project documentation and key insights.

- **Monthly Sales Trend:** Line chart of monthly `Net_Sales` with profit context.
- **Sales by Category:** Horizontal bar chart across `Electronics`, `Furniture`, and `Office Supplies` colored by `Estimated_Profit`.
- **Customer Segment Analysis:** Breakdown across `Consumer`, `Corporate`, and `Home Office` with units sold and profit coloring.
- **Regional Performance:** Regional sales and profit breakdown across `North`, `South`, `East`, `West`, and `Central`.
- **Interactive Controls:** Global filters (`Product_Category`, `Customer_Segment`) and click-to-filter actions.
