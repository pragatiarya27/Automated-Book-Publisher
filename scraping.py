import requests
from bs4 import BeautifulSoup
import os
import time

start_url = "https://en.wikisource.org/wiki/The_Gates_of_Morning/Book_1/Chapter_1"
output_dir = "gates_of_morning_book1_auto"
os.makedirs(output_dir, exist_ok=True)

def get_next_chapter_url(soup):
    arrow_links = soup.select("a[title*='Chapter']")
    for link in arrow_links:
        if link.text.strip() == '→':
            return "https://en.wikisource.org" + link['href']
    return None

def fetch_chapter(url, chapter_num):
    print(f"\n📖 Scraping Chapter {chapter_num}: {url}")
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    content_div = soup.find("div", class_="mw-parser-output")
    if not content_div:
        print("⚠️ No content found.")
        return None, None

    paragraphs = content_div.find_all("p", recursive=False)
    text = "\n\n".join(p.get_text(strip=True) for p in paragraphs if p.get_text(strip=True))

    filename = os.path.join(output_dir, f"chapter_{chapter_num}.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"✅ Saved to {filename}")
    next_url = get_next_chapter_url(soup)
    return next_url, soup

def main():
    chapter_num = 1
    url = start_url
    while url:
        url, soup = fetch_chapter(url, chapter_num)
        chapter_num += 1
        time.sleep(1)
    print(f"\n🎉 All {chapter_num - 1} chapters scraped and saved!")

if __name__ == "__main__":
    main()
