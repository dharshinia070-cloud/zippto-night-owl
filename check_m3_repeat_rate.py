
import pandas as pd

# Load data
orders = pd.read_csv("data/cleaned_orders.csv")

orders["created_at_ist"] = pd.to_datetime(
    orders["created_at_ist"]
)

# Filter analysis period
orders = orders[
    orders["created_at_ist"] >= "2026-09-28"
].copy()

# Remove refund rows
orders = orders[
    ~orders["order_id"].astype(str).str.endswith("-R")
].copy()

# Night orders: 12 AM to 3:59 AM
night_orders = orders[
    orders["created_at_ist"].dt.hour.between(0, 3)
].copy()

# Count orders per customer
customer_counts = (
    night_orders.groupby("customer_id")["order_id"]
    .count()
)

total_customers = customer_counts.shape[0]

repeat_customers = (
    customer_counts >= 2
).sum()

repeat_rate = (
    repeat_customers / total_customers * 100
)

print("TOTAL NIGHT CUSTOMERS:", total_customers)
print("REPEAT NIGHT CUSTOMERS:", repeat_customers)
print("NIGHT REPEAT RATE:", round(repeat_rate, 2), "%")
