import pandas as pd

df = pd.read_csv("data/stores.csv")

print("=" * 55)
print("STORE DATA VALIDATION")
print("=" * 55)

print("\nTotal stores:", len(df))

print("\nMissing values:")
print(df.isna().sum())

print("\nDuplicate store IDs:",
      df["store_id"].duplicated().sum())

print("\nStores by city:")
print(df["city"].value_counts())

print("\nNight enabled distribution:")
print(df["night_enabled"].value_counts())

print("\nStore and city combinations:")
print(df.groupby("city")["store_id"].nunique())

print("\nSTORE VALIDATION COMPLETED")