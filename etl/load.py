from pathlib import Path
from etl.extract import extract
from etl.transform import transform, save_staging

def run():
    data = extract()
    customers, products, orders = transform(data)
    save_staging(customers, products, orders)
    print("ETL completed successfully.")
    print(f"Customers: {len(customers)}")
    print(f"Products: {len(products)}")
    print(f"Fact sales rows: {len(orders)}")

if __name__ == "__main__":
    run()
