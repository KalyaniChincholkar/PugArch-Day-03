
import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "dataset" / "cleaned_facility_data.csv"

# Read cleaned dataset
df = pd.read_csv(file_path)

print("===== FACILITY DATA ANALYSIS =====")

# Display dataset
print("\nFirst five records:")
print(df.head())

# Dataset information
print("\nDataset information:")
print(df.info())

# Statistical summary
print("\nStatistical summary:")
print(df.describe())

# Average cleanliness by location
print("\nAverage cleanliness by location:")
print(df.groupby("location")["cleanliness_score"].mean())

# Average complaints by location
print("\nComplaints by location:")
print(df.groupby("location")["complaints"].mean())

# Waste level distribution
print("\nWaste level distribution:")
print(df["waste_level"].value_counts())

# Water availability
print("\nWater availability:")
print(df["water_availability"].value_counts())

# Correlation between footfall and complaints
correlation = np.corrcoef(
    df["footfall"],
    df["complaints"]
)[0, 1]

print("\nFootfall and complaints correlation:", round(correlation, 2))

# Highest and lowest cleanliness
print("\nHighest cleanliness facility:")
print(df.loc[df["cleanliness_score"].idxmax()])

print("\nLowest cleanliness facility:")
print(df.loc[df["cleanliness_score"].idxmin()])

print("\n===== ANALYSIS COMPLETED =====")