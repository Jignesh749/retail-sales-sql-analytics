-- Headline KPIs by year, with year-over-year growth (window function)
WITH yearly AS (
    SELECT
        EXTRACT(year FROM order_date)          AS year,
        COUNT(DISTINCT order_id)               AS orders,
        COUNT(DISTINCT customer_name)          AS customers,
        ROUND(SUM(sales), 0)                   AS revenue,
        ROUND(SUM(profit), 0)                  AS profit
    FROM orders
    GROUP BY 1
)
SELECT
    year, orders, customers, revenue, profit,
    ROUND(100.0 * profit / revenue, 1)                                   AS margin_pct,
    ROUND(revenue / orders, 0)                                           AS avg_order_value,
    ROUND(100.0 * (revenue / LAG(revenue) OVER (ORDER BY year) - 1), 1)  AS revenue_yoy_pct
FROM yearly
ORDER BY year;
