-- Monthly revenue with a 3-month moving average
SELECT
    DATE_TRUNC('month', order_date)              AS month,
    ROUND(SUM(sales), 0)                         AS revenue,
    ROUND(AVG(SUM(sales)) OVER (ORDER BY DATE_TRUNC('month', order_date)
                                ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 0) AS revenue_3m_avg
FROM orders
GROUP BY 1
ORDER BY 1;
