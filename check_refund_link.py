import pandas as pd

df = pd.read_csv("data/cleaned_orders.csv")

refunds = df[df["status"] == "REFUNDED"].copy()

# Remove -R suffix to identify original order ID
refunds["original_order_id"] = refunds["order_id"].str.replace(
    "-R", "", regex=False
)

original_ids = set(df["order_id"])

refunds["original_exists"] = refunds["original_order_id"].isin(
    original_ids
)

print("=" * 50)
print("REFUND LINK VALIDATION")
print("=" * 50)

print("Total refund records:", len(refunds))
print("Original orders found:", refunds["original_exists"].sum())
print("Original orders missing:", (~refunds["original_exists"]).sum())

print("\nSample refund links:")
print(
    refunds[
        ["order_id", "original_order_id", "original_exists"]
    ].head(10).to_string(index=False)
)

print("\nREFUND LINK VALIDATION COMPLETED")