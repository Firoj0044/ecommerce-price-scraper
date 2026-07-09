"""
Data Exporter
--------------
Scraped data কে CSV এবং Excel file এ save করে।
"""

import os
import pandas as pd
from datetime import datetime
from colorama import Fore, Style
from config import OUTPUT_DIR


def export_to_csv(products: list[dict], keyword: str) -> str:
    """
    Product list কে CSV file এ save করে।

    Args:
        products: scrape করা product list
        keyword: search keyword (file name এ ব্যবহার হবে)

    Returns:
        Saved file path
    """
    if not products:
        print(f"{Fore.YELLOW}[Export] কোনো data নেই, CSV তৈরি হয়নি।{Style.RESET_ALL}")
        return ""

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{keyword.replace(' ', '_')}_{timestamp}.csv"
    filepath = os.path.join(OUTPUT_DIR, filename)

    df = pd.DataFrame(products)
    df.to_csv(filepath, index=False, encoding="utf-8-sig")

    print(f"{Fore.GREEN}[Export] CSV saved: {filepath}{Style.RESET_ALL}")
    return filepath


def export_to_excel(products: list[dict], keyword: str) -> str:
    """
    Product list কে Excel (.xlsx) file এ save করে।
    Multiple sites আলাদা sheet এ থাকবে।

    Args:
        products: scrape করা product list
        keyword: search keyword (file name এ ব্যবহার হবে)

    Returns:
        Saved file path
    """
    if not products:
        print(f"{Fore.YELLOW}[Export] কোনো data নেই, Excel তৈরি হয়নি।{Style.RESET_ALL}")
        return ""

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{keyword.replace(' ', '_')}_{timestamp}.xlsx"
    filepath = os.path.join(OUTPUT_DIR, filename)

    df = pd.DataFrame(products)

    with pd.ExcelWriter(filepath, engine="openpyxl") as writer:
        # সব data একসাথে "All Products" sheet এ
        df.to_excel(writer, sheet_name="All Products", index=False)

        # প্রতিটা site এর জন্য আলাদা sheet
        for site in df["site"].unique():
            site_df = df[df["site"] == site]
            site_df.to_excel(writer, sheet_name=site, index=False)

        # Column width auto-adjust করো
        for sheet_name in writer.sheets:
            worksheet = writer.sheets[sheet_name]
            for col in worksheet.columns:
                max_len = max(len(str(cell.value or "")) for cell in col)
                worksheet.column_dimensions[col[0].column_letter].width = min(max_len + 4, 60)

    print(f"{Fore.GREEN}[Export] Excel saved: {filepath}{Style.RESET_ALL}")
    return filepath


def print_summary(products: list[dict]) -> None:
    """Terminal এ scraping summary দেখায়"""
    if not products:
        print(f"{Fore.RED}কোনো product পাওয়া যায়নি।{Style.RESET_ALL}")
        return

    df = pd.DataFrame(products)

    print(f"\n{Fore.CYAN}{'='*50}")
    print(f"  SCRAPING SUMMARY")
    print(f"{'='*50}{Style.RESET_ALL}")
    print(f"  মোট product   : {len(products)}")

    for site, group in df.groupby("site"):
        print(f"  {site:<12}  : {len(group)} products")

    print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}\n")
