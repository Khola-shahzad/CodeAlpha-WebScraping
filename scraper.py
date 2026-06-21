import requests
from bs4 import BeautifulSoup
import pandas as pd

books = []

for page in range(1, 51):

    url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    response = requests.get(url)

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    for book in soup.find_all(
            "article",
            class_="product_pod"
    ):

        title = book.h3.a["title"]

        price = book.find(
            "p",
            class_="price_color"
        ).text

        availability = book.find(
            "p",
            class_="instock availability"
        ).text.strip()

        rating = book.find(
            "p",
            class_="star-rating"
        )["class"][1]

        books.append([
            title,
            price,
            rating,
            availability
        ])

df = pd.DataFrame(
    books,
    columns=[
        "Title",
        "Price",
        "Rating",
        "Availability"
    ]
)

df.to_csv(
    "books_dataset.csv",
    index=False
)

print(
    f"{len(df)} books scraped successfully"
)