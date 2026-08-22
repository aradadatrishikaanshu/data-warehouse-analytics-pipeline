# Architecture

```text
Source CSVs
    |
    v
Extract
    |
    v
Staging / Validation
    |
    v
Transform
    |
    +-----------------------------+
    |                             |
    v                             v
Dimension Tables              Fact Sales
    |                             |
    +-------------+---------------+
                  |
                  v
          Snowflake / Redshift
                  |
                  v
            Analytics SQL
```

## ETL/ELT approach

The local implementation demonstrates ETL with Python. The SQL layer is
intentionally warehouse-oriented so the same model can be implemented as ELT:
load raw/staging data first, then execute transformations in Snowflake or
Amazon Redshift.

## Data quality

The raw order source deliberately contains:
- a duplicate order
- an unknown customer
- an unknown product
- a negative quantity

The transformation layer filters these records before the analytical fact
table is created.
