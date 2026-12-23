
import pandas as pd

df = pd.read_csv("data/cleaned_orders.csv")

print("MISSING DELIVERY TIME BY STATUS")
print("=" * 45)

print(
    df.groupby("status")["delivered_minutes"]
    .apply(lambda x: x.isnull().sum())
)

print("\nTOTAL MISSING DELIVERY TIMES:")
print(df["delivered_minutes"].isnull().sum())

print("\nDELIVERED ORDERS WITH MISSING TIME:")
print(
    df[
        (df["status"] == "DELIVERED") &
        (df["delivered_minutes"].isnull())
    ].shape[0]
)
