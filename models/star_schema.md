# Star Schema

```text
                   +----------------+
                   | dim_customer   |
                   |----------------|
                   | customer_key PK|
                   | customer_id    |
                   | segment        |
                   | state          |
                   +-------+--------+
                           |
                           |
+----------------+         v          +----------------+
| dim_product    | ---> fact_sales <---| date dimension |
|----------------|         |          |                |
| product_key PK |         |          +----------------+
| product_id     |         |
| category       |         |
| unit_price     |         |
+----------------+         |
                           v
                     Analytical Queries
```

## Fact table

`fact_sales` stores measurable business events:
quantity, gross amount, discount amount, and net amount.

## Dimensions

`dim_customer` describes the customer.

`dim_product` describes the product.

A production implementation can add a `dim_date` table and slowly changing
dimension logic when historical attribute tracking is required.
