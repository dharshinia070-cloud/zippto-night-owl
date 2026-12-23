# ============================================================
# ZIPPTО NIGHT OWL PROJECT
# M2 - UNIT ECONOMICS ANALYSIS + M3 - BUSINESS QUESTIONS
# ============================================================

import pandas as pd
import json

# ============================================================
# M2 - UNIT ECONOMICS
# ============================================================

# 1. LOAD DATA
orders = pd.read_csv("data/cleaned_orders.csv")
stores = pd.read_csv("data/stores.csv")
rider_cost = pd.read_csv("data/cost_rider_by_hour.csv")

with open("data/cost_sheet.json", "r") as f:
    costs = json.load(f)

# 2. CONVERT TIMESTAMPS
orders["created_at_ist"] = pd.to_datetime(orders["created_at_ist"])

# 3. PROJECT PARAMETERS
launch_date = pd.Timestamp("2026-09-28")
last_date = orders["created_at_ist"].max().normalize()

gross_margin = costs["gross_margin_on_goods"]
packaging_cost = costs["packaging_cost_per_order"]
night_store_cost = costs["night_store_cost_per_store_per_night_inr"]

# 4. FILTER ORDERS SINCE LAUNCH
period = orders[orders["created_at_ist"] >= launch_date].copy()

# 5. SEPARATE ORIGINAL, DELIVERED AND REFUND ROWS
is_refund_row = period["order_id"].astype(str).str.endswith("-R")

originals = period[~is_refund_row].copy()
delivered = originals[originals["status"] == "DELIVERED"].copy()
refunds = period[is_refund_row].copy()

# 6. CLASSIFY DELIVERED ORDERS
delivered["hour"] = delivered["created_at_ist"].dt.hour
delivered["hour_band"] = delivered["hour"].apply(
    lambda h: "Night" if 0 <= h < 4 else "Day"
)

# 7. CALCULATE REVENUE BEFORE REFUNDS
delivered["net_revenue"] = (
    gross_margin * (delivered["gmv"] - delivered["discount"])
    + delivered["delivery_fee"]
)

# 8. ATTRIBUTE REFUNDS TO ORIGINAL ORDERS
refunds["original_order_id"] = (
    refunds["order_id"].astype(str).str.replace(r"-R$", "", regex=True)
)

refund_by_order = refunds.groupby("original_order_id")["gmv"].sum()

delivered["refund_gmv"] = (
    delivered["order_id"].astype(str).map(refund_by_order).fillna(0)
)

# Refund rows contain negative GMV; discount and delivery_fee are zero.
delivered["net_revenue"] += gross_margin * delivered["refund_gmv"]

# 9. CALCULATE RIDER AND PACKAGING COSTS
rider_map = rider_cost.set_index("hour")["rider_cost_per_order"]
delivered["rider_cost"] = delivered["hour"].map(rider_map)
delivered["packaging_cost"] = packaging_cost

print("\n--- RIDER & PACKAGING COST CHECK ---")
print("Missing rider costs:", delivered["rider_cost"].isna().sum())
print("Missing packaging costs:", delivered["packaging_cost"].isna().sum())
print("Rider cost values:", sorted(delivered["rider_cost"].dropna().unique()))
print("Packaging cost values:", delivered["packaging_cost"].unique())

# Stop if any hour has no rider cost mapping.
if delivered["rider_cost"].isna().any():
    raise ValueError("Some delivered orders do not have a rider cost mapping.")

# 10. IDENTIFY NIGHT-ENABLED STORES
night_store_ids = stores.loc[
    stores["night_enabled"] == True, "store_id"
].tolist()

delivered["is_night_store_order"] = (
    (delivered["hour_band"] == "Night")
    & delivered["store_id"].isin(night_store_ids)
)

# 11. BUILD STORE-NIGHT ORDER COUNTS USING ALL ORIGINAL ORDERS
# Cost sheet says the fixed store-night cost is spread over that
# store-night's orders. Therefore denominator includes delivered
# and cancelled original orders, not only delivered orders.

all_night_store_orders = originals[
    (originals["created_at_ist"].dt.hour >= 0)
    & (originals["created_at_ist"].dt.hour < 4)
    & originals["store_id"].isin(night_store_ids)
].copy()

all_night_store_orders["order_date"] = (
    all_night_store_orders["created_at_ist"].dt.normalize()
)

store_night_counts = (
    all_night_store_orders.groupby(["store_id", "order_date"])
    .agg(
        total_orders=("order_id", "count"),
        delivered_orders=("status", lambda s: (s == "DELIVERED").sum()),
        cancelled_orders=("status", lambda s: (s == "CANCELLED").sum())
    )
    .reset_index()
)

store_night_counts["cost_per_order"] = (
    night_store_cost / store_night_counts["total_orders"]
)

# 12. ALLOCATE COST TO DELIVERED NIGHT ORDERS
delivered["order_date"] = delivered["created_at_ist"].dt.normalize()
delivered["allocated_store_cost"] = 0.0

delivered = delivered.merge(
    store_night_counts[["store_id", "order_date", "cost_per_order"]],
    on=["store_id", "order_date"],
    how="left"
)

night_mask = delivered["is_night_store_order"]

delivered.loc[night_mask, "allocated_store_cost"] = (
    delivered.loc[night_mask, "cost_per_order"].fillna(0)
)

delivered = delivered.drop(columns=["cost_per_order"])

# 13. IDENTIFY ALL ENABLED STORE-NIGHTS, INCLUDING ZERO-ORDER NIGHTS
night_dates = pd.date_range(
    start=launch_date.normalize(),
    end=last_date,
    freq="D"
)

store_nights = pd.MultiIndex.from_product(
    [night_store_ids, night_dates],
    names=["store_id", "night_date"]
).to_frame(index=False)

store_nights = store_nights.merge(
    store_night_counts,
    left_on=["store_id", "night_date"],
    right_on=["store_id", "order_date"],
    how="left"
)

for col in ["total_orders", "delivered_orders", "cancelled_orders"]:
    store_nights[col] = store_nights[col].fillna(0).astype(int)

store_nights["fixed_cost"] = night_store_cost

zero_order_nights = store_nights[store_nights["total_orders"] == 0]

# Allocate fixed cost attributable to cancelled orders by city.
store_nights_with_city = store_nights.merge(
    stores[["store_id", "city"]],
    on="store_id",
    how="left"
)

store_nights_with_city["cancelled_allocated_cost"] = (
    store_nights_with_city["cost_per_order"].fillna(0)
    * store_nights_with_city["cancelled_orders"]
)

cancelled_cost_by_city = (
    store_nights_with_city.groupby("city")["cancelled_allocated_cost"].sum()
)

zero_cost_by_city = (
    store_nights_with_city[
        store_nights_with_city["total_orders"] == 0
    ]
    .groupby("city")["fixed_cost"]
    .sum()
)

# 14. CALCULATE CONTRIBUTION AT DELIVERED-ORDER LEVEL
delivered["contribution"] = (
    delivered["net_revenue"]
    - delivered["rider_cost"]
    - delivered["packaging_cost"]
    - delivered["allocated_store_cost"]
)

# 15. SUM CONTRIBUTION BY DAY/NIGHT AND CITY
summary = delivered.groupby("hour_band").agg(
    orders=("order_id", "count"),
    net_revenue=("net_revenue", "sum"),
    rider_cost=("rider_cost", "sum"),
    packaging_cost=("packaging_cost", "sum"),
    allocated_store_cost=("allocated_store_cost", "sum"),
    total_contribution=("contribution", "sum")
)

city_summary = delivered.groupby(["city", "hour_band"]).agg(
    orders=("order_id", "count"),
    total_contribution=("contribution", "sum")
)

# 16. CHARGE CANCELLED-ORDER SHARE AND ZERO-ORDER STORE-NIGHT COST

# The cost share for cancelled orders and the full cost of store-nights
# with no original orders must still be included in fully loaded night
# contribution. They are not assigned to a delivered order row.

cancelled_cost_total = cancelled_cost_by_city.sum()
zero_order_cost_total = zero_order_nights["fixed_cost"].sum()

summary.loc["Night", "total_contribution"] -= (
    cancelled_cost_total + zero_order_cost_total
)

for city in city_summary.xs("Night", level="hour_band").index:
    city_cancelled_cost = cancelled_cost_by_city.get(city, 0)
    city_zero_cost = zero_cost_by_city.get(city, 0)

    city_summary.loc[(city, "Night"), "total_contribution"] -= (
        city_cancelled_cost + city_zero_cost
    )

# 17. COST RECONCILIATION
delivered_allocated_cost = delivered.loc[
    delivered["is_night_store_order"], "allocated_store_cost"
].sum()

cancelled_allocated_cost = cancelled_cost_total
unallocated_zero_order_cost = zero_order_cost_total

total_allocated_or_unallocated_cost = (
    delivered_allocated_cost
    + cancelled_allocated_cost
    + unallocated_zero_order_cost
)

total_fixed_cost = store_nights["fixed_cost"].sum()

print("\n--- ANALYSIS PERIOD ---")
print("Launch date:", launch_date.date())
print("Last data date:", last_date.date())

print("\n--- STORE NIGHT COST RECONCILIATION ---")
print("Total enabled store-nights:", len(store_nights))
print("Store-nights with zero original orders:", len(zero_order_nights))
print("Total fixed store cost:", round(total_fixed_cost, 2))
print("Cost allocated to delivered orders:", round(delivered_allocated_cost, 2))
print("Cost allocated to cancelled orders:", round(cancelled_allocated_cost, 2))
print("Unallocated cost for zero-order nights:", round(unallocated_zero_order_cost, 2))
print("Reconciled cost:", round(total_allocated_or_unallocated_cost, 2))
print("Difference:", round(total_fixed_cost - total_allocated_or_unallocated_cost, 6))

if abs(total_fixed_cost - total_allocated_or_unallocated_cost) > 0.01:
    raise ValueError("Night store fixed cost does not reconcile. Check the allocation.")

# 18. FINAL CONTRIBUTION PER ORDER
summary["contribution_per_order"] = (
    summary["total_contribution"] / summary["orders"]
)

city_summary["contribution_per_order"] = (
    city_summary["total_contribution"] / city_summary["orders"]
)

print("\n--- FINAL FULLY LOADED NIGHT VS DAY ---")
print(summary.round(2))

print("\n--- FINAL FULLY LOADED CITY CONTRIBUTION ---")
print(city_summary.round(2))

print("\n--- ZERO-ORDER NIGHT COST BY CITY ---")
print(zero_cost_by_city)

print("\n--- CANCELLED-ORDER COST BY CITY ---")
print(cancelled_cost_by_city)

# 19. IDENTIFY CITY WITH LOWEST NIGHT CONTRIBUTION
night_city = city_summary.xs("Night", level="hour_band")
worst_city = night_city["contribution_per_order"].idxmin()
worst_value = night_city["contribution_per_order"].min()

print("\n--- LOWEST NIGHT CONTRIBUTION CITY ---")
print("City:", worst_city)
print("Contribution per night order:", round(worst_value, 2))

# 20. VALIDATE ALL ORIGINAL NIGHT ORDERS
all_original_night = originals[
    (originals["created_at_ist"].dt.hour >= 0)
    & (originals["created_at_ist"].dt.hour < 4)
    & originals["store_id"].isin(night_store_ids)
].copy()

print("\n--- ALL NIGHT ORDER VALIDATION ---")
print("Total original night orders:", len(all_original_night))
print("Delivered:", (all_original_night["status"] == "DELIVERED").sum())
print("Cancelled:", (all_original_night["status"] == "CANCELLED").sum())
print("Refunded original orders:", (all_original_night["status"] == "REFUNDED").sum())
print("Store-nights with zero original orders:", len(zero_order_nights))
print("\nStatus by night:")
print(all_original_night["status"].value_counts())

# 21. SAVE M2 OUTPUT FILES
summary.to_csv("data/m2_night_day_summary.csv")
city_summary.to_csv("data/m2_city_summary.csv")
delivered.to_csv("data/m2_order_level.csv", index=False)

print("\nM2 files saved successfully.")


# ============================================================
# M3 - BUSINESS QUESTIONS
# ZIPPTO NIGHT OWL PROJECT
# ============================================================

import pandas as pd
import numpy as np

# ------------------------------------------------------------
# 1. LOAD CLEANED DATA
# ------------------------------------------------------------

orders = pd.read_csv("data/cleaned_orders.csv")

experiment = pd.read_csv("data/experiment_assignment.csv")

# IMPORTANT:
# created_at_ist is already in IST.
# Do NOT convert it from UTC again.

orders["created_at_ist"] = pd.to_datetime(
    orders["created_at_ist"],
    errors="coerce",
    format="mixed"
)

if orders["created_at_ist"].dt.tz is None:
    orders["created_at_ist"] = (
        orders["created_at_ist"].dt.tz_localize("Asia/Kolkata")
    )
else:
    orders["created_at_ist"] = (
        orders["created_at_ist"].dt.tz_convert("Asia/Kolkata")
    )

# Experiment assignment timestamp
experiment["assigned_at"] = pd.to_datetime(
    experiment["assigned_at"],
    errors="coerce",
    format="mixed"
)

if experiment["assigned_at"].dt.tz is None:
    experiment["assigned_at"] = (
        experiment["assigned_at"].dt.tz_localize("Asia/Kolkata")
    )
else:
    experiment["assigned_at"] = (
        experiment["assigned_at"].dt.tz_convert("Asia/Kolkata")
    )

launch_date = pd.Timestamp(
    "2026-09-28 00:00:00",
    tz="Asia/Kolkata"
)

# Separate original orders and refund rows
originals = orders[
    ~orders["order_id"].astype(str).str.endswith("-R")
].copy()

refunds = orders[
    orders["order_id"].astype(str).str.endswith("-R")
].copy()

# Orders since launch
originals_since_launch = originals[
    originals["created_at_ist"] >= launch_date
].copy()

# Delivered orders since launch
delivered_since_launch = originals_since_launch[
    originals_since_launch["status"] == "DELIVERED"
].copy()

# Classify Day and Night
originals_since_launch["hour"] = (
    originals_since_launch["created_at_ist"].dt.hour
)

originals_since_launch["hour_band"] = np.where(
    originals_since_launch["hour"].between(0, 3),
    "Night",
    "Day"
)

delivered_since_launch["hour"] = (
    delivered_since_launch["created_at_ist"].dt.hour
)

delivered_since_launch["hour_band"] = np.where(
    delivered_since_launch["hour"].between(0, 3),
    "Night",
    "Day"
)

print("\n========== M3 BUSINESS QUESTIONS ==========")


# ------------------------------------------------------------
# Q1. TOTAL DELIVERED ORDERS AFTER CLEANING
# ------------------------------------------------------------

print("\n--- Q1: TOTAL DELIVERED ORDERS ---")

q1 = orders[
    orders["status"] == "DELIVERED"
].shape[0]

print("Total delivered orders:", q1)


# ------------------------------------------------------------
# Q2. NET GMV BY CITY SINCE LAUNCH
# ------------------------------------------------------------

print("\n--- Q2: NET GMV BY CITY ---")

refunds["original_order_id"] = (
    refunds["order_id"]
    .astype(str)
    .str.replace(r"-R$", "", regex=True)
)

refund_mapping = originals_since_launch[
    ["order_id", "city"]
].rename(
    columns={"order_id": "original_order_id"}
)

refund_city = refunds.merge(
    refund_mapping,
    on="original_order_id",
    how="inner",
    suffixes=("", "_original")
)

refund_city["refund_amount"] = (
    refund_city["gmv"].abs()
)

gross_gmv_city = (
    originals_since_launch
    .groupby("city")["gmv"]
    .sum()
    .rename("gross_gmv")
)

refund_gmv_city = (
    refund_city
    .groupby("city")["refund_amount"]
    .sum()
    .rename("refund_gmv")
)

q2 = pd.concat(
    [gross_gmv_city, refund_gmv_city],
    axis=1
).fillna(0)

q2["net_gmv"] = (
    q2["gross_gmv"] - q2["refund_gmv"]
)

q2 = q2.sort_values(
    "net_gmv",
    ascending=False
)

print(q2.round(2))


# ------------------------------------------------------------
# Q3. NIGHT ORDER SHARE
# ------------------------------------------------------------

print("\n--- Q3: NIGHT ORDER SHARE ---")

total_orders = len(originals_since_launch)

night_orders = (
    originals_since_launch["hour_band"] == "Night"
).sum()

night_order_share = (
    night_orders / total_orders * 100
    if total_orders > 0 else 0
)

print("Total original orders:", total_orders)
print("Night orders:", night_orders)
print(
    "Night order share (%):",
    round(night_order_share, 2)
)


# ------------------------------------------------------------
# Q4. AOV NIGHT VS DAY
# ------------------------------------------------------------

print("\n--- Q4: AOV NIGHT VS DAY ---")

q4 = originals_since_launch.groupby(
    "hour_band"
).agg(
    orders=("order_id", "count"),
    total_gmv=("gmv", "sum")
)

q4["AOV"] = (
    q4["total_gmv"] / q4["orders"]
)

print(q4.round(2))


# ------------------------------------------------------------
# Q5. ON-TIME DELIVERY NIGHT VS DAY
# ------------------------------------------------------------

print("\n--- Q5: ON-TIME DELIVERY ---")

delivered_since_launch["on_time"] = (
    delivered_since_launch["delivered_minutes"]
    <= delivered_since_launch["promised_minutes"]
)

q5 = delivered_since_launch.groupby(
    "hour_band"
).agg(
    delivered_orders=("order_id", "count"),
    on_time_orders=("on_time", "sum")
)

q5["on_time_percentage"] = (
    q5["on_time_orders"]
    / q5["delivered_orders"] * 100
)

print(q5.round(2))


# ------------------------------------------------------------
# Q6. CONTRIBUTION PER ORDER
# USE M2 OUTPUT
# ------------------------------------------------------------

print("\n--- Q6: CONTRIBUTION PER ORDER ---")

m2_summary = pd.read_csv(
    "data/m2_night_day_summary.csv"
)

print(m2_summary.to_string(index=False))


# ------------------------------------------------------------
# Q7. WORST CITY FOR NIGHT CONTRIBUTION
# USE M2 OUTPUT
# ------------------------------------------------------------

print("\n--- Q7: WORST CITY FOR NIGHT CONTRIBUTION ---")

m2_city = pd.read_csv(
    "data/m2_city_summary.csv"
)

night_city = m2_city[
    m2_city["hour_band"] == "Night"
].copy()

night_city = night_city.sort_values(
    "contribution_per_order",
    ascending=True
)

print(night_city.to_string(index=False))

if not night_city.empty:
    worst_city = night_city.iloc[0]

    print("\nWorst city:", worst_city["city"])

    print(
        "Night contribution per order:",
        round(worst_city["contribution_per_order"], 2)
    )


# ------------------------------------------------------------
# Q8. NIGHT REPEAT CUSTOMER RATE
# ------------------------------------------------------------

print("\n--- Q8: NIGHT REPEAT RATE ---")

night_customer_orders = originals_since_launch[
    originals_since_launch["hour_band"] == "Night"
]

customer_night_counts = (
    night_customer_orders
    .groupby("customer_id")["order_id"]
    .count()
)

total_night_customers = (
    customer_night_counts.shape[0]
)

repeat_night_customers = (
    customer_night_counts >= 2
).sum()

night_repeat_rate = (
    repeat_night_customers / total_night_customers * 100
    if total_night_customers > 0 else 0
)

print(
    "Customers with night orders:",
    total_night_customers
)

print(
    "Customers with 2+ night orders:",
    repeat_night_customers
)

print(
    "Night repeat rate (%):",
    round(night_repeat_rate, 2)
)


# ------------------------------------------------------------
# Q9. REFUND RATE NIGHT VS DAY
# Attribute refund to original order's time band
# ------------------------------------------------------------

print("\n--- Q9: REFUND RATE NIGHT VS DAY ---")

refund_originals = refunds.merge(
    originals_since_launch[
        ["order_id", "hour_band"]
    ],
    left_on="original_order_id",
    right_on="order_id",
    how="inner",
    suffixes=("_refund", "_original")
)

refund_originals["refund_amount"] = (
    refund_originals["gmv"].abs()
)

gross_by_band = (
    originals_since_launch
    .groupby("hour_band")["gmv"]
    .sum()
    .rename("gross_gmv")
)

refund_by_band = (
    refund_originals
    .groupby("hour_band")["refund_amount"]
    .sum()
    .rename("refund_gmv")
)

q9 = pd.concat(
    [gross_by_band, refund_by_band],
    axis=1
).fillna(0)

q9["refund_rate"] = (
    q9["refund_gmv"] / q9["gross_gmv"] * 100
)

print(q9.round(2))


# ------------------------------------------------------------
# Q10. DUPLICATE ORDER IDs REMOVED IN M1
# ------------------------------------------------------------

print("\n--- Q10: DUPLICATE ORDER ROWS REMOVED ---")

duplicate_order_ids_removed = 3702

print(
    "Duplicate order IDs removed:",
    duplicate_order_ids_removed
)


# ------------------------------------------------------------
# Q11. RAW UTC TIMESTAMP ROWS IN M1
# ------------------------------------------------------------

print("\n--- Q11: RAW UTC TIMESTAMP ROWS ---")

raw_utc_rows = 102224

print(
    "Raw rows with UTC timestamps:",
    raw_utc_rows
)


# ------------------------------------------------------------
# Q12. EXPERIMENT: NIGHT ORDERS PER ASSIGNED USER
# ------------------------------------------------------------

print("\n--- Q12: EXPERIMENT ANALYSIS ---")

experiment["customer_id"] = (
    experiment["customer_id"].astype(str)
)

experiment["experiment_group"] = (
    experiment["experiment_group"]
    .str.lower()
    .str.strip()
)

originals_since_launch["customer_id"] = (
    originals_since_launch["customer_id"].astype(str)
)

experiment_orders = originals_since_launch.merge(
    experiment[
        ["customer_id", "experiment_group", "assigned_at"]
    ],
    on="customer_id",
    how="inner"
)

experiment_orders = experiment_orders[
    experiment_orders["created_at_ist"]
    >= experiment_orders["assigned_at"]
].copy()

experiment_orders["hour"] = (
    experiment_orders["created_at_ist"].dt.hour
)

experiment_night_orders = experiment_orders[
    experiment_orders["hour"].between(0, 3)
].copy()

assigned_users = (
    experiment.groupby("experiment_group")["customer_id"]
    .nunique()
)

night_order_counts = (
    experiment_night_orders
    .groupby("experiment_group")["order_id"]
    .count()
)

q12 = pd.DataFrame({
    "assigned_users": assigned_users,
    "night_orders": night_order_counts
}).fillna(0)

q12["night_orders_per_user"] = (
    q12["night_orders"] / q12["assigned_users"]
)

print(q12.round(4))

if (
    "control" in q12.index
    and "free_delivery" in q12.index
):
    control_rate = q12.loc[
        "control", "night_orders_per_user"
    ]

    free_delivery_rate = q12.loc[
        "free_delivery", "night_orders_per_user"
    ]

    if control_rate != 0:
        lift = (
            (free_delivery_rate - control_rate)
            / control_rate * 100
        )

        print(
            "\nControl orders per user:",
            round(control_rate, 4)
        )

        print(
            "Free delivery orders per user:",
            round(free_delivery_rate, 4)
        )

        print(
            "Order lift (%):",
            round(lift, 2)
        )

q12.to_csv(
    "data/m3_experiment_summary.csv",
    index=True
)

print("\nM3 BUSINESS QUESTIONS COMPLETED.")
