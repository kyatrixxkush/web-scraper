"""
Web Scraper - Demo Mode (generates sample CSV output)
Run this to see what the scraper output looks like without needing internet.
"""

import csv, os

quotes = [
    {"quote": "\u201cThe world as we have created it is a process of our thinking.\u201d", "author": "Albert Einstein", "tags": "change, deep-thoughts, thinking"},
    {"quote": "\u201cIt is our choices that show what we truly are, far more than our abilities.\u201d", "author": "J.K. Rowling", "tags": "abilities, choices"},
    {"quote": "\u201cThere are only two ways to live your life.\u201d", "author": "Albert Einstein", "tags": "inspirational, life"},
    {"quote": "\u201cThe person, be it gentleman or lady, who has not pleasure in a good novel, must be intolerably stupid.\u201d", "author": "Jane Austen", "tags": "aliteracy, books, classic"},
    {"quote": "\u201cImperfection is beauty, madness is genius.\u201d", "author": "Marilyn Monroe", "tags": "be-yourself, inspirational"},
]

books = [
    {"title": "A Light in the Attic", "price": "\u00a351.77", "rating": "3/5", "availability": "In stock"},
    {"title": "Tipping the Velvet", "price": "\u00a353.74", "rating": "1/5", "availability": "In stock"},
    {"title": "Soumission", "price": "\u00a350.10", "rating": "1/5", "availability": "In stock"},
    {"title": "Sharp Objects", "price": "\u00a347.82", "rating": "4/5", "availability": "In stock"},
    {"title": "Sapiens: A Brief History", "price": "\u00a354.23", "rating": "5/5", "availability": "In stock"},
]

os.makedirs("output", exist_ok=True)

for data, filename in [(quotes, "quotes.csv"), (books, "books.csv")]:
    with open(f"output/{filename}", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
    print(f"✅ Saved output/{filename}")

print("\nDemo output generated! Check the output/ folder.")
