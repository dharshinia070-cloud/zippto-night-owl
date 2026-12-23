import pandas as pd

orders = pd.read_csv("data/m2_order_level.csv")
summary = pd.read_csv("data/m2_city_summary.csv")

print("=" * 60)
print("CITY SUMMARY RECONCILIATION")
print("=" * 60)

# Recalculate directly from order-level data
calculated = (
    orders.groupby(["city", "hour_band"])
    .agg(
        orders=("order_id", "count"),
        total_contribution=("contribution", "sum")
    )
    .reset_index()
)

calculated["contribution_per_order"] = (
    calculated["total_contribution"] / calculated["orders"]
)

# Compare with existing summary
comparison = summary.merge(
    calculated,
    on=["city", "hour_band"],
    how="outer",
    suffixes=("_summary", "_calculated"),
    indicator=True
)

print("\nCity-wise comparison:")
print(comparison.to_string(index=False))

print("\nUnmatched rows:")
print((comparison["_merge"] != "both").sum())

print("\nOrder count differences:")
print(
    (comparison["orders_summary"] -
     comparison["orders_calculated"]).abs().sum()
)

print("\nContribution differences:")
print(
    (comparison["total_contribution_summary"] -
     comparison["total_contribution_calculated"]).abs().sum()
)

print("\nCITY RECONCILIATION COMPLETED")