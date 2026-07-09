# ================================
# E-commerce Price Scraper Config
# ================================

# কতটি product scrape করবে per search
MAX_PRODUCTS = 20

# Request এর মাঝে কত সেকেন্ড wait করবে (ban এড়াতে)
REQUEST_DELAY = 2  # seconds

# Output folder
OUTPUT_DIR = "data"

# Supported sites
SUPPORTED_SITES = ["amazon", "ebay"]

# Headers — bot detection এড়াতে
DEFAULT_HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Accept-Encoding": "gzip, deflate",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
}
