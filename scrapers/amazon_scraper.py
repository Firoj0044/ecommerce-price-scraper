"""
Amazon Product Price Scraper
-----------------------------
Amazon থেকে product name, price, rating, review count scrape করে।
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


def scrape_amazon(keyword: str) -> list[dict]:
    """
    Amazon এ keyword দিয়ে search করে product data collect করে।

    Args:
        keyword: যেটা search করতে চাও, e.g. "laptop", "headphones"

    Returns:
        List of product dictionaries
    """
    print(f"{Fore.CYAN}[Amazon] '{keyword}' খুঁজছি...{Style.RESET_ALL}")

    url = f"https://www.amazon.com/s?k={keyword.replace(' ', '+')}"
    products = []

    try:
        response = requests.get(url, headers=get_headers(), timeout=10)

        if response.status_code != 200:
            print(f"{Fore.RED}[Amazon] Error: Status {response.status_code}{Style.RESET_ALL}")
            return []

        soup = BeautifulSoup(response.content, "lxml")

        # Product cards খোঁজো
        items = soup.select("div[data-component-type='s-search-result']")

        for item in items[:MAX_PRODUCTS]:
            try:
                # Product name
                name_tag = item.select_one("h2 a span")
                name = name_tag.text.strip() if name_tag else "N/A"

                # Product URL
                link_tag = item.select_one("h2 a")
                link = "https://www.amazon.com" + link_tag["href"] if link_tag else "N/A"

                # Price
                price_whole = item.select_one("span.a-price-whole")
                price_fraction = item.select_one("span.a-price-fraction")
                if price_whole:
                    price = f"${price_whole.text.strip()}{price_fraction.text.strip() if price_fraction else '00'}"
                else:
                    price = "N/A"

                # Rating
                rating_tag = item.select_one("span.a-icon-alt")
                rating = rating_tag.text.strip().split(" ")[0] if rating_tag else "N/A"

                # Review count
                review_tag = item.select_one("span.a-size-base.s-underline-text")
                reviews = review_tag.text.strip() if review_tag else "N/A"

                products.append({
                    "site": "Amazon",
                    "name": name,
                    "price": price,
                    "rating": rating,
                    "reviews": reviews,
                    "url": link,
                    "keyword": keyword,
                })

            except Exception as e:
                # একটা product fail হলে বাকিগুলো চলবে
                continue

        print(f"{Fore.GREEN}[Amazon] {len(products)}টি product পাওয়া গেছে!{Style.RESET_ALL}")
        time.sleep(REQUEST_DELAY)

    except requests.exceptions.RequestException as e:
        print(f"{Fore.RED}[Amazon] Connection error: {e}{Style.RESET_ALL}")

    return products
