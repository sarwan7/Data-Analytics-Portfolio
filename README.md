# E-commerce Sales Analytics

A portfolio-ready end-to-end Python data analytics project using a **synthetic** e-commerce orders dataset. It demonstrates data cleaning, KPI reporting, business analysis, and visualization.

## Business questions
- What is the revenue from completed orders?
- Which product categories and regions generate the most revenue?
- How does revenue trend month by month?
- Which payment methods are most frequently used?

## Tools
Python, Pandas, Matplotlib.

## Run locally
```bash
pip install -r requirements.txt
python sales_analysis.py
```
The script reads `data/ecommerce_orders_raw.csv` and creates reports and charts in `outputs/`.

## Data cleaning
The raw data intentionally includes duplicate order IDs, missing values, and inconsistent text formatting. The script standardizes text, parses dates and numeric fields, removes duplicate order IDs, fills selected missing values, and calculates gross and discounted net sales.

## Metric definition
Completed revenue includes only orders whose status is `Completed`.
`Net Sales = Quantity × Unit Price × (1 − Discount)`

## Outputs generated
- `business_kpis.csv` — key business metrics
- `cleaned_orders.csv` — cleaned dataset
- `category_sales.csv` and `region_sales.csv` — revenue summaries
- `monthly_sales.csv` — monthly revenue
- `payment_method_orders.csv` — completed orders by payment method
- PNG charts for category, region, monthly revenue, and payment methods

**Important:** The dataset is synthetic for learning and portfolio demonstration. It is not real client data or audited financial reporting.
