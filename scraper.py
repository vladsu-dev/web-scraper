import string
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


CATALOGUE_URL = "http://books.toscrape.com/catalogue/page-1.html"
TARGET_RATING = "Five"


def make_filename(title: str) -> str:
    without_punctuation = title.strip().translate(
        str.maketrans("", "", string.punctuation)
    )
    return without_punctuation.replace(" ", "_") + ".txt"


def get_description(page_html: bytes) -> str | None:
    soup = BeautifulSoup(page_html, "html.parser")
    header = soup.find("div", id="product_description")
    paragraph = header.find_next_sibling("p") if header is not None else None
    if paragraph is None:
        return None
    return paragraph.text.strip()


def save_books() -> list[str]:
    response = requests.get(CATALOGUE_URL, timeout=30)
    response.raise_for_status()
    catalogue = BeautifulSoup(response.content, "html.parser")
    saved_books: list[str] = []

    for book in catalogue.find_all("article", class_="product_pod"):
        rating = book.find("p", class_="star-rating")
        if rating is None or TARGET_RATING not in rating.get("class", []):
            continue

        link = book.find("h3").find("a")
        title = link.get("title", "").strip()
        if not title:
            continue

        book_url = urljoin(CATALOGUE_URL, link["href"])
        book_response = requests.get(book_url, timeout=30)
        book_response.raise_for_status()
        description = get_description(book_response.content)
        if not description:
            continue

        filename = make_filename(title)
        with open(filename, "wb") as book_file:
            book_file.write(description.encode("utf-8"))
        saved_books.append(filename)

    return saved_books


def main() -> None:
    saved_books = save_books()
    print(f"Saved books:  {saved_books}")


if __name__ == "__main__":
    main()
