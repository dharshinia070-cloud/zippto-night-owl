
import pandas as pd

# Load verified project summaries
night_day = pd.read_csv("data/m2_night_day_summary.csv")
city = pd.read_csv("data/m2_city_summary.csv")
experiment = pd.read_csv("data/m4_experiment_summary.csv")
contribution = pd.read_csv("data/m4_contribution_summary.csv")
weekly = pd.read_csv("data/m4_weekly_novelty.csv")

print("\n========== ZIP P T O | FINAL BUSINESS INSIGHTS ==========")

print("\n1. NIGHT VS DAY")
print(night_day.to_string(index=False))

print("\n2. CITY PROFITABILITY")
print(city.to_string(index=False))

print("\n3. EXPERIMENT SUMMARY")
print(experiment.to_string(index=False))

print("\n4. CONTRIBUTION SUMMARY")
print(contribution.to_string(index=False))

print("\n5. WEEKLY NOVELTY TREND")
print(weekly.to_string(index=False))

print("\n========== INSIGHT DATA READY ==========")
