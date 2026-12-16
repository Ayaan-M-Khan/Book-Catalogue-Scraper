# Book Catalogue Scraper

The project version is in [VERSION](VERSION).

A Python exercise that reads the first page of the [Books to Scrape](https://books.toscrape.com/) practice catalogue and exports book titles and prices to a CSV.

## Run locally

Use Python 3 and run these commands from the repository root.

```sh
python -m pip install -r requirements.txt
python src/scrape_books.py
```

The script prints each result and refreshes `books.csv` in the current directory after a successful fetch.

The original command `python CS/webscraper` still runs the scraper. The unrelated banking exercise is in [examples/bank_account.py](examples/bank_account.py).
