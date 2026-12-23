
import pandas as pd

df = pd.read_csv("data/cleaned_orders.csv")

print("=" * 60)
print("ZIPPTO NIGHT OWL - DATA QUALITY CHECK")
print("=" * 60)

# 1. Missing values by column
print("\n1. MISSING VALUES BY COLUMN")

missing = pd.DataFrame({
    "Missing Count": df.isnull().sum(),
    "Missing Percentage": (
        df.isnull().sum() / len(df) * 100
    ).round(2)
})

print(missing[missing["Missing Count"] > 0])

# 2. Duplicate order IDs
print("\n2. DUPLICATE CHECK")

print(
    "Duplicate Order IDs:",
    df["order_id"].duplicated().sum()
)

# 3. Duplicate full rows
print(
    "Duplicate Full Rows:",
    df.duplicated().sum()
)

# 4. Order status check
print("\n3. ORDER STATUS")

print(df["status"].value_counts(dropna=False))

# 5. Date range
print("\n4. DATE RANGE")

print("Start Date:", df["created_at_ist"].min())
print("End Date:", df["created_at_ist"].max())

print("\n" + "=" * 60)
print("QUALITY CHECK COMPLETED")
print("=" * 60)
