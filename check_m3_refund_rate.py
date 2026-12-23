
import pandas as pd

orders = pd.read_csv("data/cleaned_orders.csv")

orders["created_at_ist"] = pd.to_datetime(
    orders["created_at_ist"]
)

orders = orders[
    orders["created_at_ist"] >= "2026-09-28"
].copy()

# Separate original and refund records
is_refund = orders["order_id"].astype(str).str.endswith("-R")

originals = orders[~is_refund].copy()
refunds = orders[is_refund].copy()

# Classify original orders
originals["hour_band"] = originals[
    "created_at_ist"
].dt.hour.apply(
    lambda h: "Night" if 0 <= h < 4 else "Day"
)

# Link refunds to original orders
originals["original_order_id"] = originals["order_id"]

refunds["original_order_id"] = (
    refunds["order_id"].astype(str)
    .str.replace(r"-R$", "", regex=True)
)

refunds = refunds.merge(
    originals[["original_order_id", "hour_band"]],
    on="original_order_id",
    how="left"
)

refunds["refund_amount"] = refunds["gmv"].abs()

# Calculate gross GMV
gross = originals.groupby("hour_band")["gmv"].sum()

# Calculate refund GMV
refund = refunds.groupby("hour_band")["refund_amount"].sum()

result = pd.DataFrame({
    "gross_gmv": gross,
    "refund_gmv": refund
}).fillna(0)

result["refund_rate"] = (
    result["refund_gmv"] / result["gross_gmv"] * 100
)

print("\n--- REFUND RATE VALIDATION ---")
print(result.round(2))
