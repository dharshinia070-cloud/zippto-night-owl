
import pandas as pd

orders = pd.read_csv("data/m2_order_level.csv")
summary = pd.read_csv("data/m2_city_summary.csv")

night = orders[orders["hour_band"] == "Night"].copy()

print("=" * 60)
print("STORE COST ALLOCATION CHECK")
print("=" * 60)

print("\nOrder-level store cost by city:")

detail = (
    night.groupby("city")
    .agg(
        orders=("order_id", "count"),
        store_cost=("allocated_store_cost", "sum"),
        contribution=("contribution", "sum")
    )
    .reset_index()
)

print(detail.to_string(index=False))

print("\nSummary contribution by city:")

city_summary = summary[
    summary["hour_band"] == "Night"
][["city", "total_contribution"]]

comparison = detail.merge(
    city_summary,
    on="city"
)

comparison["difference"] = (
    comparison["total_contribution"]
    - comparison["contribution"]
)

print(comparison.to_string(index=False))

print("\nStore cost total:")
print(detail["store_cost"].sum())

print("\nDifference total:")
print(comparison["difference"].sum())

print("\nSTORE ALLOCATION CHECK COMPLETED")
