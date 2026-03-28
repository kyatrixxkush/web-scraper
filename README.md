# 🕷️ Web Scraper

A Python web scraper that extracts structured data from public websites and saves the results to CSV files.

Built by **Kimani Mukundi** as part of a personal Python & data portfolio.

---

## 📌 What It Scrapes

| Source | Data Extracted |
|--------|---------------|
| [quotes.toscrape.com](http://quotes.toscrape.com) | Quote text, author, tags |
| [books.toscrape.com](http://books.toscrape.com) | Title, price, rating, availability |

---

## 🛠️ Tech Stack

- **Python 3**
- **Requests** — fetching web pages
- **BeautifulSoup4** — parsing HTML
- **CSV** — saving structured output

---

## 🚀 How to Run

### 1. Clone the repo
```bash
git clone https://github.com/kyatrixxkush/web-scraper.git
cd web-scraper
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the scraper
```bash
python scraper.py
```

### 4. Check the output
Results are saved in the `output/` folder:
- `output/quotes.csv`
- `output/books.csv`

---

## 📁 Project Structure

```
web-scraper/
├── scraper.py        # Main scraper script
├── requirements.txt  # Dependencies
├── output/           # Generated CSV files (auto-created)
└── README.md
```

---

## 💡 Key Concepts Demonstrated

- HTTP requests and response handling
- HTML parsing with CSS selectors
- Multi-page (paginated) scraping
- Polite scraping with time delays
- Structured data export to CSV

---

## 📄 Sample Output

**quotes.csv**
```
quote,author,tags
"The world as we have created it...",Albert Einstein,"change, deep-thoughts, thinking"
```

**books.csv**
```
title,price,rating,availability
A Light in the Attic,£51.77,3/5,In stock
```
