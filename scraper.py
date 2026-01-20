import requests
from bs4 import BeautifulSoup

def get_books():
    url = "http://books.toscrape.com/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = []

    for item in soup.find_all("article", class_="product_pod"):
        title = item.h3.a["title"]
        price = item.find("p", class_="price_color").text

        books.append({
            "title": title,
            "price": price
        })

    return books
