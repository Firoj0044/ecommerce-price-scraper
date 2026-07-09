# E-commerce Price Scraper

A Python-based web scraper that collects product names, prices, ratings, and details from **Amazon** and **eBay** and exports the data to **CSV** or **Excel** format.

---

## Features

- Scrape product listings from Amazon and eBay simultaneously
- Extract product name, price, rating, reviews, condition, and shipping info
- Export data to CSV or Excel (.xlsx)
- Excel export creates separate sheets per site for easy comparison
- Random User-Agent rotation to avoid bot detection
- Configurable delay between requests
- Clean CLI interface with color-coded output

---

## Project Structure

```
ecommerce-price-scraper/
├── main.py               # Entry point — run this file
├── config.py             # Settings (delay, max products, etc.)
├── exporter.py           # CSV and Excel export functions
├── requirements.txt      # Python dependencies
├── data/                 # Output folder (CSV/Excel files saved here)
└── scrapers/
    ├── __init__.py
    ├── amazon_scraper.py # Amazon scraping logic
    └── ebay_scraper.py   # eBay scraping logic
```

---

## Installation

**1. Clone or download the project**

```bash
git clone https://github.com/yourusername/ecommerce-price-scraper.git
cd ecommerce-price-scraper
```

**2. Create a virtual environment (recommended)**

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

---

## Usage

```bash
python main.py
```

You will be prompted to:

1. Enter a product keyword (e.g. `laptop`, `headphones`, `gaming chair`)
2. Choose which site to scrape: Amazon, eBay, or both
3. Choose output format: CSV, Excel, or both

Output files are saved in the `data/` folder with a timestamp in the filename.

---

## Sample Output

```
==================================================
   E-COMMERCE PRICE SCRAPER
   Amazon & eBay Price Tracker
==================================================

  কোন product খুঁজতে চাও?: headphones

[Amazon] 'headphones' খুঁজছি...
[Amazon] 20টি product পাওয়া গেছে!

[eBay] 'headphones' খুঁজছি...
[eBay] 20টি product পাওয়া গেছে!

==================================================
  SCRAPING SUMMARY
==================================================
  মোট product   : 40
  Amazon        : 20 products
  eBay          : 20 products
==================================================

[Export] CSV saved: data/headphones_20241009_142335.csv
[Export] Excel saved: data/headphones_20241009_142335.xlsx
```

---

## Configuration

Edit `config.py` to customize behavior:

| Setting | Default | Description |
|---|---|---|
| `MAX_PRODUCTS` | 20 | Maximum products per site per search |
| `REQUEST_DELAY` | 2 | Seconds to wait between requests |
| `OUTPUT_DIR` | "data" | Folder where output files are saved |

---

## Tech Stack

| Library | Purpose |
|---|---|
| `requests` | HTTP requests |
| `beautifulsoup4` | HTML parsing |
| `lxml` | Fast HTML parser |
| `pandas` | Data manipulation & export |
| `openpyxl` | Excel file writing |
| `fake-useragent` | Random user-agent rotation |
| `colorama` | Colored terminal output |

---

## Notes

- Amazon and eBay may update their HTML structure over time. If scraping stops working, the CSS selectors in the scraper files may need to be updated.
- Use responsibly. Always respect a website's `robots.txt` and terms of service.
- Adding delays between requests (`REQUEST_DELAY`) helps avoid IP bans.

---

## License

MIT License — free to use and modify.
