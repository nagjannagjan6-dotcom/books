from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory storage for books
books = []
next_id = 1


# Helper function to find a book by ID
def get_book_by_id(book_id):
    for book in books:
        if book["id"] == book_id:
            return book
    return None


# Create a new book
@app.route('/books', methods=['POST'])
def create_book():
    global next_id

    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    title = data.get("title")
    author = data.get("author")
    year = data.get("year")

    if not title or not author or year is None:
        return jsonify({
            "error": "title, author, and year are required"
        }), 400

    book = {
        "id": next_id,
        "title": title,
        "author": author,
        "year": year
    }

    books.append(book)
    next_id += 1

    return jsonify(book), 201


# Read all books
@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books), 200


# Read a single book by ID
@app.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    book = get_book_by_id(book_id)

    if not book:
        return jsonify({"error": "Book not found"}), 404

    return jsonify(book), 200


# Update a book
@app.route('/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    book = get_book_by_id(book_id)

    if not book:
        return jsonify({"error": "Book not found"}), 404

    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    if "title" in data:
        book["title"] = data["title"]

    if "author" in data:
        book["author"] = data["author"]

    if "year" in data:
        book["year"] = data["year"]

    return jsonify(book), 200


# Delete a book
@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    book = get_book_by_id(book_id)

    if not book:
        return jsonify({"error": "Book not found"}), 404

    books.remove(book)

    return jsonify({
        "message": "Book deleted successfully"
    }), 200


if __name__ == '__main__':
    app.run(debug=True)