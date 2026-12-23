import pandas as pd

df = pd.read_csv("data/riders.csv")

print("=" * 55)
print("RIDER DATA VALIDATION")
print("=" * 55)

print("\nTotal riders:", len(df))

print("\nMissing values:")
print(df.isna().sum())

print("\nDuplicate rider IDs:",
      df["rider_id"].duplicated().sum())

print("\nRiders by city:")
print(df["city"].value_counts())

print("\nRider and city combinations:")
print(df.groupby("city")["rider_id"].nunique())

print("\nRIDER VALIDATION COMPLETED")