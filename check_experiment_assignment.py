import pandas as pd

df = pd.read_csv("data/experiment_assignment.csv")

print("=" * 55)
print("EXPERIMENT ASSIGNMENT VALIDATION")
print("=" * 55)

print("\nTotal assignments:", len(df))

print("\nMissing values:")
print(df.isna().sum())

print("\nDuplicate customer assignments:",
      df["customer_id"].duplicated().sum())

print("\nExperiment group distribution:")
print(df["experiment_group"].value_counts())

print("\nAssignment date range:")
print(df["assigned_at"].min())
print(df["assigned_at"].max())

print("\nEXPERIMENT VALIDATION COMPLETED")