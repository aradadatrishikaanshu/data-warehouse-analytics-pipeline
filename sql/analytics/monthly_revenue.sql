SELECT
    DATE_TRUNC('month', order_date) AS sales_month,
    ROUND(SUM(net_amount), 2) AS revenue
FROM fact_sales
GROUP BY DATE_TRUNC('month', order_date)
ORDER BY sales_month;
