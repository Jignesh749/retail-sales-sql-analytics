-- Shipping speed and cost by ship mode and order priority
SELECT
    ship_mode,
    order_priority,
    COUNT(*)                                             AS order_lines,
    ROUND(AVG(DATE_DIFF('day', order_date, ship_date)), 2) AS avg_days_to_ship,
    ROUND(100.0 * SUM(shipping_cost) / SUM(sales), 2)    AS shipping_cost_pct_of_sales
FROM orders
GROUP BY 1, 2
ORDER BY 1, avg_days_to_ship;
