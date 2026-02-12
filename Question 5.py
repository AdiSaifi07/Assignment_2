import pandas as pd

# Load CSV file

students = pd.read_csv("student.csv")

# Create grade_band column

bands = []
for g in students["grade"]:
    if g <= 9:
        bands.append("Low")
    elif g <= 14:
        bands.append("Medium")
    else:
        bands.append("High")

students["grade_band"] = bands

# Group by grade_band
grouped = students.groupby("grade_band")

# Build summary

summary = pd.DataFrame({
    "num_students": grouped.size(),
    "avg_absences": grouped["absences"].mean(),
    "pct_internet": grouped["internet"].mean() * 100
})

# Save the summary

summary.to_csv("student_bands.csv")

print(summary)
