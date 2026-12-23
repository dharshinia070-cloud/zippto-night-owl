import pandas as pd

orders = pd.read_csv("data/cleaned_orders.csv")
customers = pd.read_csv("data/customers.csv")
stores = pd.read_csv("data/stores.csv")
riders = pd.read_csv("data/riders.csv")

print("=" * 55)
print("REFERENCE LINK VALIDATION")
print("=" * 55)

checks = [
    ("customer_id", customers, "customer_id"),
    ("store_id", stores, "store_id"),
    ("rider_id", riders, "rider_id")
]

for order_col, master_df, master_col in checks:

    order_ids = set(orders[order_col].dropna())
    master_ids = set(master_df[master_col].dropna())

    missing_links = order_ids - master_ids

    print(f"\n{order_col.upper()}")

    print("Unique IDs in orders:", len(order_ids))
    print("IDs in master file:", len(master_ids))
    print("Unmatched IDs:", len(missing_links))
    print("Missing values in orders:", orders[order_col].isna().sum())

print("\nREFERENCE LINK VALIDATION COMPLETED")