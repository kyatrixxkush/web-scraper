"""
Web Scraper - Quotes & Book Data Scraper
Author: Kimani Mukundi
Description: Scrapes quotes and books from public websites and saves to CSV.
"""

import requests
from bs4 import BeautifulSoup
import csv
import time
import os

# ─────────────────────────────────────────────
# SCRAPER 1: Quotes (quotes.toscrape.com)
# ─────────────────────────────────────────────

def scrape_quotes():
    print("\n📌 Scraping quotes...")
    base_url = "http://quotes.toscrape.com/page/{}/"
    all_quotes = []

    for page in range(1, 6):  # Scrape 5 pages
        response = requests.get(base_url.format(page))
        if response.status_code != 200:
            print(f"  Stopped at page {page} (no more pages)")
            break

        soup = BeautifulSoup(response.text, "html.parser")
        quotes = soup.find_all("div", class_="quote")

        for quote in quotes:
            text = quote.find("span", class_="text").get_text(strip=True)
            author = quote.find("small", class_="author").get_text(strip=True)
            tags = [t.get_text(strip=True) for t in quote.find_all("a", class_="tag")]
            all_quotes.append({
                "quote": text,
                "author": author,
                "tags": ", ".join(tags)
            })

        print(f"  ✅ Page {page} scraped — {len(quotes)} quotes found")
        time.sleep(1)  # Be polite, don't hammer the server

    return all_quotes


# ─────────────────────────────────────────────
# SCRAPER 2: Books (books.toscrape.com)
# ─────────────────────────────────────────────

def scrape_books():
    print("\n📚 Scraping books...")
    base_url = "http://books.toscrape.com/catalogue/page-{}.html"
    all_books = []

    for page in range(1, 6):  # Scrape 5 pages
        url = base_url.format(page)
        response = requests.get(url)
        if response.status_code != 200:
            print(f"  Stopped at page {page}")
            break

        soup = BeautifulSoup(response.text, "html.parser")
        books = soup.find_all("article", class_="product_pod")

        for book in books:
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").get_text(strip=True)
            rating_class = book.find("p", class_="star-rating")["class"][1]
            rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
            rating = rating_map.get(rating_class, 0)
            availability = book.find("p", class_="instock availability").get_text(strip=True)

            all_books.append({
                "title": title,
                "price": price,
                "rating": f"{rating}/5",
                "availability": availability
            })

        print(f"  ✅ Page {page} scraped — {len(books)} books found")
        time.sleep(1)

    return all_books


# ─────────────────────────────────────────────
# SAVE TO CSV
# ─────────────────────────────────────────────

def save_to_csv(data, filename, folder="output"):
    os.makedirs(folder, exist_ok=True)
    filepath = os.path.join(folder, filename)
    if not data:
        print(f"  ⚠️  No data to save for {filename}")
        return
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
    print(f"  💾 Saved {len(data)} records → {filepath}")


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 50)
    print("   WEB SCRAPER — by Kimani Mukundi")
    print("=" * 50)

    quotes = scrape_quotes()
    save_to_csv(quotes, "quotes.csv")

    books = scrape_books()
    save_to_csv(books, "books.csv")

    print("\n✅ All done! Check the 'output/' folder for your CSV files.")
    print(f"   📊 Total quotes scraped: {len(quotes)}")
    print(f"   📚 Total books scraped:  {len(books)}")
