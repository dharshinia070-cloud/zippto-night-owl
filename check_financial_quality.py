
import pandas as pd

df = pd.read_csv("data/cleaned_orders.csv")

columns = [
    "gmv",
    "discount",
    "delivery_fee"
]

print("=" * 55)
print("FINANCIAL DATA VALIDATION")
print("=" * 55)

for col in columns:
    print(f"\n{col.upper()}")

    print("Missing:", df[col].isnull().sum())
    print("Negative:", (df[col] < 0).sum())
    print("Zero:", (df[col] == 0).sum())
    print("Minimum:", df[col].min())
    print("Maximum:", df[col].max())

print("\n" + "=" * 55)
print("FINANCIAL CHECK COMPLETED")
print("=" * 55)
