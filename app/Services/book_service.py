from app.extensions import get_db


def list_books(query=""):
    db = get_db()
    if query:
        like = f"%{query}%"
        return db.execute(
            "SELECT * FROM books WHERE title LIKE ? OR author LIKE ? ORDER BY id DESC",
            (like, like),
        ).fetchall()
    return db.execute("SELECT * FROM books ORDER BY id DESC").fetchall()


def get_book(book_id):
    return get_db().execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()


def create_book(data):
    db = get_db()
    db.execute(
        "INSERT INTO books (title, author, year, isbn) VALUES (?, ?, ?, ?)",
        (data["title"], data["author"], data["year"], data["isbn"]),
    )
    db.commit()


def update_book(book_id, data):
    db = get_db()
    db.execute(
        "UPDATE books SET title=?, author=?, year=?, isbn=? WHERE id=?",
        (data["title"], data["author"], data["year"], data["isbn"], book_id),
    )
    db.commit()


def delete_book(book_id):
    db = get_db()
    db.execute("DELETE FROM books WHERE id = ?", (book_id,))
    db.commit()
