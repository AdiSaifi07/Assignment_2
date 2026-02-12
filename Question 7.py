import requests
from bs4 import BeautifulSoup

# Step 1: Download the webpage (with a User-Agent so Wikipedia allows it)
url = "https://en.wikipedia.org/wiki/Data_science"
headers = {
    "User-Agent": "Mozilla/5.0"
}
response = requests.get(url, headers=headers)
html = response.text

# Step 2: Parse the HTML
soup = BeautifulSoup(html, "html.parser")

# Step 3: Safely get the page title
title_tag = soup.find("title")

if title_tag is not None:
    print("Page title:", title_tag.text)
else:
    print("Page title not found")

# Step 4: Find the main content area
content = soup.find("div", id="mw-content-text")

# Extra safety check
if content is None:
    print("Main content not found")
else:
    article = content.find("div", class_="mw-parser-output")

    # Step 5: Find paragraphs
    paragraphs = article.find_all("p")

    # Step 6: Print first paragraph with at least 50 characters
    for p in paragraphs:
        text = p.get_text().strip()
        if len(text) >= 50:
            print("\nFirst paragraph (50+ chars):")
            print(text)
            break
