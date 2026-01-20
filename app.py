from flask import Flask, render_template
from scraper import get_books
import re

app = Flask(__name__)

@app.route("/")
def dashboard():
    books = get_books()

    # ✅ DEFINE VARIABLES CLEARLY
    names = []
    prices = []

    for b in books:
        names.append(b["title"])
        prices.append(float(re.sub(r"[^\d.]", "", b["price"])))

    return render_template(
        "index.html",     # ⚠️ MATCH TEMPLATE NAME
        books=books,
        names=names,
        prices=prices
    )

if __name__ == "__main__":
    app.run(debug=True)
