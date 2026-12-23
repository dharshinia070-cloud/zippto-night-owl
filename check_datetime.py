import pandas as pd

df = pd.read_csv("data/cleaned_orders.csv")

df["created_at_ist"] = pd.to_datetime(
    df["created_at_ist"], errors="coerce"
)

print("=" * 55)
print("DATE & TIME VALIDATION")
print("=" * 55)

print("\nInvalid dates:", df["created_at_ist"].isna().sum())

print("\nDate range:")
print("Start:", df["created_at_ist"].min())
print("End:", df["created_at_ist"].max())

print("\nHour distribution:")
print(df["created_at_ist"].dt.hour.value_counts().sort_index())

print("\nDATE & TIME VALIDATION COMPLETED")