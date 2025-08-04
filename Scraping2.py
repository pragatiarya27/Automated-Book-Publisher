import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# ✅ Correct starting URL — Book 1 index page
start_url = "https://en.wikisource.org/wiki/The_Gates_of_Morning/Book_1"
headers = {"User-Agent": "Mozilla/5.0"}

# Output folder
output_dir = "gates_of_morning_book1_auto"
os.makedirs(output_dir, exist_ok=True)

# Step 1: Fetch the index page and extract chapter links
response = requests.get(start_url, headers=headers)
soup = BeautifulSoup(response.content, "html.parser")

# Find all links to chapters (they follow a pattern: /wiki/The_Gates_of_Morning/Book_1/Chapter_X)
chapter_links = []
for a in soup.find_all("a", href=True):
    href = a["href"]
    if href.startswith("/wiki/The_Gates_of_Morning/Book_1/Chapter_"):
        full_url = urljoin("https://en.wikisource.org", href)
        if full_url not in chapter_links:
            chapter_links.append(full_url)

print(f"\n📚 Found {len(chapter_links)} chapters.\n")

# Step 2: Scrape each chapter
for i, chapter_url in enumerate(chapter_links, start=1):
    print(f"📖 Scraping Chapter {i}: {chapter_url}")
    chapter_response = requests.get(chapter_url, headers=headers)
    chapter_soup = BeautifulSoup(chapter_response.content, "html.parser")

    # Get main content (excluding header/footer/navigation)
    content_div = chapter_soup.find("div", {"class": "mw-parser-output"})
    paragraphs = content_div.find_all(["p", "h2", "h3", "ul", "ol"])

    chapter_text = ""
    for tag in paragraphs:
        chapter_text += tag.get_text(separator=" ", strip=True) + "\n\n"

    # Save to file
    chapter_filename = os.path.join(output_dir, f"chapter_{i}.txt")
    with open(chapter_filename, "w", encoding="utf-8") as f:
        f.write(chapter_text.strip())

print(f"\n✅ All {len(chapter_links)} chapters scraped and saved to folder: {output_dir}")
