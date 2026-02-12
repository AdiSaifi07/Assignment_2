import string

# Step 1: Read all lines from the file
file = open("sample-file.txt", "r", encoding="utf-8")
lines = file.readlines()
file.close()

# Step 2: Function to normalize a line:
# - lowercase
# - remove punctuation
# - remove whitespace (spaces, tabs, newlines)
def normalize(line):
    line = line.lower()

    result = ""
    for ch in line:
        # skip punctuation
        if ch in string.punctuation:
            continue
        # skip whitespace
        if ch.isspace():
            continue
        # keep everything else (letters/digits)
        result += ch

    return result

# Step 3: Group line numbers by their normalized version
groups = {}  # key = normalized line, value = list of (line_number, original_line)

line_number = 1
for line in lines:
    norm = normalize(line)

    # If normalization becomes empty, ignore it (prevents blank lines grouping together)
    if norm == "":
        line_number += 1
        continue

    # If this normalized form is not in the dictionary yet, start a new list
    if norm not in groups:
        groups[norm] = []

    # Store the line number and the original line text (stripped)
    groups[norm].append((line_number, line.strip()))

    line_number += 1

# Step 4: Collect only the duplicate sets (groups with 2+ lines)
duplicates = []
for norm_key in groups:
    if len(groups[norm_key]) > 1:
        duplicates.append(groups[norm_key])

# Step 5: Print how many duplicate sets exist
print("Number of near-duplicate sets:", len(duplicates))

# Step 6: Print the first two sets found
set_index = 1
for group in duplicates:
    if set_index > 2:
        break

    print("\nSet", set_index)
    for item in group:
        print(item[0], ":", item[1])  # item[0]=line number, item[1]=original text

    set_index += 1
