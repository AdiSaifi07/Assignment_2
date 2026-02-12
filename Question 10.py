def find_lines_containing(filename, keyword):
    """
    Returns a list of (line_number, line_text) for lines that contain
    the keyword (case-insensitive). Line numbers start at 1.
    """
    results = []

    file = open(filename, "r", encoding="utf-8")
    lines = file.readlines()
    file.close()

    for i in range(len(lines)):
        line_text = lines[i]
        if keyword.lower() in line_text.lower():
            results.append((i + 1, line_text.strip()))

    return results


# Test the function using sample-file.txt with keyword lorem
matches = find_lines_containing("sample-file.txt", "lorem")

print("Number of matching lines:", len(matches))

print("\nFirst 3 matching lines:")
for i in range(min(3, len(matches))):
    print(matches[i][0], ":", matches[i][1])
