-- Generic SQL staging layer.
CREATE TABLE stg_customer (
    customer_id VARCHAR(20),
    customer_name VARCHAR(200),
    segment VARCHAR(50),
    state VARCHAR(10)
);

CREATE TABLE stg_product (
    product_id VARCHAR(20),
    product_name VARCHAR(200),
    category VARCHAR(100),
    unit_price DECIMAL(12,2)
);

CREATE TABLE stg_order (
    order_id VARCHAR(20),
    customer_id VARCHAR(20),
    product_id VARCHAR(20),
    order_date DATE,
    quantity INTEGER,
    discount DECIMAL(5,4)
);
