import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/Data_science"

# Wikipedia sometimes blocks requests without a User-Agent
headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

# Find main content
content = soup.find("div", id="mw-content-text")
if content is None:
    print("ERROR: mw-content-text not found (page not loaded normally).")
    quit()

# Wikipedia article body is usually inside this inner div
article = content.find("div", class_="mw-parser-output")
if article is None:
    # fallback: just use content if inner div isn't found
    article = content

h2_tags = article.find_all("h2")
print("Number of <h2> found:", len(h2_tags))         # should be > 0

skip_words = ["References", "External links", "See also", "Notes"]
clean_headings = []

for h2 in h2_tags:
    # Try the normal Wikipedia headline span first
    headline = h2.find("span", class_="mw-headline")

    if headline is not None:
        text = headline.get_text().strip()
    else:
        # Fallback: get all text inside h2
        text = h2.get_text().strip()

    # Remove any "[edit]" text (in case it appears)
    text = text.replace("[edit]", "").strip()

    # Skip unwanted headings
    skip = False
    for word in skip_words:
        if word.lower() in text.lower():
            skip = True
            break

    # Only keep non-empty headings
    if (not skip) and (text != ""):
        clean_headings.append(text)

# Save headings to headings.txt
f = open("headings.txt", "w", encoding="utf-8")
for h in clean_headings:
    f.write(h + "\n")
f.close()

print("Saved", len(clean_headings), "headings to headings.txt")
