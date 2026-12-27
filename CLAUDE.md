# Book Catalogue Scraper

A Python exercise that saves titles and prices from the first page of the Books to Scrape practice site.

## Commands

Run from the root unless noted. These worked when this file was written, except where it says "not run" or "fails".

| What | Command | Notes |
|---|---|---|
| Install | `python -m pip install -r requirements.txt` |  |
| Run | `python src/scrape_books.py` | Needs the internet and rewrites `books.csv` |

## Where things are

| Path | What it is |
|---|---|
| `src/scrape_books.py` | The scraper |
| `CS/webscraper` | The old command, kept working |
| `examples/bank_account.py` | An unrelated exercise |

## Rules

- `books.csv` is tracked and written to the folder you run from. Run from the root, and don't commit a refresh you didn't mean to make.
- There are no automated tests. After a change, run it and try the part you changed.
- The version is in `VERSION`, and the README links to that release. Change both together, and only for a release.
