import pandas as pd

df = pd.read_csv("data/customers.csv")

print("=" * 55)
print("CUSTOMER DATA VALIDATION")
print("=" * 55)

print("\nTotal customers:", len(df))

print("\nMissing values:")
print(df.isna().sum())

print("\nDuplicate customer IDs:",
      df["customer_id"].duplicated().sum())

print("\nCustomer distribution by city:")
print(df["city"].value_counts())

print("\nSignup date range:")
print(df["signup_date"].min())
print(df["signup_date"].max())

print("\nCUSTOMER VALIDATION COMPLETED")