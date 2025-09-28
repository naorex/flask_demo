from flask import render_template

from flaskr import app


@app.route("/")
def index():
    books = [
        {"title": "はらぺこあおむし", "price": 1200, "arrival_day": "2020/07/12"},
        {"title": "ぐりとぐら", "price": 990, "arrival_day": "2020/07/13"},
    ]
    return render_template("index.html", books=books)


@app.route("/form")
def form():
    return render_template("form.html")
