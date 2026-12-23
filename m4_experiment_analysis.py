
# ============================================================
# ZIPPTO NIGHT OWL PROJECT
# M4 - EXPERIMENT ANALYSIS
# ============================================================

import pandas as pd
import numpy as np
import json
from scipy import stats

# ============================================================
# 1. LOAD DATA
# ============================================================

orders = pd.read_csv("data/cleaned_orders.csv")
experiment = pd.read_csv("data/experiment_assignment.csv")
stores = pd.read_csv("data/stores.csv")
rider_cost = pd.read_csv("data/cost_rider_by_hour.csv")

with open("data/cost_sheet.json", "r") as f:
    costs = json.load(f)

# ============================================================
# 2. CONFIGURATION
# ============================================================

LAUNCH_DATE = pd.Timestamp(
    "2026-09-28 00:00:00",
    tz="Asia/Kolkata"
)

GROSS_MARGIN = costs["gross_margin_on_goods"]
PACKAGING_COST = costs["packaging_cost_per_order"]
NIGHT_STORE_COST = costs[
    "night_store_cost_per_store_per_night_inr"
]

np.random.seed(42)

# ============================================================
# 3. TIMESTAMP CLEANING
# ============================================================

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

orders["customer_id"] = orders["customer_id"].astype(str)
experiment["customer_id"] = experiment["customer_id"].astype(str)

experiment["experiment_group"] = (
    experiment["experiment_group"]
    .str.lower()
    .str.strip()
)

# ============================================================
# 4. PREPARE ORIGINAL ORDERS
# ============================================================

originals = orders[
    ~orders["order_id"].astype(str).str.endswith("-R")
].copy()

refunds = orders[
    orders["order_id"].astype(str).str.endswith("-R")
].copy()

originals = originals[
    (originals["created_at_ist"] >= LAUNCH_DATE)
].copy()

originals["hour"] = originals["created_at_ist"].dt.hour

originals["order_date"] = (
    originals["created_at_ist"].dt.date
)

night_orders = originals[
    originals["hour"].between(0, 3)
].copy()

# ============================================================
# 5. JOIN EXPERIMENT ASSIGNMENT
# ============================================================

experiment_orders = night_orders.merge(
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

experiment_orders["order_date"] = pd.to_datetime(
    experiment_orders["order_date"]
).dt.date

# ============================================================
# 6. RANDOMIZATION CHECK
# ============================================================

print("\n========== M4 EXPERIMENT ANALYSIS ==========")

print("\n--- 1. RANDOMIZATION CHECK ---")

assigned_counts = (
    experiment.groupby("experiment_group")["customer_id"]
    .nunique()
)

print("\nAssigned users:")
print(assigned_counts)

control_users = assigned_counts.get("control", 0)
treatment_users = assigned_counts.get("free_delivery", 0)

total_users = control_users + treatment_users

if total_users > 0:
    expected = [total_users / 2, total_users / 2]

    observed = [control_users, treatment_users]

    chi_stat, randomization_p = stats.chisquare(
        observed,
        f_exp=expected
    )

    print("Chi-square statistic:", round(chi_stat, 4))
    print("Randomization p-value:", round(randomization_p, 4))

# ============================================================
# 7. CONVERSION AND ORDER FREQUENCY
# DELIVERED NIGHT ORDERS ONLY
# ============================================================

print("\n--- 2. CONVERSION AND ORDER FREQUENCY ---")

delivered = experiment_orders[
    experiment_orders["status"] == "DELIVERED"
].copy()

customer_order_counts = (
    delivered.groupby(
        ["experiment_group", "customer_id"]
    )["order_id"]
    .count()
)

summary_rows = []

for group in ["control", "free_delivery"]:

    group_users = experiment[
        experiment["experiment_group"] == group
    ]["customer_id"].nunique()

    group_delivered = delivered[
        delivered["experiment_group"] == group
    ]

    converted_users = group_delivered[
        "customer_id"
    ].nunique()

    delivered_count = len(group_delivered)

    conversion_rate = (
        converted_users / group_users * 100
        if group_users else 0
    )

    orders_per_user = (
        delivered_count / group_users
        if group_users else 0
    )

    summary_rows.append({
        "experiment_group": group,
        "assigned_users": group_users,
        "converted_users": converted_users,
        "delivered_orders": delivered_count,
        "conversion_rate_pct": conversion_rate,
        "orders_per_assigned_user": orders_per_user
    })

summary = pd.DataFrame(summary_rows).set_index(
    "experiment_group"
)

print(summary.round(4))

# ============================================================
# 8. AOV - DELIVERED NIGHT ORDERS
# ============================================================

print("\n--- 3. AOV ANALYSIS ---")

aov_summary = delivered.groupby(
    "experiment_group"
).agg(
    delivered_orders=("order_id", "count"),
    total_gmv=("gmv", "sum")
)

aov_summary["AOV"] = (
    aov_summary["total_gmv"]
    / aov_summary["delivered_orders"]
)

print(aov_summary.round(2))

# ============================================================
# 9. REVENUE AND REFUND ATTRIBUTION
# ============================================================

print("\n--- 4. REVENUE AND REFUND ATTRIBUTION ---")

refunds["original_order_id"] = (
    refunds["order_id"]
    .astype(str)
    .str.replace(r"-R$", "", regex=True)
)

refund_mapping = (
    refunds.groupby("original_order_id")["gmv"]
    .sum()
)

delivered["refund_gmv"] = (
    delivered["order_id"]
    .astype(str)
    .map(refund_mapping)
    .fillna(0)
)

delivered["net_revenue"] = (
    GROSS_MARGIN
    * (delivered["gmv"] - delivered["discount"])
    + delivered["delivery_fee"]
    + GROSS_MARGIN * delivered["refund_gmv"]
)

# ============================================================
# 10. RIDER AND PACKAGING COST
# ============================================================

print("\n--- 5. RIDER AND PACKAGING COST ---")

rider_map = rider_cost.set_index("hour")[
    "rider_cost_per_order"
]

delivered["rider_cost"] = (
    delivered["hour"].map(rider_map)
)

delivered["packaging_cost"] = PACKAGING_COST

if delivered["rider_cost"].isna().any():
    raise ValueError("Missing rider cost found!")

# Contribution before fixed store cost
delivered["contribution_before_store_cost"] = (
    delivered["net_revenue"]
    - delivered["rider_cost"]
    - delivered["packaging_cost"]
)

# ============================================================
# 11. NIGHT STORE COST ALLOCATION
# ALLOCATE OVER ALL ORIGINAL NIGHT ORDERS
# INCLUDING CANCELLED ORDERS
# ============================================================

print("\n--- 6. STORE COST ALLOCATION ---")

stores["night_enabled"] = (
    stores["night_enabled"]
    .astype(str)
    .str.lower()
    .isin(["true", "1", "yes"])
)

enabled_stores = stores[
    stores["night_enabled"]
][["store_id"]].drop_duplicates()

all_night_store_orders = night_orders.merge(
    enabled_stores,
    on="store_id",
    how="inner"
).copy()

store_night_counts = (
    all_night_store_orders.groupby(
        ["store_id", "order_date"]
    )
    .size()
    .reset_index(name="total_orders")
)

store_night_counts["cost_per_order"] = (
    NIGHT_STORE_COST
    / store_night_counts["total_orders"]
)

experiment_orders = experiment_orders.merge(
    store_night_counts[
        ["store_id", "order_date", "cost_per_order"]
    ],
    on=["store_id", "order_date"],
    how="left"
)

experiment_orders["allocated_store_cost"] = (
    experiment_orders["cost_per_order"].fillna(0)
)

# Add allocated store cost to delivered rows
delivered = delivered.merge(
    experiment_orders[
        ["order_id", "allocated_store_cost"]
    ],
    on="order_id",
    how="left"
)

delivered["allocated_store_cost"] = (
    delivered["allocated_store_cost"].fillna(0)
)

delivered["contribution_after_store_cost"] = (
    delivered["contribution_before_store_cost"]
    - delivered["allocated_store_cost"]
)

# ============================================================
# 12. CONTRIBUTION SUMMARY
# ============================================================

print("\n--- 7. CONTRIBUTION ANALYSIS ---")

contribution_summary = delivered.groupby(
    "experiment_group"
).agg(
    delivered_orders=("order_id", "count"),
    net_revenue=("net_revenue", "sum"),
    rider_cost=("rider_cost", "sum"),
    packaging_cost=("packaging_cost", "sum"),
    contribution_before_store_cost=(
        "contribution_before_store_cost", "sum"
    ),
    delivered_store_cost=(
        "allocated_store_cost", "sum"
    ),
    contribution_after_store_cost=(
        "contribution_after_store_cost", "sum"
    )
)

contribution_summary["assigned_users"] = (
    assigned_counts
)

contribution_summary[
    "contribution_before_store_cost_per_user"
] = (
    contribution_summary["contribution_before_store_cost"]
    / contribution_summary["assigned_users"]
)

contribution_summary[
    "contribution_after_store_cost_per_delivered_order"
] = (
    contribution_summary["contribution_after_store_cost"]
    / contribution_summary["delivered_orders"]
)

print(contribution_summary.round(2).to_string())

# ============================================================
# 13. STATISTICAL TEST - CONVERSION RATE
# ============================================================

print("\n--- 8. CONVERSION SIGNIFICANCE TEST ---")

c = summary.loc["control"]
t = summary.loc["free_delivery"]

p_control = (
    c["converted_users"] / c["assigned_users"]
)

p_treatment = (
    t["converted_users"] / t["assigned_users"]
)

pooled_p = (
    c["converted_users"] + t["converted_users"]
) / (
    c["assigned_users"] + t["assigned_users"]
)

se = np.sqrt(
    pooled_p * (1 - pooled_p)
    * (
        1 / c["assigned_users"]
        + 1 / t["assigned_users"]
    )
)

z_stat = (
    (p_treatment - p_control) / se
    if se > 0 else 0
)

conversion_p_value = (
    2 * stats.norm.sf(abs(z_stat))
)

print("Control conversion:", round(p_control * 100, 2), "%")
print("Free delivery conversion:", round(p_treatment * 100, 2), "%")
print("Z statistic:", round(z_stat, 4))
print("P-value:", round(conversion_p_value, 6))

# ============================================================
# 14. BOOTSTRAP CONFIDENCE INTERVALS
# CUSTOMER-LEVEL METRICS
# ============================================================

print("\n--- 9. BOOTSTRAP CONFIDENCE INTERVALS ---")

def bootstrap_difference(
    control_values,
    treatment_values,
    iterations=5000
):
    control_values = np.asarray(control_values, dtype=float)
    treatment_values = np.asarray(treatment_values, dtype=float)

    differences = []

    for _ in range(iterations):
        control_sample = np.random.choice(
            control_values,
            size=len(control_values),
            replace=True
        )

        treatment_sample = np.random.choice(
            treatment_values,
            size=len(treatment_values),
            replace=True
        )

        differences.append(
            treatment_sample.mean() - control_sample.mean()
        )

    lower, upper = np.percentile(
        differences, [2.5, 97.5]
    )

    return lower, upper


# Customer-level delivered order counts
control_counts = (
    delivered[delivered["experiment_group"] == "control"]
    .groupby("customer_id")["order_id"]
    .count()
)

treatment_counts = (
    delivered[delivered["experiment_group"] == "free_delivery"]
    .groupby("customer_id")["order_id"]
    .count()
)

control_users_list = experiment[
    experiment["experiment_group"] == "control"
]["customer_id"].unique()

treatment_users_list = experiment[
    experiment["experiment_group"] == "free_delivery"
]["customer_id"].unique()

control_frequency = (
    pd.Series(control_users_list)
    .map(control_counts)
    .fillna(0)
    .values
)

treatment_frequency = (
    pd.Series(treatment_users_list)
    .map(treatment_counts)
    .fillna(0)
    .values
)

frequency_ci = bootstrap_difference(
    control_frequency,
    treatment_frequency
)

print(
    "Orders per assigned user difference:",
    round(
        treatment_frequency.mean()
        - control_frequency.mean(), 4
    )
)

print(
    "95% CI:",
    tuple(round(x, 4) for x in frequency_ci)
)

# Customer-level contribution before fixed store cost
control_contribution = (
    delivered[delivered["experiment_group"] == "control"]
    .groupby("customer_id")[
        "contribution_before_store_cost"
    ].sum()
)

treatment_contribution = (
    delivered[delivered["experiment_group"] == "free_delivery"]
    .groupby("customer_id")[
        "contribution_before_store_cost"
    ].sum()
)

control_contribution_values = (
    pd.Series(control_users_list)
    .map(control_contribution)
    .fillna(0)
    .values
)

treatment_contribution_values = (
    pd.Series(treatment_users_list)
    .map(treatment_contribution)
    .fillna(0)
    .values
)

contribution_ci = bootstrap_difference(
    control_contribution_values,
    treatment_contribution_values
)

contribution_difference = (
    treatment_contribution_values.mean()
    - control_contribution_values.mean()
)

print(
    "Contribution difference per assigned user:",
    round(contribution_difference, 2)
)

print(
    "95% CI:",
    tuple(round(x, 2) for x in contribution_ci)
)

# ============================================================
# 15. WEEKLY NOVELTY EFFECT
# ============================================================

print("\n--- 10. WEEKLY NOVELTY ANALYSIS ---")

experiment_orders["week"] = (
    pd.to_datetime(experiment_orders["order_date"])
    .dt.to_period("W")
    .astype(str)
)

weekly = experiment_orders[
    experiment_orders["status"] == "DELIVERED"
].groupby(
    ["week", "experiment_group"]
).agg(
    delivered_orders=("order_id", "count"),
    active_customers=("customer_id", "nunique")
).reset_index()

weekly = weekly.merge(
    assigned_counts.rename("assigned_users"),
    on="experiment_group",
    how="left"
)

weekly["orders_per_assigned_user"] = (
    weekly["delivered_orders"]
    / weekly["assigned_users"]
)

weekly_pivot = weekly.pivot(
    index="week",
    columns="experiment_group",
    values="orders_per_assigned_user"
)

if "control" in weekly_pivot.columns and "free_delivery" in weekly_pivot.columns:
    weekly_pivot["weekly_lift_pct"] = (
        (
            weekly_pivot["free_delivery"]
            - weekly_pivot["control"]
        )
        / weekly_pivot["control"]
        * 100
    )

print(weekly_pivot.round(4))

# ============================================================
# 16. FINAL ORDER LIFT
# ============================================================

print("\n--- 11. FINAL ORDER LIFT ---")

control_frequency_value = (
    control_frequency.mean()
)

treatment_frequency_value = (
    treatment_frequency.mean()
)

order_lift = (
    (
        treatment_frequency_value
        - control_frequency_value
    )
    / control_frequency_value
    * 100
)

print("Control orders per user:", round(control_frequency_value, 4))
print("Free delivery orders per user:", round(treatment_frequency_value, 4))
print("Delivered order lift (%):", round(order_lift, 2))

# ============================================================
# 17. SAVE OUTPUT FILES
# ============================================================

summary.to_csv("data/m4_experiment_summary.csv")
contribution_summary.to_csv(
    "data/m4_contribution_summary.csv"
)
weekly_pivot.to_csv(
    "data/m4_weekly_novelty.csv"
)

experiment_orders.to_csv(
    "data/m4_experiment_orders.csv",
    index=False
)

print("\nAll M4 output files saved successfully.")
print("\n========== M4 ANALYSIS COMPLETED ==========")
