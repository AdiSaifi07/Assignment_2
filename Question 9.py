import requests
from bs4 import BeautifulSoup
import csv

url = "https://en.wikipedia.org/wiki/Machine_learning"
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

content = soup.find("div", id="mw-content-text")
if content is None:
    print("ERROR: mw-content-text not found")
    quit()

tables = content.find_all("table")

skip_classes = ["navbox", "vertical-navbox", "metadata", "infobox", "sidebar"]

target_table = None

# Find the FIRST table with 3+ data rows, but skip nav/side tables
for table in tables:
    classes = table.get("class", [])

    # If the table has any "skip" class, ignore it
    should_skip = False
    for sc in skip_classes:
        if sc in classes:
            should_skip = True
            break
    if should_skip:
        continue

    # Count data rows (rows that have <td>)
    rows = table.find_all("tr")
    data_rows = 0
    for r in rows:
        if r.find("td") is not None:
            data_rows += 1

    if data_rows >= 3:
        target_table = table
        break

if target_table is None:
    print("ERROR: No suitable table found")
    quit()

rows = target_table.find_all("tr")

# ----- header -----
header = []
for r in rows:
    ths = r.find_all("th")
    if len(ths) > 0:
        for th in ths:
            header.append(th.get_text().strip())
        break

# ----- data rows -----
table_data = []
max_cols = 0

for r in rows:
    tds = r.find_all("td")
    if len(tds) == 0:
        continue

    row_data = []
    for td in tds:
        row_data.append(td.get_text().strip())

    if len(row_data) > max_cols:
        max_cols = len(row_data)

    table_data.append(row_data)

# If no header, create col1, col2, col3...
if len(header) == 0:
    i = 1
    while i <= max_cols:
        header.append("col" + str(i))
        i += 1

# If header is shorter than data rows, add extra col names
while len(header) < max_cols:
    header.append("col" + str(len(header) + 1))

# Pad missing values with empty strings
for row_data in table_data:
    while len(row_data) < len(header):
        row_data.append("")

# Save to wiki_table.csv
f = open("wiki_table.csv", "w", newline="", encoding="utf-8")
writer = csv.writer(f)

writer.writerow(header)
for row_data in table_data:
    writer.writerow(row_data)

f.close()

print("Saved table to wiki_table.csv")
print("Rows saved:", len(table_data))
print("Columns:", len(header))
