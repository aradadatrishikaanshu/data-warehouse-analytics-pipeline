# Data Warehouse & Analytics Pipeline

A portfolio data engineering project demonstrating ETL/ELT, staging,
dimensional modeling, star-schema design, SQL transformations, and analytical
warehouse patterns for Snowflake and Amazon Redshift.

> The datasets are synthetic and created for portfolio/learning purposes.

## Architecture

```text
Customers / Products / Orders
            |
            v
       Python Extract
            |
            v
    Cleaning & Validation
            |
            v
         Staging
            |
            v
     Dimensional Model
      /             \
Dimensions        Fact Sales
      \             /
       \           /
        v         v
      Snowflake / Redshift
            |
            v
      Analytical SQL
```

## Technology Stack

- Python
- SQL
- ETL / ELT
- Snowflake
- Amazon Redshift
- Dimensional Modeling
- Star Schema
- pandas
- pytest

## Repository Structure

- `data/raw/` — source datasets
- `etl/` — extract, transform, and load logic
- `data/staging/` — generated staging output
- `sql/staging/` — staging DDL
- `sql/dimensions/` — dimension tables
- `sql/facts/` — fact tables
- `sql/analytics/` — business analytics queries
- `sql/snowflake/` — Snowflake warehouse DDL
- `sql/redshift/` — Amazon Redshift warehouse DDL
- `models/` — dimensional-model documentation
- `tests/` — automated tests

## Run Locally

```bash
git clone <your-repository-url>
cd data-warehouse-analytics-pipeline

python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the ETL:

```bash
python -m etl.load
```

Run tests:

```bash
pytest -q
```

## Dimensional Model

The core warehouse model uses a star schema:

- `dim_customer`
- `dim_product`
- `fact_sales`

`fact_sales` contains measurable sales events and foreign keys to the
dimensions.

## Data Quality

The sample source data intentionally includes invalid records so the pipeline
demonstrates practical cleaning:
- duplicate order IDs
- invalid customer reference
- invalid product reference
- negative quantity

## Snowflake and Redshift

The repository contains separate warehouse DDL under:

```text
sql/snowflake/
sql/redshift/
```

The local pipeline does not require a live cloud account. These scripts provide
warehouse-ready schemas that can be executed after configuring the respective
platform.

## Analytics Examples

The SQL layer includes:
- revenue by product
- revenue by customer segment
- monthly revenue

## Interview Talking Points

1. I separated raw, staging, dimensional, and analytical layers.
2. I used a star schema because it simplifies analytical queries and reporting.
3. The fact table stores measurable events while dimensions provide descriptive context.
4. The Python pipeline handles extraction and data-quality filtering.
5. The SQL layer is designed to support an ELT approach inside a cloud warehouse.
6. Snowflake and Redshift scripts are kept separate because warehouse SQL and
   operational patterns can differ.
7. In production, I would add orchestration, incremental loads, metadata,
   monitoring, secrets management, and a cloud object-storage landing zone.

## Disclaimer

This project uses synthetic data and is intended for portfolio and learning use.
