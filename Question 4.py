import pandas as pd

# Load CSV file

students = pd.read_csv("student.csv")

# Apply filters

filtered = students[
    (students["studytime"] >= 3) &
    (students["internet"] == 1) &
    (students["absences"] <= 5)
]

# Save to new file

filtered.to_csv("high_engagement.csv", index=False)

# Print number of students and average grade

print("Number of students:", len(filtered))
print("Average grade:", filtered["grade"].mean())
