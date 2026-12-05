from flask import flash, redirect, render_template, request, url_for

from app.Helpers.auth_helpers import login_required
from app.Services import book_service
from app.Validators.book_validator import parse_book_form


def index():
    q = request.args.get("q", "").strip()
    books = book_service.list_books(q)
    return render_template("index.html", books=books, q=q)


@login_required
def create():
    if request.method == "POST":
        data, errors = parse_book_form(request.form)
        if errors:
            flash(" ".join(errors), "danger")
            return render_template("form.html", book=request.form, mode="Tambah")
        book_service.create_book(data)
        flash("Buku ditambahkan.", "success")
        return redirect(url_for("books.index"))
    return render_template("form.html", book={}, mode="Tambah")


@login_required
def update(book_id):
    book = book_service.get_book(book_id)
    if book is None:
        flash("Buku tidak ditemukan.", "danger")
        return redirect(url_for("books.index"))
    if request.method == "POST":
        data, errors = parse_book_form(request.form)
        if errors:
            flash(" ".join(errors), "danger")
            return render_template("form.html", book=request.form, mode="Ubah")
        book_service.update_book(book_id, data)
        flash("Buku diperbarui.", "success")
        return redirect(url_for("books.index"))
    # sqlite3.Row tidak punya .get(), sedangkan template form memakainya.
    return render_template("form.html", book=dict(book), mode="Ubah")


@login_required
def delete(book_id):
    book_service.delete_book(book_id)
    flash("Buku dihapus.", "info")
    return redirect(url_for("books.index"))
