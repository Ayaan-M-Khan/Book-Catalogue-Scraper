# Book Catalogue Scraper

A Python exercise that reads the first page of the [Books to Scrape](https://books.toscrape.com/) practice catalogue and exports book titles and prices to a CSV.

## Run locally

Use Python 3 and run these commands from the repository root.

```sh
python -m pip install -r requirements.txt
python CS/webscraper
```

The script prints each result and refreshes `books.csv` in the current directory after a successful fetch.
