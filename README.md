# Amazon Product Scraper

A Python-based command-line tool that automates product searches on Amazon India using Playwright, extracts product information, and exports results to an Excel spreadsheet.

This is my first Python automation project, developed to gain practical experience in browser automation, asynchronous programming, and data extraction.

## Features

- Dynamic product search through command-line arguments
- Optional brand filtering
- Price sorting from low to high
- Product name, price and link extraction
- Automated Excel export

## Technologies Used

Python, Playwright, Pandas, Asyncio, Argparse and CSS selectors.

## Installation

Requires Python 3.10 or above. Open a terminal in the project folder.

```bash
pip install -r requirements.txt
python -m playwright install chromium
```

## Usage

```bash
python main.py --search "Sneakers"
python main.py --search "Sneakers" --filter "Puma"
```

| Argument | Required | Description |
|---|---|---|
| `--search` | Yes | Product search query |
| `--filter` | No | Brand name |

## Output

The extracted data is saved to `output.xlsx` with four columns: Sr no., Product Name, Price and Product Link. Running the script again may overwrite this file.

## Project Structure

```text
amazon-product-scraper/
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Current Limitations

- Extracts products from the current results page.
- Supports a single optional brand filter.
- Uses fixed wait times.
- Website changes may affect CSS selectors.
- Product images are not included.

## Future Improvements

- Pagination support
- Ratings and review count extraction
- Advanced filtering options
- HTML report generation
- Improved error handling and dynamic wait conditions
- Modular code structure

## Disclaimer

This project is intended for educational purposes. Users should respect the website's terms of service and applicable policies.

## Project Status

Version: 1.0.0

This project will be updated incrementally as I continue learning Python and browser automation.
