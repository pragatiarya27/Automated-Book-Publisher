# take_screenshot.py

import os
from playwright.sync_api import sync_playwright

def take_screenshot(url, output_folder, filename):
    os.makedirs(output_folder, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(url)
        page.wait_for_load_state("networkidle")
        
        # Optional: Scroll to the bottom if page has lazy-loaded content
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

        # Take full-page screenshot
        path = os.path.join(output_folder, filename)
        page.screenshot(path=path, full_page=True)
        print(f"✅ Screenshot saved to {path}")
        
        browser.close()

if __name__ == "__main__":
    chapter_url = "https://en.wikisource.org/wiki/The_Gates_of_Morning/Book_1/Chapter_1"
    output_folder = "screenshots"
    filename = "chapter_1.png"

    take_screenshot(chapter_url, output_folder, filename)
