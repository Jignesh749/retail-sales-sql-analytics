# Retail Sales Analytics with SQL: Canadian Superstore

An end-to-end analysis of **8,399 order lines (2009–2012)** from a Canadian office-supplies retailer across all 13 provinces and territories. It uses SQL (DuckDB) for the analysis, Python for reporting, and an interactive Streamlit + Plotly dashboard.

![Monthly revenue](reports/monthly_revenue.png)

## Business questions answered

| # | Question | SQL file | Techniques |
|---|---|---|---|
| 1 | How are revenue, profit and margin trending year over year? | `01_kpis_by_year.sql` | CTE, `LAG()` window |
| 2 | Which provinces drive revenue and which are most profitable? | `02_province_performance.sql` | `RANK()`, share-of-total window |
| 3 | Which product sub-categories lose money? | `03_category_margin.sql` | grouped aggregates |
| 4 | Does discounting pay off? | `04_discount_impact.sql` | `CASE` banding |
| 5 | What does the monthly trend look like? | `05_monthly_trend.sql` | moving-average window frame |
| 6 | Who are our best and at-risk customers? | `06_rfm_segments.sql` | RFM scoring with `NTILE()` |
| 7 | Are we paying for faster shipping we don't get? | `07_shipping.sql` | date arithmetic |

## Key findings

1. **Revenue fell 15.7% in 2010** and only partly recovered (+8.2% in 2012). Margin dropped to its lowest level (9.2%) in 2012, so the recovery was bought with lower profitability.
2. **Tables and bookcases lose money.** Tables brought in $1.9M of revenue but **lost $99K**, and bookcases lost $34K. Both sit at roughly 5% average discount, so the problem is pricing or shipping cost on bulky items, not just discounting.
3. **Discounts above 3% roughly halve margin:** 13.6% at 1–3% discount versus 8.4–8.6% at 4–9% and 6.4% at 10%+. The share of loss-making order lines rises from 47% to 56%.
4. **Ontario is the biggest market** (20.5% of revenue, the #1 profit contributor). **New Brunswick has the best margin** (16.9%). **Nunavut barely breaks even** (2.4%), likely because of northern shipping costs.
5. **187 "Champion" customers generate 42.9% of revenue.** Another **145 "at-risk" customers** (once loyal, no order in ~10 months) account for 23.2%, which makes them the obvious win-back target.

![Sub-category profit](reports/subcategory_profit.png)

### Recommendations
- Review pricing and freight for tables and bookcases, or move them to a ship-to-store model.
- Cap routine discounts at 3%, and require approval above that.
- Launch a win-back campaign for the 145 at-risk customers before chasing new ones.

![Province margin](reports/province_margin.png)

## Interactive dashboard

```bash
streamlit run dashboard.py
```

Filter by year, province and customer segment to see revenue, profit, margin and orders KPIs, a monthly trend, a province bar chart, a category treemap and the top customers.

## Run it yourself

```bash
pip install -r requirements.txt
python run_analysis.py   # runs all SQL, writes CSVs and charts to reports/
pytest -q                # SQL logic tests on a tiny hand-made table + data checks
streamlit run dashboard.py
```

## Data

Canadian "Superstore Sales" sample dataset (Tableau sample data, via [curran/data](https://github.com/curran/data)), downloaded automatically. During cleaning I handled old Mac line endings and Latin-1 encoding, dropped a blank trailing row, parsed dates, and fixed the "Saskachewan" province typo.

## Project structure

```
├── sql/              # 7 standalone, commented SQL queries
├── src/db.py         # load + clean CSV into DuckDB
├── run_analysis.py   # run queries -> reports/*.csv + charts
├── dashboard.py      # Streamlit + Plotly dashboard
├── tests/            # pytest checks for the SQL logic
└── reports/          # query outputs and charts
```

## Tech stack

SQL (DuckDB) · Python · pandas · Matplotlib · Plotly · Streamlit · pytest

---
Built by **Jignesh Vaghela** · [LinkedIn](https://www.linkedin.com/in/jigneshvaghela0205)
