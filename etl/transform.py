from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
STAGING = ROOT / "data" / "staging"

def transform(data):
    customers = data["customers"].drop_duplicates("customer_id").copy()
    products = data["products"].drop_duplicates("product_id").copy()
    orders = data["orders"].copy()

    orders["order_date"] = pd.to_datetime(orders["order_date"], errors="coerce")
    orders["quantity"] = pd.to_numeric(orders["quantity"], errors="coerce")
    orders["discount"] = pd.to_numeric(orders["discount"], errors="coerce")

    orders = orders.dropna(subset=["order_id", "customer_id", "product_id", "order_date"])
    orders = orders[orders["quantity"] > 0]
    orders = orders[orders["discount"].between(0, 1)]
    orders = orders.drop_duplicates("order_id")

    orders = orders[
        orders["customer_id"].isin(customers["customer_id"])
        & orders["product_id"].isin(products["product_id"])
    ]

    enriched = orders.merge(products, on="product_id", how="inner")
    enriched = enriched.merge(customers, on="customer_id", how="inner")

    enriched["gross_amount"] = enriched["quantity"] * enriched["unit_price"]
    enriched["discount_amount"] = enriched["gross_amount"] * enriched["discount"]
    enriched["net_amount"] = enriched["gross_amount"] - enriched["discount_amount"]

    return customers, products, enriched

def save_staging(customers, products, orders):
    STAGING.mkdir(parents=True, exist_ok=True)
    customers.to_csv(STAGING / "dim_customer_stage.csv", index=False)
    products.to_csv(STAGING / "dim_product_stage.csv", index=False)
    orders.to_csv(STAGING / "fact_sales_stage.csv", index=False)
