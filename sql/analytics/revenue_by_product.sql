SELECT
    p.product_name,
    SUM(f.quantity) AS units_sold,
    ROUND(SUM(f.net_amount), 2) AS revenue
FROM fact_sales f
JOIN dim_product p ON f.product_key = p.product_key
GROUP BY p.product_name
ORDER BY revenue DESC;
