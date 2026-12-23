
import pandas as pd

df = pd.read_csv("data/m2_order_level.csv")
summary = pd.read_csv("data/m2_city_summary.csv")

night = df[df["hour_band"] == "Night"].copy()

print("=" * 60)
print("REFUND ADJUSTMENT INVESTIGATION")
print("=" * 60)

print("\nRefund GMV by city:")

refund_check = (
    night.groupby("city")
    .agg(
        refund_gmv=("refund_gmv", "sum"),
        refund_records=("refund_gmv", lambda x: (x != 0).sum()),
        order_contribution=("contribution", "sum")
    )
    .reset_index()
)

print(refund_check.to_string(index=False))

print("\nTotal Night Refund GMV:")
print(night["refund_gmv"].sum())

print("\nCity Summary vs Order-Level:")

detail = night.groupby("city")["contribution"].sum().reset_index()

comparison = summary[
    summary["hour_band"] == "Night"
].merge(detail, on="city")

comparison["difference"] = (
    comparison["total_contribution"]
    - comparison["contribution"]
)

comparison = comparison.merge(
    refund_check[["city", "refund_gmv"]],
    on="city"
)

print(
    comparison[
        [
            "city",
            "difference",
            "refund_gmv"
        ]
    ].to_string(index=False)
)

print("\nREFUND ADJUSTMENT CHECK COMPLETED")
