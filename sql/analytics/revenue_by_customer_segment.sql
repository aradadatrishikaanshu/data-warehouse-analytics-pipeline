SELECT
    c.segment,
    ROUND(SUM(f.net_amount), 2) AS revenue,
    COUNT(DISTINCT f.order_id) AS order_count
FROM fact_sales f
JOIN dim_customer c ON f.customer_key = c.customer_key
GROUP BY c.segment
ORDER BY revenue DESC;
