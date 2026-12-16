import csv

from bs4 import BeautifulSoup
import requests

URL = "https://books.toscrape.com/"


def main():
    response = requests.get(URL, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, "html.parser")
    rows = [
        (book.h3.a["title"], book.find("p", class_="price_color").get_text(strip=True))
        for book in soup.find_all("article", class_="product_pod")
    ]
    if not rows:
        raise RuntimeError("No books found on the catalogue page.")

    with open("books.csv", "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Title", "Price"])
        writer.writerows(rows)

    for title, price in rows:
        print(f"Title: {title}, Price: {price}")


if __name__ == "__main__":
    main()
