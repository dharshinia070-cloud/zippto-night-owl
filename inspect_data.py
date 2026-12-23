
import pandas as pd

# 1. LOAD RAW DATA

orders = pd.read_csv("data/orders.csv")
stores = pd.read_csv("data/stores.csv")

print("RAW ROWS:", len(orders))


# 2. STANDARDIZE CITY USING STORE MASTER

store_city = stores.set_index("store_id")["city"]
orders["city"] = orders["store_id"].map(store_city)

print("Missing city after mapping:", orders["city"].isna().sum())


# 3. TIMESTAMP CONVERSION - UTC TO IST

orders["created_at_ist"] = pd.NaT

app_mask = orders["source_system"] == "app"
legacy_mask = orders["source_system"] == "legacy_pos"

orders.loc[app_mask, "created_at_ist"] = pd.to_datetime(
    orders.loc[app_mask, "created_at"],
    format="mixed"
)

orders.loc[legacy_mask, "created_at_ist"] = (
    pd.to_datetime(
        orders.loc[legacy_mask, "created_at"],
        utc=True,
        format="mixed"
    )
    .dt.tz_convert("Asia/Kolkata")
    .dt.tz_localize(None)
)


# 4. DUPLICATE ORDER ID IDENTIFICATION AND REMOVAL

before_dedup = len(orders)

orders = orders.drop_duplicates(
    subset="order_id",
    keep="first"
)

duplicates_removed = before_dedup - len(orders)


# 5. TEST ORDER IDENTIFICATION AND REMOVAL

test_count = orders["is_test"].sum()

orders = orders[orders["is_test"] == False].copy()


# 6. SAVE CLEANED DATASET

orders.to_csv("data/cleaned_orders.csv", index=False)


# 7. CLEANING SUMMARY

print("\n--- CLEANING SUMMARY ---")
print("Raw rows:", 340249)
print("Duplicate rows removed:", duplicates_removed)
print("Test orders removed:", test_count)
print("Final cleaned rows:", len(orders))


# 8. ORDER STATUS VALIDATION

print("\n--- STATUS AFTER CLEANING ---")
print(orders["status"].value_counts())


# 9. CITY-WISE DATA VALIDATION

print("\n--- CITY AFTER CLEANING ---")
print(orders["city"].value_counts())


# 10. UTC TIMESTAMP IDENTIFICATION

raw = pd.read_csv("data/orders.csv")

utc_rows = raw["created_at"].astype(str).str.endswith("Z").sum()


# 11. TIMESTAMP QUALITY VALIDATION

print("\n--- TIMESTAMP QUALITY CHECK ---")
print("Raw rows with UTC timestamp (Z):", utc_rows)
print("App rows:", (raw["source_system"] == "app").sum())
print("Legacy POS rows:", (raw["source_system"] == "legacy_pos").sum())
print("Missing converted IST timestamps:", orders["created_at_ist"].isna().sum())
print("Earliest IST timestamp:", orders["created_at_ist"].min())
print("Latest IST timestamp:", orders["created_at_ist"].max())


# 12. CLEANED DATASET SAVED SUCCESSFULLY
print("\nSaved: data/cleaned_orders.csv")
