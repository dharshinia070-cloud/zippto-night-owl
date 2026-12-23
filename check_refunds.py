
import pandas as pd

df = pd.read_csv("data/cleaned_orders.csv")

print("=" * 55)
print("REFUND VALIDATION")
print("=" * 55)

refunds = df[df["gmv"] < 0]

print("\nNegative GMV rows:", len(refunds))

print("\nStatus distribution:")
print(refunds["status"].value_counts())

print("\nSample negative GMV records:")
print(
    refunds[
        ["order_id", "status", "gmv",
         "discount", "delivery_fee"]
    ].head(10).to_string(index=False)
)

print("\nRefund status with negative GMV:")
print(
    df.groupby("status")["gmv"]
    .agg(["count", "min", "max"])
)

print("\nREFUND VALIDATION COMPLETED")
