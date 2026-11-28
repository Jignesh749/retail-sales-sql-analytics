-- Revenue, profit and margin by province, ranked
SELECT
    province,
    ROUND(SUM(sales), 0)                          AS revenue,
    ROUND(SUM(profit), 0)                         AS profit,
    ROUND(100.0 * SUM(profit) / SUM(sales), 1)    AS margin_pct,
    ROUND(100.0 * SUM(sales) / SUM(SUM(sales)) OVER (), 1) AS share_of_revenue_pct,
    RANK() OVER (ORDER BY SUM(profit) DESC)       AS profit_rank
FROM orders
GROUP BY province
ORDER BY revenue DESC;
