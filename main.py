"""
E-commerce Price Scraper
=========================
Amazon ও eBay থেকে product price, rating, এবং details scrape করে
CSV ও Excel file এ export করে।

Usage:
    python main.py
"""

import colorama
from colorama import Fore, Style
from scrapers.amazon_scraper import scrape_amazon
from scrapers.ebay_scraper import scrape_ebay
from exporter import export_to_csv, export_to_excel, print_summary

# Colorama initialize করো (Windows এ color support এর জন্য)
colorama.init(autoreset=True)


def get_user_input():
    """User এর কাছ থেকে input নেয়"""
    print(f"\n{Fore.CYAN}{'='*50}")
    print(f"   E-COMMERCE PRICE SCRAPER")
    print(f"   Amazon & eBay Price Tracker")
    print(f"{'='*50}{Style.RESET_ALL}\n")

    keyword = input("  কোন product খুঁজতে চাও? (e.g. laptop, headphones): ").strip()
    if not keyword:
        print(f"{Fore.RED}Keyword দাও!{Style.RESET_ALL}")
        return None, None, None

    print(f"\n  কোন site scrape করবে?")
    print(f"  1. Amazon only")
    print(f"  2. eBay only")
    print(f"  3. উভয়ই (Amazon + eBay)")

    choice = input("\n  Choice (1/2/3): ").strip()
    if choice not in ("1", "2", "3"):
        print(f"{Fore.RED}সঠিক choice দাও (1, 2, বা 3)!{Style.RESET_ALL}")
        return None, None, None

    print(f"\n  Output format কী চাও?")
    print(f"  1. CSV")
    print(f"  2. Excel (.xlsx)")
    print(f"  3. উভয়ই")

    export_choice = input("\n  Choice (1/2/3): ").strip()
    if export_choice not in ("1", "2", "3"):
        print(f"{Fore.RED}সঠিক choice দাও!{Style.RESET_ALL}")
        return None, None, None

    return keyword, choice, export_choice


def main():
    keyword, site_choice, export_choice = get_user_input()

    if not keyword:
        return

    all_products = []

    # Scraping শুরু
    print(f"\n{Fore.YELLOW}Scraping শুরু হচ্ছে...{Style.RESET_ALL}\n")

    if site_choice in ("1", "3"):
        amazon_products = scrape_amazon(keyword)
        all_products.extend(amazon_products)

    if site_choice in ("2", "3"):
        ebay_products = scrape_ebay(keyword)
        all_products.extend(ebay_products)

    # Summary দেখাও
    print_summary(all_products)

    # Export করো
    if all_products:
        if export_choice in ("1", "3"):
            export_to_csv(all_products, keyword)

        if export_choice in ("2", "3"):
            export_to_excel(all_products, keyword)

        print(f"\n{Fore.GREEN}সব শেষ! 'data' folder এ files পাবে।{Style.RESET_ALL}\n")
    else:
        print(f"{Fore.RED}কোনো product পাওয়া যায়নি। আবার try করো।{Style.RESET_ALL}\n")


if __name__ == "__main__":
    main()
