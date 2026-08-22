CREATE SCHEMA IF NOT EXISTS analytics;

CREATE TABLE IF NOT EXISTS analytics.dim_customer (
    customer_key INTEGER,
    customer_id VARCHAR(20),
    customer_name VARCHAR(200),
    segment VARCHAR(50),
    state VARCHAR(10)
);

CREATE TABLE IF NOT EXISTS analytics.dim_product (
    product_key INTEGER,
    product_id VARCHAR(20),
    product_name VARCHAR(200),
    category VARCHAR(100),
    unit_price DECIMAL(12,2)
);

CREATE TABLE IF NOT EXISTS analytics.fact_sales (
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
