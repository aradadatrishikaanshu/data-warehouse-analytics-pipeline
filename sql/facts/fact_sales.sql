CREATE TABLE fact_sales (
    sales_key INTEGER,
    order_id VARCHAR(20),
    customer_key INTEGER,
    product_key INTEGER,
    order_date DATE,
    quantity INTEGER,
    gross_amount DECIMAL(14,2),
    discount_amount DECIMAL(14,2),
    net_amount DECIMAL(14,2)
);
