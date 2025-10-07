# QA Review Request - Web Scraper Portfolio Piece

## Context
This is our first portfolio piece for the Upwork profile. It needs to demonstrate professional-grade Python code that we can confidently show to potential clients.

## What We Need From You
Please review for:
1. **Bugs or logic errors**
2. **Security issues** (any vulnerabilities we should fix?)
3. **Code quality** (anything that looks amateurish or would embarrass us?)
4. **Best practices** (anything we're doing wrong?)
5. **Overall assessment** - is this safe to upload as a portfolio piece?

---

## THE CODE: book_scraper.py

```python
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
                # Extract quote text
                text = quote.find('span', class_='text')
                text = text.get_text(strip=True) if text else "N/A"

                # Extract author
                author = quote.find('small', class_='author')
                author = author.get_text(strip=True) if author else "Unknown"

                # Extract tags
                tags = quote.find_all('a', class_='tag')
                tags_list = [tag.get_text(strip=True) for tag in tags]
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
```

---

## SAMPLE OUTPUT (first 15 rows of quotes_data.csv)

```csv
quote,author,tags,page
"The world as we have created it is a process of our thinking. It cannot be changed without changing our thinking.",Albert Einstein,"change, deep-thoughts, thinking, world",1
""It is our choices, Harry, that show what we truly are, far more than our abilities."",J.K. Rowling,"abilities, choices",1
"There are only two ways to live your life. One is as though nothing is a miracle. The other is as though everything is a miracle.",Albert Einstein,"inspirational, life, live, miracle, miracles",1
""The person, be it gentleman or lady, who has not pleasure in a good novel, must be intolerably stupid."",Jane Austen,"aliteracy, books, classic, humor",1
""Imperfection is beauty, madness is genius and it's better to be absolutely ridiculous than absolutely boring."",Marilyn Monroe,"be-yourself, inspirational",1
"Try not to become a man of success. Rather become a man of value.",Albert Einstein,"adulthood, success, value",1
"It is better to be hated for what you are than to be loved for what you are not.",André Gide,"life, love",1
""I have not failed. I've just found 10,000 ways that won't work."",Thomas A. Edison,"edison, failure, inspirational, paraphrased",1
"A woman is like a tea bag; you never know how strong it is until it's in hot water.",Eleanor Roosevelt,misattributed-eleanor-roosevelt,1
""A day without sunshine is like, you know, night."",Steve Martin,"humor, obvious, simile",1
```

---

## EXECUTION TEST RESULTS

```
============================================================
Book Quotes Web Scraper
============================================================

Scraping quotes...
[OK] Scraped page 1: 10 quotes found
[OK] Scraped page 2: 10 quotes found
[OK] Scraped page 3: 10 quotes found

Exporting data...

[SUCCESS] Exported 30 quotes to quotes_data.csv

============================================================
COMPLETE: 30 total quotes scraped
============================================================
```

✅ Script runs successfully
✅ No errors or exceptions
✅ Clean CSV output with proper formatting
✅ All 30 quotes extracted correctly

---

## Questions for Gem

1. **Is this code production-quality?** Safe to show clients?
2. **Any bugs or edge cases** we're missing?
3. **Security concerns?** (e.g., injection risks, file handling issues?)
4. **Code smell?** Anything that looks unprofessional?
5. **Improvements?** Quick wins to make this even better?

## What Happens Next

- If you approve → Denis uploads to Upwork portfolio immediately
- If you find issues → Claude Code fixes them, we re-test, then re-submit to you
- Once approved → we start applying for jobs with this as proof of capability

Thanks for being our QA engineer! 🔍
