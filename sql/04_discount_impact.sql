-- Margin by discount band: does discounting pay off?
SELECT
    CASE
        WHEN discount = 0     THEN '0%'
        WHEN discount <= 0.03 THEN '1-3%'
        WHEN discount <= 0.06 THEN '4-6%'
        WHEN discount <= 0.09 THEN '7-9%'
        ELSE '10%+'
    END                                          AS discount_band,
    COUNT(*)                                     AS order_lines,
    ROUND(SUM(sales), 0)                         AS revenue,
    ROUND(100.0 * SUM(profit) / SUM(sales), 1)   AS margin_pct,
    ROUND(100.0 * AVG(CASE WHEN profit < 0 THEN 1 ELSE 0 END), 1) AS pct_lines_loss_making
FROM orders
GROUP BY 1
ORDER BY MIN(discount);
