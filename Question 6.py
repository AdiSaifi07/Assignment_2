import pandas as pd

# Step 1: Load the crime dataset
crime = pd.read_csv("crime.csv")

# Step 2: Create the risk column based on ViolentCrimesPerPop
risk = []

for value in crime["ViolentCrimesPerPop"]:
    if value >= 0.50:
        risk.append("HighCrime")
    else:
        risk.append("LowCrime")

crime["risk"] = risk

# Step 3: Separate the data into HighCrime and LowCrime groups
high_crime = crime[crime["risk"] == "HighCrime"]
low_crime = crime[crime["risk"] == "LowCrime"]

# Step 4: Calculate average unemployment rate for each group
high_avg = high_crime["PctUnemployed"].mean()
low_avg = low_crime["PctUnemployed"].mean()

# Step 5: Print results clearly
print("Average unemployment rates:")
print("HighCrime:", high_avg)
print("LowCrime:", low_avg)
