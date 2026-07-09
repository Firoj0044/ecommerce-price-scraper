"""
eBay Product Price Scraper
---------------------------
eBay থেকে product name, price, condition, shipping scrape করে।
"""

import time
import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent
from config import DEFAULT_HEADERS, REQUEST_DELAY, MAX_PRODUCTS
from colorama import Fore, Style


def get_headers():
    """প্রতিবার random user-agent দেয় — bot detection এড়ায়"""
    ua = UserAgent()
    headers = DEFAULT_HEADERS.copy()
    headers["User-Agent"] = ua.random
    return headers


def scrape_ebay(keyword: str) -> list[dict]:
    """
    eBay তে keyword দিয়ে search করে product data collect করে।

    Args:
        keyword: যেটা search করতে চাও, e.g. "laptop", "headphones"

    Returns:
        List of product dictionaries
    """
    print(f"{Fore.CYAN}[eBay] '{keyword}' খুঁজছি...{Style.RESET_ALL}")

    url = f"https://www.ebay.com/sch/i.html?_nkw={keyword.replace(' ', '+')}"
    products = []

    try:
        response = requests.get(url, headers=get_headers(), timeout=10)

        if response.status_code != 200:
            print(f"{Fore.RED}[eBay] Error: Status {response.status_code}{Style.RESET_ALL}")
            return []

        soup = BeautifulSoup(response.content, "lxml")

        # Product listings খোঁজো
        items = soup.select("li.s-item")

        for item in items[:MAX_PRODUCTS]:
            try:
                # Product name
                name_tag = item.select_one("div.s-item__title span")
                name = name_tag.text.strip() if name_tag else "N/A"

                # "Shop on eBay" placeholder skip করো
                if name in ("Shop on eBay", "N/A"):
                    continue

                # Product URL
                link_tag = item.select_one("a.s-item__link")
                link = link_tag["href"] if link_tag else "N/A"

                # Price
                price_tag = item.select_one("span.s-item__price")
                price = price_tag.text.strip() if price_tag else "N/A"

                # Condition (New/Used)
                condition_tag = item.select_one("span.SECONDARY_INFO")
                condition = condition_tag.text.strip() if condition_tag else "N/A"

                # Shipping info
                shipping_tag = item.select_one("span.s-item__shipping")
                shipping = shipping_tag.text.strip() if shipping_tag else "N/A"

                products.append({
                    "site": "eBay",
                    "name": name,
                    "price": price,
                    "condition": condition,
                    "shipping": shipping,
                    "url": link,
                    "keyword": keyword,
                })

            except Exception:
                continue

        print(f"{Fore.GREEN}[eBay] {len(products)}টি product পাওয়া গেছে!{Style.RESET_ALL}")
        time.sleep(REQUEST_DELAY)

    except requests.exceptions.RequestException as e:
        print(f"{Fore.RED}[eBay] Connection error: {e}{Style.RESET_ALL}")

    return products
