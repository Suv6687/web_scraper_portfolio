"""
Book Data Web Scraper
=====================
A professional Python web scraper that extracts book information from quotes.toscrape.com
(a public site designed for scraping practice).

This demonstrates clean code, error handling, and data export capabilities.
"""

import requests
from bs4 import BeautifulSoup
import csv
import time
from typing import List, Dict


class BookScraper:
    """Scrapes book quotes and author information from quotes.toscrape.com"""

    def __init__(self, base_url: str = "http://quotes.toscrape.com"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })

    def scrape_quotes_page(self, page_num: int = 1) -> List[Dict]:
        """
        Scrape quotes from a single page.

        Args:
            page_num: Page number to scrape (default: 1)

        Returns:
            List of dictionaries containing quote data
        """
        url = f"{self.base_url}/page/{page_num}/"
        quotes_data = []

        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'html.parser')
            quotes = soup.find_all('div', class_='quote')

            for quote in quotes:
                # Find elements safely (prevents crashes on malformed HTML)
                text_element = quote.find('span', class_='text')
                author_element = quote.find('small', class_='author')
                tag_elements = quote.find_all('a', class_='tag')

                # Extract text only if elements exist
                text = text_element.get_text(strip=True) if text_element else "N/A"
                author = author_element.get_text(strip=True) if author_element else "Unknown"
                tags_list = [tag.get_text(strip=True) for tag in tag_elements] if tag_elements else []
                tags_str = ", ".join(tags_list) if tags_list else "No tags"

                quotes_data.append({
                    'quote': text,
                    'author': author,
                    'tags': tags_str,
                    'page': page_num
                })

            print(f"[OK] Scraped page {page_num}: {len(quotes)} quotes found")

        except requests.RequestException as e:
            print(f"[ERROR] Error scraping page {page_num}: {e}")

        return quotes_data

    def scrape_multiple_pages(self, num_pages: int = 3) -> List[Dict]:
        """
        Scrape multiple pages of quotes.

        Args:
            num_pages: Number of pages to scrape

        Returns:
            Combined list of all quote data
        """
        all_quotes = []

        for page in range(1, num_pages + 1):
            quotes = self.scrape_quotes_page(page)
            all_quotes.extend(quotes)

            # Be polite - don't hammer the server
            if page < num_pages:
                time.sleep(1)

        return all_quotes

    def export_to_csv(self, data: List[Dict], filename: str = "quotes_data.csv"):
        """
        Export scraped data to CSV file.

        Args:
            data: List of quote dictionaries
            filename: Output CSV filename
        """
        if not data:
            print("No data to export")
            return

        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['quote', 'author', 'tags', 'page']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

                writer.writeheader()
                writer.writerows(data)

            print(f"\n[SUCCESS] Exported {len(data)} quotes to {filename}")

        except IOError as e:
            print(f"[ERROR] Error writing to CSV: {e}")


def main():
    """Main execution function"""
    print("=" * 60)
    print("Book Quotes Web Scraper")
    print("=" * 60)

    # Initialize scraper
    scraper = BookScraper()

    # Scrape 3 pages of quotes
    print("\nScraping quotes...")
    quotes_data = scraper.scrape_multiple_pages(num_pages=3)

    # Export to CSV
    print("\nExporting data...")
    scraper.export_to_csv(quotes_data, filename="quotes_data.csv")

    # Summary
    print("\n" + "=" * 60)
    print(f"COMPLETE: {len(quotes_data)} total quotes scraped")
    print("=" * 60)


if __name__ == "__main__":
    main()
