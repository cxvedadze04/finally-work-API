from flask import Flask, jsonify, request
import os
import json

app = Flask(__name__)
DATA_FILE = "books.json"

def load_books():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as books:
        return json.load(books)

def save_book(new_book):
    with open(DATA_FILE, "w",) as books:
        json.dump(new_book, books, ensure_ascii=False, indent=4)

@app.route("/")
def home():
    return ("This is the homepage of my bookstore\n"
            "You can see a list of all books\n"
            "You can also view the details of a specific book or books\n"
            "You can add a new book, edit an existing book and also delete a book\n"), 200

@app.route("/book_guide", methods=["GET"])   #
def all_book():
    books = load_books()
    return jsonify(books), 200

@app.route("/detail/<int:book_id>", methods=["GET"])
def get_book(book_id):
    books = load_books()
    for book in books:
        if book["id"] == book_id:
            return jsonify(book), 200
    return jsonify({"error": "წიგნი არ არსებობს"}), 404

@app.route("/book", methods=["POST"])
def add_book():
    data = request.get_json()
    books = load_books()
    new_book = {
        "id": len(books) + 1,
        "title": data.get("title"),
        "author": data.get("author"),
        "rate": data.get("rate"),
        "status": data.get("status"),
        "release_data": data.get("release_data")
    }
    books.append(new_book)
    save_book(books)
    return jsonify(new_book), 201

@app.route("/edit_book/<int:book_id>", methods=["PUT"])
def edit_book(book_id):
    books = load_books()
    update_data = request.get_json()

    for book in books:
        if book["id"] == book_id:
            book["title"] = update_data.get("title", book["title"])
            book["author"] = update_data.get("author", book["author"])
            book["rate"] = update_data.get("rate", book["rate"])
            book["status"] = update_data.get("status", book["status"])
            book["release_data"] = update_data.get("release_data", book["release_data"])
            save_book(books)
            return jsonify(book), 200
    return jsonify({"error": "წიგნი ვერ დარედაქტირდა"}), 404

@app.route("/delete/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    books = load_books()
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            save_book(books)
            return jsonify({"message": "წიგნი წაიშალა"}), 200
    return jsonify({"error": "წიგნი ვერ იძებნება"}), 404

if __name__ == "__main__":
    app.run(debug=True)









