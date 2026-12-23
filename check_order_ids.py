import pandas as pd

df = pd.read_csv("data/cleaned_orders.csv")

print("=" * 55)
print("ORDER ID VALIDATION")
print("=" * 55)

print("\nMissing Order IDs:", df["order_id"].isna().sum())

print("Duplicate Order IDs:", df["order_id"].duplicated().sum())

print("\nRefund IDs ending with -R:")
print(df["order_id"].str.endswith("-R", na=False).sum())

print("\nOriginal Order IDs:")
print((~df["order_id"].str.endswith("-R", na=False)).sum())

print("\nORDER ID VALIDATION COMPLETED")