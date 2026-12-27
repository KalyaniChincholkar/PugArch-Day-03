
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

input_file = BASE_DIR / "dataset" / "facility_data.csv"
output_file = BASE_DIR / "dataset" / "cleaned_facility_data.csv"

df = pd.read_csv(input_file)

print("===== DATA CLEANING REPORT =====")
print("\nOriginal records:", len(df))

print("\nMissing values:")
print(df.isnull().sum())

# Remove duplicates based on data, excluding facility ID
df = df.drop_duplicates(
    subset=[
        "location",
        "cleanliness_score",
        "odor_score",
        "waste_level",
        "water_availability",
        "footfall",
        "complaints",
        "inspection_date"
    ]
)

print("\nRecords after removing duplicates:", len(df))

# Convert numeric columns
numeric_columns = [
    "cleanliness_score",
    "odor_score",
    "footfall",
    "complaints"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Fill missing numeric values with column averages
for column in numeric_columns:
    df[column] = df[column].fillna(df[column].mean())

# Remove invalid records
df = df[
    df["cleanliness_score"].between(0, 100)
    & df["odor_score"].between(0, 10)
    & (df["footfall"] >= 0)
    & (df["complaints"] >= 0)
].copy()

# Save cleaned dataset
df.to_csv(output_file, index=False)

print("\nCleaned records:", len(df))
print("\nRemaining missing values:", df.isnull().sum().sum())
print("\nCleaned dataset saved successfully!")
print("\n===== CLEANING COMPLETED =====")