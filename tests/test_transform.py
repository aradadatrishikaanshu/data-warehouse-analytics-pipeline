import pandas as pd
from etl.transform import transform

def test_invalid_orders_are_removed():
    customers = pd.DataFrame({
        "customer_id": ["C1"], "customer_name": ["Test"],
        "segment": ["SMB"], "state": ["TN"]
    })
    products = pd.DataFrame({
        "product_id": ["P1"], "product_name": ["Test Product"],
        "category": ["Software"], "unit_price": [100.0]
    })
    orders = pd.DataFrame({
        "order_id": ["O1", "O2"],
        "customer_id": ["C1", "C1"],
        "product_id": ["P1", "P1"],
        "order_date": ["2026-01-01", "2026-01-02"],
        "quantity": [2, -1],
        "discount": [0.0, 0.0]
    })

    _, _, result = transform({
        "customers": customers,
        "products": products,
        "orders": orders
    })

    assert len(result) == 1
    assert result.iloc[0]["net_amount"] == 200.0
