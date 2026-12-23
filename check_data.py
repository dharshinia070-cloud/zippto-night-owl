
import pandas as pd
from pathlib import Path

# CSV folder location
data_folder = Path("data")

print("=" * 60)
print("ZIPPTO NIGHT OWL - DATA VALIDATION")
print("=" * 60)

for file in sorted(data_folder.glob("*.csv")):

    try:
        df = pd.read_csv(file)

        print("\nFile Name:", file.name)
        print("Rows:", df.shape[0])
        print("Columns:", df.shape[1])
        print("Column Names:", list(df.columns))
        print("Missing Values:", df.isnull().sum().sum())

    except Exception as e:
        print("\nError in:", file.name)
        print(e)

print("\n" + "=" * 60)
print("DATA VALIDATION COMPLETED")
print("=" * 60)
