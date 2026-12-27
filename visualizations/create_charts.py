
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

data_file = BASE_DIR / "dataset" / "cleaned_facility_data.csv"
output_dir = BASE_DIR / "visualizations"

df = pd.read_csv(data_file)

# 1. Bar chart - Average cleanliness by location
cleanliness = df.groupby("location")["cleanliness_score"].mean()

plt.figure(figsize=(8, 5))
cleanliness.plot(kind="bar")
plt.title("Average Cleanliness by Location")
plt.xlabel("Location")
plt.ylabel("Cleanliness Score")
plt.tight_layout()
plt.savefig(output_dir / "1_cleanliness_bar.png")
plt.close()

# 2. Bar chart - Complaints by location
complaints = df.groupby("location")["complaints"].sum()

plt.figure(figsize=(8, 5))
complaints.plot(kind="bar")
plt.title("Total Complaints by Location")
plt.xlabel("Location")
plt.ylabel("Total Complaints")
plt.tight_layout()
plt.savefig(output_dir / "2_complaints_bar.png")
plt.close()

# 3. Histogram - Cleanliness score distribution
plt.figure(figsize=(8, 5))
plt.hist(df["cleanliness_score"], bins=6, edgecolor="black")
plt.title("Cleanliness Score Distribution")
plt.xlabel("Cleanliness Score")
plt.ylabel("Number of Facilities")
plt.tight_layout()
plt.savefig(output_dir / "3_cleanliness_histogram.png")
plt.close()

# 4. Scatter plot - Footfall vs complaints
plt.figure(figsize=(8, 5))
plt.scatter(df["footfall"], df["complaints"])
plt.title("Footfall vs Complaints")
plt.xlabel("Footfall")
plt.ylabel("Complaints")
plt.tight_layout()
plt.savefig(output_dir / "4_footfall_scatter.png")
plt.close()

# 5. Line chart - Cleanliness over inspection dates
df["inspection_date"] = pd.to_datetime(df["inspection_date"])
df = df.sort_values("inspection_date")

plt.figure(figsize=(10, 5))
plt.plot(
    df["inspection_date"],
    df["cleanliness_score"],
    marker="o"
)
plt.title("Cleanliness Scores Over Inspection Dates")
plt.xlabel("Inspection Date")
plt.ylabel("Cleanliness Score")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(output_dir / "5_cleanliness_line.png")
plt.close()

print("===== VISUALIZATIONS COMPLETED =====")
print("1. Cleanliness Bar Chart")
print("2. Complaints Bar Chart")
print("3. Cleanliness Histogram")
print("4. Footfall Scatter Plot")
print("5. Cleanliness Line Chart")
print("\nAll five charts saved successfully!")