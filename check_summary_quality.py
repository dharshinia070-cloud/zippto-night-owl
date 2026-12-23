import pandas as pd

df = pd.read_csv("data/m2_night_day_summary.csv")

print("=" * 55)
print("NIGHT VS DAY SUMMARY VALIDATION")
print("=" * 55)

print("\nSummary:")
print(df.to_string(index=False))

print("\nMissing values:")
print(df.isna().sum())

print("\nDuplicate hour bands:",
      df["hour_band"].duplicated().sum())

print("\nTotal delivered orders:",
      df["orders"].sum())

print("\nTotal contribution:",
      df["total_contribution"].sum())

print("\nSUMMARY VALIDATION COMPLETED")