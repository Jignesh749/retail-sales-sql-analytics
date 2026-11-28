-- RFM customer segmentation (recency, frequency, monetary) using NTILE scores
WITH snapshot AS (SELECT MAX(order_date) + INTERVAL 1 DAY AS d FROM orders),
cust AS (
    SELECT
        customer_name,
        DATE_DIFF('day', MAX(order_date), (SELECT d FROM snapshot)) AS recency_days,
        COUNT(DISTINCT order_id)                                     AS frequency,
        SUM(sales)                                                   AS monetary
    FROM orders
    GROUP BY 1
),
scored AS (
    SELECT *,
        NTILE(4) OVER (ORDER BY recency_days DESC) AS r,
        NTILE(4) OVER (ORDER BY frequency)         AS f,
        NTILE(4) OVER (ORDER BY monetary)          AS m
    FROM cust
)
SELECT
    CASE
        WHEN r >= 3 AND f >= 3 AND m >= 3 THEN 'Champions'
        WHEN r >= 3 AND f <= 2             THEN 'New / Promising'
        WHEN r <= 2 AND f >= 3             THEN 'At risk (were loyal)'
        WHEN r <= 2 AND f <= 2             THEN 'Hibernating'
        ELSE 'Regular'
    END                               AS segment,
    COUNT(*)                          AS customers,
    ROUND(AVG(recency_days), 0)       AS avg_recency_days,
    ROUND(AVG(frequency), 1)          AS avg_orders,
    ROUND(SUM(monetary), 0)           AS revenue,
    ROUND(100.0 * SUM(monetary) / SUM(SUM(monetary)) OVER (), 1) AS share_of_revenue_pct
FROM scored
GROUP BY 1
ORDER BY revenue DESC;
