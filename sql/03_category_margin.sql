-- Which sub-categories make or lose money?
SELECT
    product_category,
    product_sub_category,
    ROUND(SUM(sales), 0)                        AS revenue,
    ROUND(SUM(profit), 0)                       AS profit,
    ROUND(100.0 * SUM(profit) / SUM(sales), 1)  AS margin_pct,
    ROUND(AVG(discount) * 100, 1)               AS avg_discount_pct
FROM orders
GROUP BY 1, 2
ORDER BY profit;
