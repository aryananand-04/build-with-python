from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///new-books-collection.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(250), nullable=False)
    author = db.Column(db.String(250), nullable=False)
    rating = db.Column(db.Float, nullable=True)

    def __repr__(self):
        return f"<Book: {self.title} by {self.author}>"


# db.create_all()


def check_rating(raw_rating):
    try:
        rating = float(raw_rating)
    except ValueError:
        return None
    else:
        return round(rating, 1)


@app.route("/")
def home():
    all_books = db.session.query(Book).all()
    return render_template("index.html", books=all_books, count=len(all_books))


@app.route("/add", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        rating = check_rating(request.form["rating"])
        new_book = Book(title=request.form["title"], author=request.form["author"], rating=rating)
        db.session.add(new_book)
        db.session.commit()
        return redirect("/")
    return render_template("add.html")


@app.route("/edit", methods=["GET", "POST"])
def edit_rating():
    book_id = request.args.get("id")
    book = Book.query.get(book_id)
    if book is not None and request.method == "POST":
        book.rating = check_rating(request.form["new_rating"])
        db.session.commit()
        return redirect("/")
    return render_template("edit.html", book=book)


@app.route("/delete")
def delete_book():
    book_id = request.args.get("id")
    book = Book.query.get(book_id)
    if book is not None:
        db.session.delete(book)
        db.session.commit()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
