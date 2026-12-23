
import pandas as pd

# Load datasets
df = pd.read_csv("data/m2_order_level.csv")
summary = pd.read_csv("data/m2_city_summary.csv")

print("=" * 60)
print("NIGHT CONTRIBUTION COST INVESTIGATION")
print("=" * 60)

# Filter Night orders
night = df[df["hour_band"] == "Night"].copy()

# Check missing values
print("\nMissing values in Night data:")

print(
    night[
        [
            "net_revenue",
            "rider_cost",
            "packaging_cost",
            "allocated_store_cost",
            "contribution"
        ]
    ].isna().sum()
)

# Calculate city-wise Night contribution
result = (
    night.groupby("city")
    .agg(
        orders=("order_id", "count"),
        net_revenue=("net_revenue", "sum"),
        rider_cost=("rider_cost", "sum"),
        packaging_cost=("packaging_cost", "sum"),
        allocated_store_cost=("allocated_store_cost", "sum"),
        contribution=("contribution", "sum")
    )
    .reset_index()
)

# Recalculate contribution
result["recalculated_contribution"] = (
    result["net_revenue"]
    - result["rider_cost"]
    - result["packaging_cost"]
    - result["allocated_store_cost"]
)

print("\nNIGHT TOTALS BY CITY:")
print(result.to_string(index=False))

# Compare with city summary
comparison = summary[
    summary["hour_band"] == "Night"
].merge(
    result,
    on="city",
    suffixes=("_summary", "_detail")
)

comparison["contribution_difference"] = (
    comparison["total_contribution"]
    - comparison["contribution"]
)

print("\nSUMMARY VS ORDER-LEVEL DIFFERENCE:")

print(
    comparison[
        [
            "city",
            "total_contribution",
            "contribution",
            "contribution_difference"
        ]
    ].to_string(index=False)
    )

print("\nTOTAL CONTRIBUTION DIFFERENCE:")

print(
    comparison["contribution_difference"].sum()
)

print("\nINVESTIGATION COMPLETED")
