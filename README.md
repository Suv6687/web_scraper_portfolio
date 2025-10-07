# Book Quotes Web Scraper

A professional Python web scraper that demonstrates clean coding practices, error handling, and data extraction capabilities.

## Features

✅ **Clean, Object-Oriented Design**: Modular code structure for maintainability
✅ **Error Handling**: Robust exception handling for network issues
✅ **Polite Scraping**: Includes delays to respect server resources
✅ **CSV Export**: Automatically exports data to structured format
✅ **Type Hints**: Modern Python with type annotations
✅ **Documentation**: Clear docstrings and comments throughout

## What It Does

This scraper extracts literary quotes from [quotes.toscrape.com](http://quotes.toscrape.com), a public website designed for web scraping practice.

**Data Extracted:**
- Quote text
- Author name
- Associated tags
- Source page number

## Requirements

```bash
pip install requests beautifulsoup4
```

## Usage

Simply run the script:

```bash
python book_scraper.py
```

The script will:
1. Scrape 3 pages of quotes
2. Extract all relevant data
3. Export to `quotes_data.csv`
4. Display progress and summary

## Output

The script generates a clean CSV file with columns:
- `quote`: The full text of the quote
- `author`: Author's name
- `tags`: Comma-separated list of tags
- `page`: Source page number

## Customization

You can easily modify the scraper to:
- Scrape more/fewer pages (change `num_pages` parameter)
- Target different websites (change `base_url`)
- Extract additional data fields (modify parsing logic)
- Export to different formats (JSON, Excel, database, etc.)

## Code Quality

- **PEP 8 Compliant**: Follows Python style guidelines
- **Error Handling**: Graceful handling of network failures
- **Scalable**: Easy to extend for larger projects
- **Production-Ready**: Includes all necessary safeguards

## Professional Applications

This same approach can be used for:
- Market research data collection
- Price monitoring and comparison
- News aggregation
- Job listing compilation
- Real estate data extraction
- Product catalog scraping

---

**Built by Denis S. - Python Automation & Data Specialist**
